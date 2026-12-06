"""Translate sandbox-scoped requests into the pure allocator and persist its result."""

from django.db import transaction

from core import seating
from core.models import Block, Booking, Event, Member, PriorPair, SeatRequest
from core.services.sandbox import own_object


def candidate_pool(sandbox, event):
    """Read no payment data; eligibility and wait are evaluated at scheduled seating time."""
    requests = SeatRequest.objects.filter(sandbox=sandbox, event=event).exclude(status="withdrawn").select_related("member")
    members = {}
    for request in requests:
        member = request.member
        if member.sandbox_id != sandbox.pk:
            continue
        key = str(member.pk)
        members[key] = seating.Candidate(
            key, member.gender, frozenset(member.seeks.split(",")), member.age or 0,
            member.age_min or 0, member.age_max or 0, wait=member.wait_weeks(event.seating_at),
            active=member.kind != "moderator" and member.joined_at <= event.seating_at,
            restricted=member.restricted, same_gender_ok=member.same_gender_ok,
        )
    blocks = {frozenset((str(a), str(b))) for a, b in Block.objects.filter(sandbox=sandbox).values_list("blocker_id", "blocked_id")}
    prior = {frozenset((str(a), str(b))) for a, b in PriorPair.objects.filter(sandbox=sandbox).values_list("member_a_id", "member_b_id")}
    return seating.Pool(members, blocks, prior), seating.Table(str(event.pk), event.capacity)


@transaction.atomic
def seat_event(sandbox, event_id):
    """Seat one table once and persist honest reasons with capacity-only queue positions."""
    from core.services.booking import offer_seat

    event = own_object(Event.objects.select_for_update(), sandbox, pk=event_id)
    if event.seating_done or event.status != "scheduled" or sandbox.now() < event.seating_at:
        return
    pool, table = candidate_pool(sandbox, event)
    allocation = seating.allocate(pool, table)
    if allocation["tables"]:
        for member_id in allocation["tables"][0]:
            member = own_object(Member, sandbox, pk=member_id)
            offer_seat(sandbox, member, event.pk, event.seating_at)
    for member_id, result in allocation["unseated"].items():
        SeatRequest.objects.filter(sandbox=sandbox, event=event, member_id=member_id).update(
            status="waitlisted", reason_code=result["reason"], queue_position=result["queue_position"],
        )
    for member_id, reason in allocation["excluded"].items():
        SeatRequest.objects.filter(sandbox=sandbox, event=event, member_id=member_id).update(status="waitlisted", reason_code=reason, queue_position=None)
    event.seating_done = True
    event.save(update_fields=["seating_done"])


@transaction.atomic
def refill(sandbox, event_id, at):
    """Refill in queue order, keep a valid smaller table, or cancel and restore it."""
    from core.services.booking import cancel_event, offer_seat

    event = own_object(Event.objects.select_for_update(), sandbox, pk=event_id)
    if event.status != "scheduled" or at >= event.starts_at:
        return
    pool, table = candidate_pool(sandbox, event)
    remaining = [str(key) for key in Booking.objects.filter(sandbox=sandbox, event=event, state__in=Booking.ACTIVE).values_list("member_id", flat=True)]
    waiting = [str(key) for key in SeatRequest.objects.filter(sandbox=sandbox, event=event, status="waitlisted").values_list("member_id", flat=True)]
    result = seating.refill_or_cancel(pool, table, remaining, waiting)
    if result["outcome"] == "REFILLED":
        member = own_object(Member, sandbox, pk=result["added"])
        offer_seat(sandbox, member, event.pk, at)
    elif result["outcome"] == "TABLE_CANCELLED_CREDITS_RESTORED":
        cancel_event(sandbox, event.pk, at)
        return
    capacity_waiters = {str(item.member_id): item for item in SeatRequest.objects.filter(
        sandbox=sandbox, event=event, status="waitlisted", reason_code=seating.CAPACITY_REASON,
    )}
    for position, member_id in enumerate(seating.queue_order(pool, table, capacity_waiters), 1):
        request = capacity_waiters[member_id]
        request.queue_position = position
        request.save(update_fields=["queue_position"])
