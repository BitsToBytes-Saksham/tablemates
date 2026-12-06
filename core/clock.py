"""Per-sandbox time and ordered, idempotent milestone dispatch."""

import math
from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from core import policy
from core.models import Event, Sandbox


def now(sandbox):
    """Return wall time plus this sandbox's offset, never another evaluator's."""
    return timezone.now() + timedelta(seconds=sandbox.clock_offset_seconds)


def milestones(sandbox):
    """Return the visible milestones in chronological order for scheduled tables."""
    result = []
    for event in Event.objects.filter(sandbox=sandbox, status="scheduled"):
        for at, label, flag in (
            (event.seating_at, "seating", "seating_done"),
            (event.reveal_at, "reveal", "reveal_done"),
            (event.starts_at, "table starts", "checkin_done"),
            (event.ends_at, "table ends (picks open)", "picks_scripted_done"),
            (event.results_at, "results", "results_done"),
        ):
            result.append({"at": at, "label": label, "flag": flag, "event": event})
    return sorted(result, key=lambda item: (item["at"], str(item["event"].pk)))


def next_milestone(sandbox):
    """Find the next visible skip target; hold expiry is never a skip target."""
    return next((item for item in milestones(sandbox) if item["at"] > now(sandbox)), None)


def handle_milestone(sandbox, event, label):
    """CP2 dispatch stub; seating/expiry arrive in CP3 and consent handlers in CP4."""


@transaction.atomic
def advance(sandbox):
    """Process due milestones once, under a lock on this sandbox."""
    locked = Sandbox.objects.select_for_update().get(pk=sandbox.pk)
    current = now(locked)
    for item in milestones(locked):
        event = item["event"]
        if item["at"] <= current and not getattr(event, item["flag"]):
            handle_milestone(locked, event, item["label"])
            setattr(event, item["flag"], True)
            event.save(update_fields=[item["flag"]])


@transaction.atomic
def skip_ahead(sandbox):
    """Move this clock to its next visible milestone plus the approved padding."""
    locked = Sandbox.objects.select_for_update().get(pk=sandbox.pk)
    target = next_milestone(locked)
    if target is None:
        return
    locked.clock_offset_seconds = math.ceil(
        (target["at"] + policy.CLOCK_SKIP_PADDING - timezone.now()).total_seconds()
    )
    locked.save(update_fields=["clock_offset_seconds"])
    sandbox.clock_offset_seconds = locked.clock_offset_seconds
    advance(locked)
