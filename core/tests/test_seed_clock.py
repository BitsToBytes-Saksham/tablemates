from datetime import datetime, timedelta, timezone as dt_timezone
from unittest.mock import patch
from zoneinfo import ZoneInfo

from django.db import IntegrityError, transaction
from django.test import TestCase

from core import clock, policy
from core.models import Event, Member, Sandbox, SeatRequest
from core.seed import E1_REQUESTS, E2_REQUESTS, PERSONAS, ROSTER, persona_key
from core.services.sandbox import create_sandbox

WALL_TIME = datetime(2026, 12, 5, 20, tzinfo=dt_timezone.utc)


class SeedClockTests(TestCase):
    def setUp(self):
        self.time = patch("django.utils.timezone.now", return_value=WALL_TIME)
        self.time.start()
        self.addCleanup(self.time.stop)
        self.world = create_sandbox("priya")

    def test_exact_named_roster_and_policy_defaults(self):
        members = Member.objects.filter(sandbox=self.world)
        self.assertEqual(members.count(), 16)
        self.assertEqual(members.filter(kind="persona").count(), 3)
        self.assertEqual(members.filter(kind="synthetic").count(), 12)
        self.assertEqual(members.filter(kind="moderator").count(), 1)
        self.assertSetEqual(set(members.values_list("key", flat=True)), {row[0] for row in ROSTER} | {"neha"})
        self.assertEqual(list(members.filter(driven=True).values_list("key", flat=True)), ["priya"])
        self.assertFalse(members.exclude(kind="moderator").exclude(intent="Serious dating").exists())
        self.assertFalse(members.filter(same_gender_ok=True).exists())
        self.assertFalse(members.filter(last_seated_at__isnull=False).exists())
        for member in members:
            self.assertEqual(member.free_credits, policy.FREE_FIRST_TABLE_CREDITS if member.kind == "persona" else 0)
        self.assertIsNone(members.get(key="neha").age)

    def test_dates_are_based_on_ist_creation_day(self):
        first, second = Event.objects.filter(sandbox=self.world)
        ist = ZoneInfo("Asia/Kolkata")
        self.assertEqual(first.starts_at.astimezone(ist), datetime(2026, 12, 9, 17, 30, tzinfo=ist))
        self.assertEqual(second.starts_at.astimezone(ist), datetime(2026, 12, 16, 11, tzinfo=ist))
        self.assertEqual(first.title, "Wednesday evening table")
        self.assertEqual(second.title, "Wednesday brunch table")
        for event in (first, second):
            self.assertEqual(event.ends_at - event.starts_at, policy.TABLE_LENGTH)
            self.assertEqual(event.capacity, policy.SEATS_MAX)
            self.assertEqual(event.price_paise, policy.PRICE_PAISE)
            self.assertIn("fictional", event.venue_name)
            self.assertIn("fictional", event.venue_address)

    def test_seeded_requests_and_waits_match_appendix_b(self):
        first, second = Event.objects.filter(sandbox=self.world)
        for event, keys in ((first, E1_REQUESTS), (second, E2_REQUESTS)):
            requests = SeatRequest.objects.filter(sandbox=self.world, event=event)
            self.assertSetEqual(set(requests.values_list("member__key", flat=True)), set(keys))
            self.assertFalse(requests.exclude(status="requested").exists())
        for key, _, _, _, _, _, wait, _ in ROSTER:
            member = Member.objects.get(sandbox=self.world, key=key)
            if key == "joseph":
                self.assertEqual(member.joined_at, first.seating_at + timedelta(days=3))
                self.assertEqual(member.wait_weeks(second.seating_at), 0)
            else:
                self.assertEqual(member.wait_weeks(first.seating_at), wait)
                self.assertEqual(member.wait_weeks(second.seating_at), wait + 1)

    def test_other_leads_seed_priya_and_drive_only_the_selected_persona(self):
        for persona in ("arjun", "vikram", "moderator"):
            world = create_sandbox(persona)
            event = Event.objects.filter(sandbox=world).first()
            self.assertSetEqual(set(SeatRequest.objects.filter(sandbox=world, event=event).values_list("member__key", flat=True)), set(E1_REQUESTS) | {"priya"})
            self.assertEqual(list(Member.objects.filter(sandbox=world, driven=True).values_list("key", flat=True)), [persona_key(persona)])

    def test_seed_is_deterministic_except_identifiers(self):
        second = create_sandbox("priya")
        fields = ["key", "gender", "seeks", "age", "joined_at", "kind", "free_credits"]
        self.assertEqual(list(Member.objects.filter(sandbox=self.world).order_by("key").values(*fields)),
                         list(Member.objects.filter(sandbox=second).order_by("key").values(*fields)))
        self.assertNotEqual(self.world.pk, second.pk)

    def test_database_constraints_preserve_credit_and_request_invariants(self):
        member = Member.objects.get(sandbox=self.world, key="priya")
        with self.assertRaises(IntegrityError), transaction.atomic():
            Member.objects.filter(pk=member.pk).update(free_credits=-1)
        member.refresh_from_db()
        self.assertEqual(member.free_credits, policy.FREE_FIRST_TABLE_CREDITS)
        existing = SeatRequest.objects.filter(sandbox=self.world).first()
        with self.assertRaises(IntegrityError), transaction.atomic():
            SeatRequest.objects.create(sandbox=self.world, event=existing.event, member=existing.member, created_at=self.world.now())

    def test_clock_is_per_sandbox_and_skip_targets_are_visible_only(self):
        second = create_sandbox("priya")
        first = Event.objects.filter(sandbox=self.world).first()
        clock.skip_ahead(self.world)
        self.assertEqual(self.world.now(), first.seating_at + policy.CLOCK_SKIP_PADDING)
        second.refresh_from_db()
        self.assertEqual(second.now(), WALL_TIME)
        self.assertEqual(clock.next_milestone(self.world)["label"], "reveal")
        self.assertNotIn("hold expiry", [item["label"] for item in clock.milestones(self.world)])

    def test_advance_is_ordered_idempotent_and_transactional(self):
        items = clock.milestones(self.world)
        self.world.clock_offset_seconds = int((items[-1]["at"] - WALL_TIME).total_seconds()) + 1
        self.world.save(update_fields=["clock_offset_seconds"])
        with patch("core.clock.handle_milestone") as handler:
            clock.advance(self.world)
            self.assertEqual([call.args[2] for call in handler.call_args_list], [item["label"] for item in items])
            clock.advance(self.world)
            self.assertEqual(handler.call_count, len(items))
        self.assertIsNone(clock.next_milestone(self.world))
        original = self.world.clock_offset_seconds
        clock.skip_ahead(self.world)
        self.assertEqual(self.world.clock_offset_seconds, original)

        failing = create_sandbox("vikram")
        failing.clock_offset_seconds = self.world.clock_offset_seconds
        failing.save(update_fields=["clock_offset_seconds"])
        with patch("core.clock.handle_milestone", side_effect=[None, RuntimeError("handler failed")]):
            with self.assertRaises(RuntimeError):
                clock.advance(failing)
        self.assertFalse(Event.objects.filter(sandbox=failing, seating_done=True).exists())

    def test_cancelled_events_are_not_processed_or_skip_targets(self):
        Event.objects.filter(sandbox=self.world).update(status="cancelled")
        self.assertIsNone(clock.next_milestone(self.world))
        self.assertEqual(clock.milestones(self.world), [])
