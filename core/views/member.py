from decimal import Decimal

from django.shortcuts import redirect, render
from django.views.decorators.http import require_safe, require_POST, require_http_methods

from core import clock, policy
from core.models import Booking, CreditLedger, Event, Payment, SeatRequest
from core.seed import PERSONAS, persona_key
from core.services import booking as booking_service
from core.services.sandbox import own_object, sandbox_required, set_seat_request


def home_context(request, error=""):
    current = request.sandbox.now()
    requests = {item.event_id: item for item in SeatRequest.objects.filter(sandbox=request.sandbox, member=request.member)}
    cards = []
    bookings = {}
    for booking in Booking.objects.filter(sandbox=request.sandbox, member=request.member).order_by("-created_at", "-pk"):
        booking.state_label = booking.get_state_display().replace("_", " ").capitalize()
        bookings.setdefault(booking.event_id, booking)
    eligible = request.member.kind == "persona" and not request.member.restricted and request.member.age is not None and request.member.age >= policy.ADULT_AGE
    for event in Event.objects.filter(sandbox=request.sandbox):
        seat_request = requests.get(event.pk)
        reason = policy.SEATING_REASONS.get(seat_request.reason_code, "") if seat_request else ""
        cards.append({"event": event, "seat_request": seat_request, "booking": bookings.get(event.pk),
                      "reason": reason.format(position=seat_request.queue_position) if seat_request else "",
                      "free_cancellation": current <= event.reveal_at,
                      "can_request": eligible and event.status == "scheduled" and current < event.seating_at})
    personas = [{"key": key, "name": name, "selected": persona_key(key) == request.member.key} for key, name in PERSONAS.items()]
    payments = list(Payment.objects.filter(sandbox=request.sandbox, booking__member=request.member).select_related("booking__event").order_by("-created_at"))
    for payment in payments:
        payment.display_amount = Decimal(payment.amount_paise) / 100
    return {"sandbox": request.sandbox, "member": request.member, "clock_time": current,
            "next_milestone": clock.next_milestone(request.sandbox), "personas": personas,
            "cards": cards, "error": error, "payments": payments,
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
