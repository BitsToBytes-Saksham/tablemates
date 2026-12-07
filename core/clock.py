"""Per-sandbox time and ordered, idempotent milestone dispatch."""

import math
from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from core import policy
from core.models import Booking, Event, Sandbox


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
    """Run the approved script at each scheduled milestone; reveal itself only sets its flag."""
    if label == "seating":
        from core.services.seating_service import seat_event

        seat_event(sandbox, event.pk)
    else:
        from core.services import picks

        if label == "table starts":
            picks.scripted_checkins(sandbox, event)
        elif label == "table ends (picks open)":
            picks.scripted_picks(sandbox, event)
        elif label == "results":
            picks.finish_results(sandbox, event.pk)


@transaction.atomic
def advance(sandbox):
    """Process due milestones once, under a lock on this sandbox."""
    locked = Sandbox.objects.select_for_update().get(pk=sandbox.pk)
    current = now(locked)
    from core.services.booking import expire_holds

    while True:
        due = next((item for item in milestones(locked)
                    if item["at"] <= current and not getattr(item["event"], item["flag"])), None)
        expiry = Booking.objects.filter(sandbox=locked, state="held", hold_expires_at__lte=current).order_by("hold_expires_at").values_list("hold_expires_at", flat=True).first()
        if expiry is not None and (due is None or expiry <= due["at"]):
            expire_holds(locked, expiry)
        elif due:
            event = due["event"]
            handle_milestone(locked, event, due["label"])
            setattr(event, due["flag"], True)
            event.save(update_fields=[due["flag"]])
        else:
            return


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
