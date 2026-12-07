from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_POST

from core import clock, policy
from core.forms import DemoLoginForm
from core.models import Booking, Member
from core.ratelimit import allow_action, client_ip
from core.seed import PERSONAS, persona_key
from core.services import sandbox as service


def _start(request, persona):
    if not allow_action("sandbox_create_per_ip_hour", client_ip(request)):
        return render(request, "public/login.html", {"form": DemoLoginForm(), "error": "Too many demo starts. Please try again in an hour."}, status=429)
    sandbox = service.create_sandbox(persona)
    service.bind_session(request, sandbox)
    return redirect("app-home")


@never_cache
@require_http_methods(["GET", "POST"])
def login(request):
    form = DemoLoginForm(request.POST if request.method == "POST" else None)
    error = ""
    if request.method == "POST" and form.is_valid():
        persona = service.authenticate_demo(**form.cleaned_data)
        if persona:
            return _start(request, persona)
        error = "Use one of the published demo logins below."
    return render(request, "public/login.html", {"form": form, "error": error}, status=400 if request.method == "POST" else 200)


@never_cache
@require_POST
def start(request, persona):
    if persona not in PERSONAS:
        raise Http404
    return _start(request, persona)


@require_POST
@service.sandbox_required
def switch_persona(request, key):
    if key not in PERSONAS:
        raise Http404
    member = service.own_object(Member, request.sandbox, key=persona_key(key), kind__in=["persona", "moderator"])
    member.driven = True
    member.save(update_fields=["driven"])
    request.session["member_id"] = str(member.pk)
    return redirect("app-home")


@require_POST
@service.sandbox_required
def skip(request):
    target = clock.next_milestone(request.sandbox)
    if target is None:
        return redirect("app-home")
    token = f"{target['event'].pk}:{target['label']}:{target['at'].isoformat()}"
    current, destination = request.sandbox.now(), target["at"] + policy.CLOCK_SKIP_PADDING
    warnings = []
    for booking in Booking.objects.filter(sandbox=request.sandbox, member=request.member, state__in=Booking.ACTIVE).select_related("event"):
        if booking.state == "held" and current < booking.hold_expires_at <= destination:
            warnings.append({"kind": "hold", "time": booking.hold_expires_at})
        elif booking.state == "confirmed" and not booking.checked_in and current < booking.event.ends_at <= destination:
            warnings.append({"kind": "checkin", "time": booking.event.ends_at})
    if request.POST.get("confirm") == "yes" and request.POST.get("target") != token:
        return redirect("app-home")
    if warnings and request.POST.get("confirm") != "yes":
        from core.views.member import home_context

        context = home_context(request)
        context.update(skip_warnings=warnings, skip_target=token)
        return render(request, "app/skip_confirm.html", context)
    clock.skip_ahead(request.sandbox)
    return redirect("app-home")


@require_POST
@service.sandbox_required
def reset(request):
    if not allow_action("sandbox_create_per_ip_hour", client_ip(request)):
        return render(request, "errors/rate_limit.html", status=429)
    service.reset_sandbox(request)
    return redirect("app-home")


@require_POST
@service.sandbox_required
def delete(request):
    request.sandbox.delete()
    request.session.flush()
    return redirect("home")


@require_POST
def logout(request):
    request.session.flush()
    return redirect("home")
