"""Sandbox-scoped safety actions; no report-count-based restriction."""

from django.db import transaction
from django.db.models import Q
from django.http import Http404

from core import policy
from core.models import AuditLog, Block, Booking, Match, Member, Message, Pick, Report
from core.ratelimit import allow_action
from core.services import booking, messaging
from core.services.sandbox import own_object


def related_subject(sandbox, actor, key):
    """Allow safety actions only on a known tablemate or match in the caller's world."""
    if actor.sandbox_id != sandbox.pk or actor.kind != "persona":
        raise Http404
    subject = own_object(Member, sandbox, key=key)
    if subject.pk == actor.pk or subject.kind == "moderator":
        raise Http404
    pairs = Match.objects.filter(sandbox=sandbox).filter(
        Q(member_a=actor, member_b=subject) | Q(member_a=subject, member_b=actor))
    own_events = Booking.objects.filter(sandbox=sandbox, member=actor,
        event__starts_at__lte=sandbox.now() + policy.REVEAL_BEFORE).filter(
        Q(state="confirmed") | Q(checked_in=True)).values_list("event_id", flat=True)
    shared = Booking.objects.filter(sandbox=sandbox, member=subject, event_id__in=own_events).filter(
        Q(state="confirmed") | Q(checked_in=True)).exists()
    previously_blocked = Block.objects.filter(sandbox=sandbox, blocker=actor, blocked=subject).exists()
    if not shared and not pairs.exists() and not previously_blocked:
        raise Http404
    return subject


@transaction.atomic
def block_member(sandbox, actor, key):
    """Block both directions of contact, void picks, and apply any post-reveal safety release."""
    subject = related_subject(sandbox, actor, key)
    Block.objects.get_or_create(sandbox=sandbox, blocker=actor, blocked=subject, defaults={"created_at": sandbox.now()})
    for match in Match.objects.filter(sandbox=sandbox).filter(Q(member_a=actor, member_b=subject) | Q(member_a=subject, member_b=actor)):
        messaging.end_match(sandbox, actor, match.pk, reason="block")
    Pick.objects.filter(sandbox=sandbox).filter(Q(picker=actor, picked=subject) | Q(picker=subject, picked=actor)).delete()
    at = sandbox.now()
    own_seats = Booking.objects.filter(sandbox=sandbox, member=actor, state="confirmed",
        event__starts_at__gt=at, event__starts_at__lte=at + policy.REVEAL_BEFORE)
    for seat in own_seats:
        if Booking.objects.filter(sandbox=sandbox, event=seat.event, member=subject, state="confirmed").exists():
            booking.cancel(sandbox, actor, seat.pk, safety=True)
    return subject


def _restriction(sandbox, subject):
    """Derive restrictions from active high-severity cases or upheld decisions, never counts."""
    active = Report.objects.filter(sandbox=sandbox, subject=subject).filter(
        Q(status="open", severity="high") | Q(status="upheld")).exists()
    Member.objects.filter(sandbox=sandbox, pk=subject.pk).update(restricted=active, line_hidden=active)
    for report in Report.objects.filter(sandbox=sandbox, subject=subject, message__isnull=False).select_related("message__match"):
        message = report.message
        connection = message.match
        blocked = Block.objects.filter(sandbox=sandbox).filter(
            Q(blocker_id=connection.member_a_id, blocked_id=connection.member_b_id) |
            Q(blocker_id=connection.member_b_id, blocked_id=connection.member_a_id)).exists()
        still_reported = Report.objects.filter(sandbox=sandbox, message=message).filter(
            Q(status="open", severity="high") | Q(status="upheld")).exists()
        message.hidden = still_reported or blocked or connection.ended_at is not None
        message.save(update_fields=["hidden"])


@transaction.atomic
def submit_report(sandbox, actor, key, category, context, note="", message_id=None):
    """Validate report context, impose an interim high-severity restriction, and imply a block."""
    subject = related_subject(sandbox, actor, key)
    if category not in policy.REPORT_CATEGORIES or context not in ("line", "message", "conduct"):
        raise ValueError("Choose a listed report category and context.")
    note = note.strip()
    if len(note) > policy.REPORT_NOTE_MAX_CHARS:
        raise ValueError(f"Keep the note within {policy.REPORT_NOTE_MAX_CHARS} characters.")
    message = None
    if context == "message":
        message = own_object(Message, sandbox, pk=message_id, sender=subject)
        messaging.owned_match(sandbox, actor, message.match_id)
    elif message_id:
        raise ValueError("Attach a message only for a message report.")
    if not allow_action("reports_per_member_hour", actor.pk):
        raise ValueError("Too many reports. Please wait before sending another.")
    report = Report.objects.create(sandbox=sandbox, reporter=actor, subject=subject, category=category,
        severity="high" if category in policy.HIGH_SEVERITY else "normal", context=context,
        message=message, note=note, created_at=sandbox.now())
    if report.severity == "high":
        _restriction(sandbox, subject)
    block_member(sandbox, actor, key)
    return report


@transaction.atomic
def appeal(sandbox, actor, text):
    """Attach the subject's appeal to their own currently restricting cases only."""
    text = text.strip()
    if not 1 <= len(text) <= policy.APPEAL_MAX_CHARS:
        raise ValueError(f"Write an appeal of 1–{policy.APPEAL_MAX_CHARS} characters.")
    actor = own_object(Member, sandbox, pk=actor.pk, restricted=True)
    Report.objects.filter(sandbox=sandbox, subject=actor).filter(
        Q(status="open", severity="high") | Q(status="upheld")).update(appeal_text=text, appealed_at=sandbox.now())


@transaction.atomic
def decide(sandbox, actor, report_id, action):
    """Apply and audit one moderator decision without undoing blocks or other active cases."""
    if actor.sandbox_id != sandbox.pk or actor.kind != "moderator":
        raise Http404
    if action not in ("uphold", "lift", "dismiss"):
        raise Http404
    report = own_object(Report.objects.select_for_update(), sandbox, pk=report_id)
    report.status = {"uphold": "upheld", "lift": "lifted", "dismiss": "dismissed"}[action]
    report.decided_at = sandbox.now()
    report.save(update_fields=["status", "decided_at"])
    _restriction(sandbox, report.subject)
    AuditLog.objects.create(sandbox=sandbox, actor=actor, action=action, target_type="Report",
                            target_id=report.pk, created_at=sandbox.now())
