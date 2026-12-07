"""Transactional holds, credits and simulated payments. No payment provider calls."""

from django.db import transaction
from django.db.models import F
from django.http import Http404

from core import policy
from core.models import Booking, CreditLedger, Event, Member, Payment, Pick, Refund, SeatRequest
from core.services.sandbox import own_object


def _lock_event(sandbox, event_id):
    """Serialize event writers before capacity or booking-state decisions."""
    return own_object(Event.objects.select_for_update(), sandbox, pk=event_id)


def _owned_booking(sandbox, member, booking_id):
    """Scope the booking to its owner, lock the event, then refresh its state."""
    if member.sandbox_id != sandbox.pk:
        raise Http404
    booking = own_object(Booking, sandbox, pk=booking_id, member=member)
    event = _lock_event(sandbox, booking.event_id)
    booking.refresh_from_db()
    booking.event = event
    return booking


@transaction.atomic
def offer_seat(sandbox, member, event_id, at=None):
    """Offer a selected requester one seat, respecting capacity and active uniqueness."""
    event = _lock_event(sandbox, event_id)
    member = own_object(Member, sandbox, pk=member.pk)
    at = at or sandbox.now()
    previous = Booking.objects.filter(sandbox=sandbox, event=event, member=member, state__in=Booking.ACTIVE).first()
    if previous:
        return previous
    request = SeatRequest.objects.filter(sandbox=sandbox, event=event, member=member).exclude(status="withdrawn").first()
    if (event.status != "scheduled" or at < event.seating_at or at >= event.starts_at or request is None
            or member.kind == "moderator" or member.restricted or member.age is None
            or member.age < policy.ADULT_AGE or member.joined_at > at):
        return None
    if Booking.objects.filter(sandbox=sandbox, event=event, state__in=Booking.ACTIVE).count() >= event.capacity:
        return None
    booking = Booking.objects.create(
        sandbox=sandbox, event=event, member=member,
        hold_expires_at=min(at + policy.HOLD_FOR, event.starts_at), created_at=at,
        state="held" if member.driven else "confirmed", pay_mode=None if member.driven else "auto",
    )
    request.status, request.queue_position = "seated", None
    request.reason_code = ""
    request.save(update_fields=["status", "queue_position", "reason_code"])
    return booking


@transaction.atomic
def confirm_credit(sandbox, member, booking_id):
    """Consume exactly one free credit for an unexpired held seat, never on replay."""
    booking = _owned_booking(sandbox, member, booking_id)
    if booking.state == "confirmed":
        return "Your seat is already confirmed."
    at = sandbox.now()
    if booking.event.status != "scheduled" or booking.state != "held" or booking.hold_expires_at <= at:
        raise ValueError("This seat offer is no longer available.")
    changed = Member.objects.filter(sandbox=sandbox, pk=member.pk, restricted=False, free_credits__gte=1).update(free_credits=F("free_credits") - 1)
    if not changed:
        raise ValueError("A free credit is unavailable, or your account is under review.")
    CreditLedger.objects.create(sandbox=sandbox, member=member, booking=booking, delta=-1, reason="consume", created_at=at)
    booking.state, booking.pay_mode = "confirmed", "free_credit"
    booking.save(update_fields=["state", "pay_mode"])
    return "Your seat is confirmed with a free credit."


@transaction.atomic
def start_checkout(sandbox, member, booking_id):
    """Reuse the current pending attempt; a failed attempt may be retried with a new one."""
    booking = _owned_booking(sandbox, member, booking_id)
    if booking.state != "held" or booking.event.status != "scheduled" or booking.hold_expires_at <= sandbox.now():
        raise ValueError("This seat offer is no longer available for checkout.")
    payment, _ = Payment.objects.get_or_create(
        sandbox=sandbox, booking=booking, status="pending",
        defaults={"amount_paise": booking.event.price_paise, "created_at": sandbox.now()},
    )
    return payment


def _refund(sandbox, payment, reason, at):
    """Refund captured simulated money once; callers hold the event's transaction lock."""
    if not payment.ever_succeeded:
        return
    Refund.objects.get_or_create(sandbox=sandbox, payment=payment, defaults={"reason": reason, "created_at": at})
    payment.status = "refunded"
    payment.save(update_fields=["status"])


@transaction.atomic
def settle_checkout(sandbox, member, booking_id, payment_id, outcome):
    """Settle one pending attempt; late successes refund and processed attempts are immutable."""
    booking = _owned_booking(sandbox, member, booking_id)
    payment = own_object(Payment, sandbox, pk=payment_id, booking=booking)
    if outcome not in ("success", "failure"):
        raise ValueError("Choose a simulated success or failure.")
    if payment.status != "pending":
        return payment, "This payment was already processed. Nothing changed."
    if outcome == "failure":
        payment.status = "failed"
        payment.save(update_fields=["status"])
        return payment, "Simulated payment failed. Your seat offer keeps its original expiry."
    payment.status, payment.ever_succeeded = "succeeded", True
    payment.save(update_fields=["status", "ever_succeeded"])
    at = sandbox.now()
    eligible = Member.objects.filter(sandbox=sandbox, pk=member.pk, restricted=False).exists()
    if booking.state == "held" and booking.hold_expires_at > at and booking.event.status == "scheduled" and eligible:
        booking.state, booking.pay_mode, booking.payment = "confirmed", "paid", payment
        booking.save(update_fields=["state", "pay_mode", "payment"])
        return payment, "Simulated payment succeeded. Your seat is confirmed."
    _refund(sandbox, payment, "late_or_duplicate_success", at)
    return payment, "The seat was unavailable or already confirmed. This simulated payment was refunded once."


def _restore(sandbox, booking, reason, at):
    """Restore a consumed credit or captured payment once, without touching auto confirmations."""
    if booking.pay_mode == "free_credit":
        _, created = CreditLedger.objects.get_or_create(
            sandbox=sandbox, booking=booking, reason="restore",
            defaults={"member_id": booking.member_id, "delta": 1, "created_at": at},
        )
        if created:
            Member.objects.filter(sandbox=sandbox, pk=booking.member_id).update(free_credits=F("free_credits") + 1)
    elif booking.pay_mode == "paid":
        payment = own_object(Payment, sandbox, pk=booking.payment_id, booking=booking)
        _refund(sandbox, payment, reason, at)


def _withdraw(sandbox, booking):
    """Keep released/expired requesters out of refill so an expired offer cannot recur forever."""
    SeatRequest.objects.filter(sandbox=sandbox, event_id=booking.event_id, member_id=booking.member_id).update(status="withdrawn", queue_position=None)


@transaction.atomic
def cancel(sandbox, member, booking_id, safety=False):
    """Cancel an owned seat; the safety flag is only for the internal block service."""
    booking = _owned_booking(sandbox, member, booking_id)
    if booking.state not in Booking.ACTIVE:
        return "This booking is already closed."
    at = sandbox.now()
    exception = safety and booking.event.reveal_at <= at < booking.event.starts_at
    restore = at <= booking.event.reveal_at or exception
    was_held = booking.state == "held"
    booking.state = "released" if was_held else "cancelled" if restore else "cancelled_late"
    booking.save(update_fields=["state"])
    _withdraw(sandbox, booking)
    if not was_held and restore:
        _restore(sandbox, booking, "safety_exception" if exception else "member_cancelled_in_time", at)
    if at <= booking.event.reveal_at or exception:
        from core.services.seating_service import refill

        refill(sandbox, booking.event_id, at)
    return "Seat cancelled; any eligible credit or payment was restored." if restore else "Seat cancelled after the cutoff; nothing was restored."


@transaction.atomic
def cancel_event(sandbox, event_id, at=None):
    """Cancel only this sandbox's event, fully restoring each still-confirmed seat once."""
    event = _lock_event(sandbox, event_id)
    at = at or sandbox.now()
    if event.status == "cancelled":
        return
    event.status = "cancelled"
    event.save(update_fields=["status"])
    Pick.objects.filter(sandbox=sandbox, event=event).delete()
    for booking in Booking.objects.filter(sandbox=sandbox, event=event, state__in=Booking.ACTIVE).order_by("pk"):
        if booking.state == "confirmed":
            booking.state = "cancelled_by_platform"
            _restore(sandbox, booking, "platform_cancelled", at)
        else:
            booking.state = "released"
        booking.save(update_fields=["state"])
        _withdraw(sandbox, booking)


@transaction.atomic
def expire_holds(sandbox, at):
    """Expire each simultaneous group before refilling, at its scheduled expiry time."""
    while True:
        booking = Booking.objects.filter(sandbox=sandbox, state="held", hold_expires_at__lte=at).order_by("hold_expires_at", "pk").first()
        if booking is None:
            return
        event = _lock_event(sandbox, booking.event_id)
        expiry = booking.hold_expires_at
        expired = list(Booking.objects.filter(sandbox=sandbox, event=event, state="held", hold_expires_at=expiry))
        for held in expired:
            held.state = "expired"
            held.save(update_fields=["state"])
            _withdraw(sandbox, held)
        if event.status == "scheduled" and expiry <= event.reveal_at:
            from core.services.seating_service import refill

            for _ in expired:
                refill(sandbox, event.pk, expiry)
