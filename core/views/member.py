from decimal import Decimal

from django.shortcuts import redirect, render
from django.db.models import Q
from django.views.decorators.http import require_safe, require_POST, require_http_methods

from core import clock, policy
from core.models import Booking, CreditLedger, Event, Match, Message, Payment, Pick, SeatRequest
from core.seed import PERSONAS, persona_key
from core.services import booking as booking_service
from core.services import messaging, picks as consent
from core.services.sandbox import own_object, sandbox_required, set_seat_request


def home_context(request, error=""):
    current = request.sandbox.now()
    requests = {item.event_id: item for item in SeatRequest.objects.filter(sandbox=request.sandbox, member=request.member)}
    cards = []
    blocked = consent.blocked_ids(request.sandbox, request.member)
    connections = []
    for match in Match.objects.filter(sandbox=request.sandbox).filter(Q(member_a=request.member) | Q(member_b=request.member)).select_related("member_a", "member_b"):
        other = messaging.counterpart(match, request.member)
        active = match.ended_at is None and other.pk not in blocked
        connections.append({"id": match.pk, "event_id": match.event_id, "active": active,
                            "name": other.first_name if active else "", "key": other.key if active else ""})
    bookings = {}
    for booking in Booking.objects.filter(sandbox=request.sandbox, member=request.member).order_by("-created_at", "-pk"):
        booking.state_label = booking.get_state_display().replace("_", " ").capitalize()
        bookings.setdefault(booking.event_id, booking)
    eligible = request.member.kind == "persona" and not request.member.restricted and request.member.age is not None and request.member.age >= policy.ADULT_AGE
    for event in Event.objects.filter(sandbox=request.sandbox):
        seat_request = requests.get(event.pk)
        reason = policy.SEATING_REASONS.get(seat_request.reason_code, "") if seat_request else ""
        booking = bookings.get(event.pk)
        confirmed = booking is not None and booking.state == "confirmed" and event.status == "scheduled"
        cards.append({"event": event, "seat_request": seat_request, "booking": booking,
                      "reason": reason.format(position=seat_request.queue_position) if seat_request else "",
                      "free_cancellation": current <= event.reveal_at,
                      "can_cancel": current < event.starts_at,
                      "can_reveal": confirmed and event.reveal_at <= current < event.results_at,
                      "needs_checkin": confirmed and not booking.checked_in and event.starts_at <= current < event.ends_at,
                      "can_pick": confirmed and booking.checked_in and event.ends_at <= current < event.results_at,
                      "results": [item for item in connections if item["event_id"] == event.pk],
                      "can_request": eligible and event.status == "scheduled" and current < event.seating_at})
    personas = [{"key": key, "name": name, "selected": persona_key(key) == request.member.key} for key, name in PERSONAS.items()]
    payments = list(Payment.objects.filter(sandbox=request.sandbox, booking__member=request.member).select_related("booking__event").order_by("-created_at"))
    for payment in payments:
        payment.display_amount = Decimal(payment.amount_paise) / 100
    return {"sandbox": request.sandbox, "member": request.member, "clock_time": current,
            "next_milestone": clock.next_milestone(request.sandbox), "personas": personas,
            "cards": cards, "error": error, "payments": payments, "connections": connections,
            "host_code": policy.HOST_CODE_DEMO,
            "appeal_max_chars": policy.APPEAL_MAX_CHARS,
            "ledger": CreditLedger.objects.filter(sandbox=request.sandbox, member=request.member).select_related("booking__event").order_by("-created_at"),
            "venue_cancel_event": Event.objects.filter(sandbox=request.sandbox, status="scheduled", starts_at__gt=current).first()}


@require_safe
@sandbox_required
def home(request):
    return render(request, "app/home.html", home_context(request))


@require_POST
@sandbox_required
def request_seat(request, event_id):
    try:
        set_seat_request(request.sandbox, request.member, event_id, request.POST.get("action", "request"))
    except ValueError as error:
        return render(request, "app/home.html", home_context(request, str(error)), status=400)
    return redirect("app-home")


@require_POST
@sandbox_required
def confirm_credit(request, booking_id):
    try:
        booking_service.confirm_credit(request.sandbox, request.member, booking_id)
    except ValueError as error:
        return render(request, "app/home.html", home_context(request, str(error)), status=400)
    return redirect("app-home")


@require_http_methods(["GET", "POST"])
@sandbox_required
def checkout(request, booking_id):
    result = ""
    try:
        if request.method == "POST":
            payment, result = booking_service.settle_checkout(request.sandbox, request.member, booking_id,
                                                             request.POST.get("payment_id"), request.POST.get("outcome"))
        else:
            payment = booking_service.start_checkout(request.sandbox, request.member, booking_id)
    except ValueError as error:
        return render(request, "app/home.html", home_context(request, str(error)), status=400)
    booking = own_object(Booking, request.sandbox, pk=booking_id, member=request.member)
    context = home_context(request)
    context.update(booking=booking, payment=payment, result=result, price=Decimal(payment.amount_paise) / 100,
                   gst_percent=round(policy.GST_RATE_ASSUMED * 100))
    return render(request, "app/checkout.html", context)


@require_POST
@sandbox_required
def cancel_booking(request, booking_id):
    booking_service.cancel(request.sandbox, request.member, booking_id)
    return redirect("app-home")


@require_POST
@sandbox_required
def venue_cancel(request):
    event = Event.objects.filter(sandbox=request.sandbox, status="scheduled", starts_at__gt=request.sandbox.now()).first()
    if event:
        booking_service.cancel_event(request.sandbox, event.pk)
    return redirect("app-home")


@require_safe
@sandbox_required
def table(request, event_id):
    event, booking = consent.participant_event(request.sandbox, request.member, event_id, "reveal")
    others = Booking.objects.filter(sandbox=request.sandbox, event=event, state="confirmed").exclude(member=request.member).select_related("member")
    blocked = consent.blocked_ids(request.sandbox, request.member)
    profiles = [consent.preview(other.member) for other in others if other.member_id not in blocked]
    context = home_context(request)
    current = request.sandbox.now()
    context.update(event=event, booking=booking, profiles=profiles, prompts=policy.CONVERSATION_PROMPTS,
                   emergency_number=policy.EMERGENCY_NUMBER, host_code=policy.HOST_CODE_DEMO,
                   can_checkin=event.starts_at <= current < event.ends_at,
                   can_pick=booking.checked_in and event.ends_at <= current < event.results_at)
    return render(request, "app/table.html", context)


@require_POST
@sandbox_required
def checkin(request, event_id):
    try:
        consent.check_in(request.sandbox, request.member, event_id, request.POST.get("host_code", ""))
    except ValueError as error:
        return render(request, "app/home.html", home_context(request, str(error)), status=400)
    return redirect("table", event_id=event_id)


@require_http_methods(["GET", "POST"])
@sandbox_required
def picks(request, event_id):
    event, _ = consent.participant_event(request.sandbox, request.member, event_id, "picks")
    error, saved = "", False
    if request.method == "POST":
        try:
            consent.set_picks(request.sandbox, request.member, event_id, request.POST.getlist("picks"))
            saved = True
        except ValueError as problem:
            error = str(problem)
    selected = set(Pick.objects.filter(sandbox=request.sandbox, event=event, picker=request.member).values_list("picked_id", flat=True))
    candidates = [consent.preview(booking.member) for booking in consent.pick_candidates(request.sandbox, request.member, event)]
    for candidate in candidates:
        candidate["selected"] = candidate["id"] in selected
    context = home_context(request, error)
    context.update(event=event, candidates=candidates, max_picks=policy.MAX_PICKS, saved=saved)
    return render(request, "app/picks.html", context, status=400 if error else 200)


@require_http_methods(["GET", "POST"])
@sandbox_required
def conversation(request, match_id):
    match = messaging.owned_match(request.sandbox, request.member, match_id)
    error = ""
    if request.method == "POST":
        try:
            messaging.send_message(request.sandbox, request.member, match_id, request.POST.get("body", ""))
            return redirect("conversation", match_id=match_id)
        except ValueError as problem:
            error = str(problem)
    active = messaging.is_open(request.sandbox, request.member, match)
    context = home_context(request, error)
    context.update(match=match, connection_open=active, max_chars=policy.MESSAGE_MAX_CHARS,
                   partner=consent.preview(messaging.counterpart(match, request.member)) if active else None,
                   thread_messages=Message.objects.filter(sandbox=request.sandbox, match=match, hidden=False).select_related("sender") if active else [])
    return render(request, "app/conversation.html", context, status=400 if error else 200)


@require_POST
@sandbox_required
def unmatch(request, match_id):
    messaging.end_match(request.sandbox, request.member, match_id)
    return redirect("conversation", match_id=match_id)
