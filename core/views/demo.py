from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_POST

from core import clock
from core.forms import DemoLoginForm
from core.models import Member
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
