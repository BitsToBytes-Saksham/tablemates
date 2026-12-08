import hmac
import uuid
from functools import wraps

from django.core.exceptions import ValidationError
from django.db import transaction
from django.http import Http404
from django.middleware.csrf import rotate_token
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from core import clock, policy
from core.models import Event, Member, Sandbox, SeatRequest
from core.seed import PERSONAS, persona_key, seed


def authenticate_demo(username, password):
    """Match only the published demo logins, with constant-time byte comparisons."""
    for persona in PERSONAS:
        user_ok = hmac.compare_digest(username.encode(), f"{persona}.demo".encode())
        password_ok = hmac.compare_digest(password.encode(), f"tablemates-{persona}".encode())
        if user_ok and password_ok:
            return persona
    return None


@transaction.atomic
def purge_idle():
    """Delete at most the approved batch of wall-clock-expired sandboxes."""
    cutoff = timezone.now() - policy.SANDBOX_IDLE_EXPIRY
    ids = list(Sandbox.objects.filter(last_seen_at__lt=cutoff).order_by("last_seen_at").values_list("pk", flat=True)[:policy.SANDBOX_PURGE_BATCH])
    stale = Sandbox.objects.filter(pk__in=ids, last_seen_at__lt=cutoff)
    _, counts = stale.delete()
    return counts.get("core.Sandbox", 0)


@transaction.atomic
def create_sandbox(persona, purge=True):
    """Seed a private world; internal self-checks may suppress unrelated idle cleanup."""
    if persona not in PERSONAS:
        raise Http404
    if purge:
        purge_idle()
    sandbox = Sandbox.objects.create(lead_persona=persona)
    seed(sandbox)
    return sandbox


def bind_session(request, sandbox):
    """Invalidate the previous session and bind only the new world's lead persona."""
    member = Member.objects.get(sandbox=sandbox, key=persona_key(sandbox.lead_persona))
    request.session.flush()
    request.session["sandbox_id"] = str(sandbox.pk)
    request.session["member_id"] = str(member.pk)
    rotate_token(request)


def sandbox_required(view):
    """Scope every app request to a valid session, then advance only its world."""
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        try:
            sandbox_id = uuid.UUID(request.session.get("sandbox_id", ""))
            member_id = uuid.UUID(request.session.get("member_id", ""))
        except (ValueError, TypeError, AttributeError):
            request.session.flush()
            return redirect("login")
        with transaction.atomic():
            sandbox = Sandbox.objects.select_for_update().filter(pk=sandbox_id).first()
            member = Member.objects.filter(sandbox=sandbox, pk=member_id, kind__in=["persona", "moderator"], driven=True).first() if sandbox else None
            if member is None:
                request.session.flush()
                return redirect("login")
            wall_time = timezone.now()
            if sandbox.last_seen_at < wall_time - policy.SANDBOX_IDLE_EXPIRY:
                sandbox.delete()
                request.session.flush()
                return redirect("login")
            sandbox.last_seen_at = wall_time
            sandbox.save(update_fields=["last_seen_at"])
            request.sandbox, request.member = sandbox, member
            clock.advance(sandbox)
            member.refresh_from_db()
            try:
                response = view(request, *args, **kwargs)
            except Http404:
                # A refused late request must not roll back due result/pick cleanup.
                response = render(request, "errors/404.html", status=404)
            response["Cache-Control"] = "no-store"
            return response
    return wrapped


def own_object(model, sandbox, **filters):
    """Return a caller-scoped object; malformed and foreign IDs look missing."""
    try:
        return get_object_or_404(model, sandbox=sandbox, **filters)
    except (ValueError, ValidationError):
        raise Http404 from None


@transaction.atomic
def reset_sandbox(request):
    """Replace just this session's sandbox, preserving its original lead persona."""
    replacement = create_sandbox(request.sandbox.lead_persona)
    request.sandbox.delete()
    bind_session(request, replacement)


@transaction.atomic
def set_seat_request(sandbox, member, event_id, action):
    """Request or withdraw for the caller before the scheduled seating cutoff."""
    event = own_object(Event.objects.select_for_update(), sandbox, pk=event_id)
    if member.sandbox_id != sandbox.pk or member.kind != "persona":
        raise Http404
    if action not in ("request", "withdraw"):
        raise ValueError("Choose request or withdraw.")
    if event.status != "scheduled" or sandbox.now() >= event.seating_at:
        raise ValueError("Seat requests for this table are closed.")
    if member.restricted or member.age is None or member.age < policy.ADULT_AGE:
        raise ValueError("You can't request a seat while your account is restricted or ineligible.")
    SeatRequest.objects.update_or_create(
        sandbox=sandbox, event=event, member=member,
        defaults={"status": "requested" if action == "request" else "withdrawn", "created_at": sandbox.now()},
    )
