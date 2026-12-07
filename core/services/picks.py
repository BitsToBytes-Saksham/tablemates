"""Attendance, private choices and a single mutual-only reveal at window close."""

import hmac
import uuid
from itertools import combinations

from django.db import transaction
from django.db.models import Q
from django.http import Http404

from core import policy
from core.models import Block, Booking, Event, Match, Member, Message, Pick, PriorPair
from core.seed import SCRIPTED_PICKS
from core.ratelimit import allow_action
from core.services.sandbox import own_object


def blocked_ids(sandbox, member):
    """Return only the caller's blocked counterparts, in either direction."""
    pairs = Block.objects.filter(sandbox=sandbox).filter(Q(blocker=member) | Q(blocked=member)).values_list("blocker_id", "blocked_id")
    return {b if a == member.pk else a for a, b in pairs}


def preview(member):
    """Expose only the four allowed profile fields and a scoped action identifier."""
    low = member.age // policy.AGE_BAND_YEARS * policy.AGE_BAND_YEARS
    return {"id": member.pk, "key": member.key, "first_name": member.first_name,
            "age_band": f"{low}–{low + policy.AGE_BAND_YEARS - 1}",
            "line": "" if member.line_hidden or member.restricted else member.line, "intent": member.intent,
            "synthetic": member.kind == "synthetic"}


def participant_event(sandbox, member, event_id, stage, lock=False):
    """Require an owned confirmed seat and the requested visibility/attendance window."""
    if member.sandbox_id != sandbox.pk:
        raise Http404
    events = Event.objects.select_for_update() if lock else Event.objects.all()
    event = own_object(events, sandbox, pk=event_id, status="scheduled")
    booking = Booking.objects.filter(sandbox=sandbox, event=event, member=member, state="confirmed").first()
    at = sandbox.now()
    if booking is None:
        raise Http404
    if stage == "reveal" and not event.reveal_at <= at < event.results_at:
        raise Http404
    if stage == "picks" and (not booking.checked_in or not event.ends_at <= at < event.results_at):
        raise Http404
    if stage == "checkin" and not event.starts_at <= at < event.ends_at:
        raise ValueError("Check-in is available only while the table is taking place.")
    return event, booking


def attendees(sandbox, event):
    """Return confirmed checked-in attendees, excluding malformed cross-world relations."""
    return Booking.objects.filter(sandbox=sandbox, event=event, state="confirmed", checked_in=True,
                                  member__sandbox=sandbox).select_related("member")


def pick_candidates(sandbox, member, event):
    """Return eligible other attendees without revealing whether anyone picked the caller."""
    return attendees(sandbox, event).exclude(member=member).exclude(member_id__in=blocked_ids(sandbox, member))


@transaction.atomic
def check_in(sandbox, member, event_id, code):
    """Mark an owned confirmed booking attended during the table, using the public demo code."""
    event, booking = participant_event(sandbox, member, event_id, "checkin", lock=True)
    if not hmac.compare_digest(str(code).strip().encode(), policy.HOST_CODE_DEMO.encode()):
        raise ValueError("Use the host code shown for this demo.")
    booking.checked_in = True
    booking.save(update_fields=["checked_in"])


def _replace_picks(sandbox, event, member, ids, at):
    """Update only this member's selection; identical replays keep their existing rows."""
    current = Pick.objects.filter(sandbox=sandbox, event=event, picker=member)
    existing = set(current.values_list("picked_id", flat=True))
    current.exclude(picked_id__in=ids).delete()
    Pick.objects.bulk_create([Pick(sandbox=sandbox, event=event, picker=member, picked_id=key, created_at=at)
                              for key in ids - existing])


@transaction.atomic
def set_picks(sandbox, member, event_id, selected):
    """Validate private picks against the clock, attendance, blocks and the policy maximum."""
    event, _ = participant_event(sandbox, member, event_id, "picks", lock=True)
    try:
        ids = {uuid.UUID(str(key)) for key in selected}
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Choose only from the attendees shown.") from None
    if len(ids) > policy.MAX_PICKS:
        raise ValueError(f"Choose at most {policy.MAX_PICKS} people.")
    allowed = set(pick_candidates(sandbox, member, event).values_list("member_id", flat=True))
    if not ids <= allowed:
        raise ValueError("Choose only from the attendees shown.")
    _replace_picks(sandbox, event, member, ids, sandbox.now())


def _event_number(sandbox, event):
    """Identify Appendix B's first/second event independently of UUIDs or weekday names."""
    return Event.objects.filter(sandbox=sandbox, starts_at__lt=event.starts_at).count()


def scripted_checkins(sandbox, event):
    """Check in undriven attendees at start; Rahul is the first table's scripted no-show."""
    bookings = Booking.objects.filter(sandbox=sandbox, event=event, state="confirmed", member__driven=False)
    if _event_number(sandbox, event) == 0:
        bookings = bookings.exclude(member__key="rahul")
    bookings.update(checked_in=True)


def scripted_picks(sandbox, event):
    """Apply the approved undriven script at table end, even after a late clock advance."""
    number = _event_number(sandbox, event)
    if number >= len(SCRIPTED_PICKS):
        return
    members = {booking.member.key: booking.member for booking in attendees(sandbox, event)}
    for key, targets in SCRIPTED_PICKS[number].items():
        member = members.get(key)
        if member is None or member.driven:
            continue
        blocked = blocked_ids(sandbox, member)
        chosen = {members[target].pk for target in targets if target in members and members[target].pk not in blocked}
        _replace_picks(sandbox, event, member, chosen, event.ends_at)


@transaction.atomic
def finish_results(sandbox, event_id):
    """Reveal mutual pairs once, erase all picks, and record the attended-table history."""
    event = own_object(Event.objects.select_for_update(), sandbox, pk=event_id)
    if event.results_done or event.status != "scheduled" or sandbox.now() < event.results_at:
        return
    members = {booking.member_id: booking.member for booking in attendees(sandbox, event)}
    choices = set(Pick.objects.filter(sandbox=sandbox, event=event).values_list("picker_id", "picked_id"))
    blocked = {frozenset(pair) for pair in Block.objects.filter(sandbox=sandbox).values_list("blocker_id", "blocked_id")}
    for a, b in combinations(sorted(members), 2):
        if (a, b) in choices and (b, a) in choices and frozenset((a, b)) not in blocked:
            match, created = Match.objects.get_or_create(
                sandbox=sandbox, member_a_id=a, member_b_id=b, defaults={"event": event, "created_at": event.results_at},
            )
            if created and members[a].driven != members[b].driven:
                sender = members[b] if members[a].driven else members[a]
                if not sender.restricted and allow_action("messages_per_member_minute", sender.pk):
                    Message.objects.create(sandbox=sandbox, match=match, sender=sender,
                        body="(scripted demo message) It was lovely meeting you at the table. What was your favourite part?", created_at=event.results_at)
        PriorPair.objects.get_or_create(sandbox=sandbox, member_a_id=a, member_b_id=b, event=event)
    Pick.objects.filter(sandbox=sandbox, event=event).delete()
    Member.objects.filter(sandbox=sandbox, pk__in=members).update(last_seated_at=event.starts_at)
    event.results_done = True
    event.save(update_fields=["results_done"])
