from django.shortcuts import redirect, render
from django.views.decorators.http import require_safe, require_POST

from core import clock, policy
from core.models import Event, SeatRequest
from core.seed import PERSONAS, persona_key
from core.services.sandbox import sandbox_required, set_seat_request


def home_context(request, error=""):
    current = request.sandbox.now()
    requests = {item.event_id: item for item in SeatRequest.objects.filter(sandbox=request.sandbox, member=request.member)}
    cards = []
    eligible = request.member.kind == "persona" and not request.member.restricted and request.member.age is not None and request.member.age >= policy.ADULT_AGE
    for event in Event.objects.filter(sandbox=request.sandbox):
        cards.append({"event": event, "seat_request": requests.get(event.pk),
                      "can_request": eligible and event.status == "scheduled" and current < event.seating_at})
    personas = [{"key": key, "name": name, "selected": persona_key(key) == request.member.key} for key, name in PERSONAS.items()]
    return {"sandbox": request.sandbox, "member": request.member, "clock_time": current,
            "next_milestone": clock.next_milestone(request.sandbox), "personas": personas,
            "cards": cards, "error": error}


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
