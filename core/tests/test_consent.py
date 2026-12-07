import time
import uuid
from datetime import timedelta
from unittest.mock import patch

from django.core.cache import cache
from django.db import IntegrityError, transaction
from django.http import Http404
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from core import clock, policy
from core.models import Block, Booking, Event, Match, Member, Message, Pick, PriorPair
from core.services import booking, messaging, picks
from core.services.sandbox import create_sandbox
from core.tests.test_booking import BASE_TIME, booking_world


@override_settings(SECURE_SSL_REDIRECT=False, DEBUG=False, ALLOWED_HOSTS=["testserver"])
class ConsentTests(TestCase):
    def setUp(self):
        cache.clear()
        self.wall = patch("django.utils.timezone.now", return_value=BASE_TIME)
        self.wall.start()
        self.addCleanup(self.wall.stop)
        self.world, self.members, self.events = booking_world()
        self.event = self.events[0]
        self.a, self.b, self.c, self.d = self.members[:4]
        for member in self.members[:4]:
            held = booking.offer_seat(self.world, member, self.event.pk)
            Booking.objects.filter(pk=held.pk).update(state="confirmed", pay_mode="auto", checked_in=True)
            member.line = f"Only the permitted preview of {member.key}."
            member.save(update_fields=["line"])
        self.at(self.event.ends_at + timedelta(minutes=1))

    def at(self, moment):
        self.world.clock_offset_seconds = int((moment - BASE_TIME).total_seconds())
        self.world.save(update_fields=["clock_offset_seconds"])

    def browser(self, member, world=None, csrf=False):
        client = Client(enforce_csrf_checks=csrf)
        session = client.session
        session["sandbox_id"] = str((world or self.world).pk)
        session["member_id"] = str(member.pk)
        session.save()
        return client

    def match_pair(self):
        picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
        picks.set_picks(self.world, self.b, self.event.pk, [self.a.pk])
        self.at(self.event.results_at)
        picks.finish_results(self.world, self.event.pk)
        return Match.objects.get(sandbox=self.world)

    def test_all_four_truth_table_rows_reveal_only_mutual_interest(self):
        for a_picks, b_picks in ((False, False), (True, False), (False, True), (True, True)):
            with transaction.atomic():
                picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk] if a_picks else [])
                picks.set_picks(self.world, self.b, self.event.pk, [self.a.pk] if b_picks else [])
                self.assertFalse(Match.objects.filter(sandbox=self.world).exists())
                self.at(self.event.results_at)
                picks.finish_results(self.world, self.event.pk)
                matches = Match.objects.filter(sandbox=self.world)
                self.assertEqual(matches.count(), int(a_picks and b_picks))
                self.assertFalse(Pick.objects.filter(sandbox=self.world, event=self.event).exists())
                self.assertEqual(PriorPair.objects.filter(sandbox=self.world, event=self.event).count(), 6)
                for member in self.members[:4]:
                    member.refresh_from_db()
                    self.assertEqual(member.last_seated_at, self.event.starts_at)
                for member in (self.a, self.b):
                    response = self.browser(member).get("/app/")
                    if a_picks and b_picks:
                        self.assertContains(response, "It's mutual with")
                    else:
                        self.assertContains(response, "No mutual picks this time. Nobody will ever see who picked whom.")
                transaction.set_rollback(True)
            self.at(self.event.ends_at + timedelta(minutes=1))

    def test_two_pick_limit_replay_change_and_clear(self):
        picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk, self.c.pk])
        before = list(Pick.objects.filter(sandbox=self.world, picker=self.a).order_by("pk").values("pk", "picked_id", "created_at"))
        picks.set_picks(self.world, self.a, self.event.pk, [self.c.pk, self.b.pk, self.b.pk])
        self.assertEqual(before, list(Pick.objects.filter(sandbox=self.world, picker=self.a).order_by("pk").values("pk", "picked_id", "created_at")))
        with self.assertRaises(ValueError):
            picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk, self.c.pk, self.d.pk])
        self.assertEqual(Pick.objects.filter(sandbox=self.world, picker=self.a).count(), 2)
        picks.set_picks(self.world, self.a, self.event.pk, [self.d.pk])
        self.assertEqual(list(Pick.objects.filter(sandbox=self.world, picker=self.a).values_list("picked_id", flat=True)), [self.d.pk])
        picks.set_picks(self.world, self.a, self.event.pk, [])
        self.assertFalse(Pick.objects.filter(sandbox=self.world, picker=self.a).exists())

    def test_no_show_self_outsider_and_bad_ids_cannot_be_picked(self):
        Booking.objects.filter(sandbox=self.world, event=self.event, member=self.d).update(checked_in=False)
        for target in (self.a.pk, self.d.pk, self.members[4].pk, uuid.uuid4(), "invalid"):
            with self.assertRaises(ValueError):
                picks.set_picks(self.world, self.a, self.event.pk, [target])
        with self.assertRaises(Http404):
            picks.set_picks(self.world, self.d, self.event.pk, [self.a.pk])
        with self.assertRaises(Http404):
            picks.set_picks(self.world, self.members[4], self.event.pk, [self.a.pk])
        self.assertEqual(Pick.objects.count(), 0)

    def test_pick_window_boundaries_and_results_replay(self):
        self.at(self.event.ends_at - timedelta(seconds=1))
        with self.assertRaises(Http404):
            picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
        self.at(self.event.ends_at)
        picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
        picks.set_picks(self.world, self.b, self.event.pk, [self.a.pk])
        self.at(self.event.results_at)
        with self.assertRaises(Http404):
            picks.set_picks(self.world, self.a, self.event.pk, [])
        picks.finish_results(self.world, self.event.pk)
        snapshot = list(Match.objects.filter(sandbox=self.world).values())
        picks.finish_results(self.world, self.event.pk)
        self.assertEqual(list(Match.objects.filter(sandbox=self.world).values()), snapshot)
        self.assertEqual(PriorPair.objects.filter(sandbox=self.world).count(), 6)
        self.assertFalse(Pick.objects.filter(sandbox=self.world).exists())

    def test_block_either_direction_voids_pair_before_results(self):
        for left, right in ((self.a, self.b), (self.b, self.a)):
            with transaction.atomic():
                picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
                picks.set_picks(self.world, self.b, self.event.pk, [self.a.pk])
                Block.objects.create(sandbox=self.world, blocker=left, blocked=right, created_at=self.world.now())
                with self.assertRaises(ValueError):
                    picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
                self.at(self.event.results_at)
                picks.finish_results(self.world, self.event.pk)
                self.assertFalse(Match.objects.filter(sandbox=self.world).exists())
                self.assertFalse(Pick.objects.filter(sandbox=self.world).exists())
                transaction.set_rollback(True)
            self.at(self.event.ends_at + timedelta(minutes=1))

    def test_all_picks_are_deleted_including_invalid_or_one_sided_rows(self):
        picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
        Pick.objects.create(sandbox=self.world, event=self.event, picker=self.members[5], picked=self.a, created_at=self.world.now())
        self.at(self.event.results_at)
        picks.finish_results(self.world, self.event.pk)
        self.assertFalse(Pick.objects.filter(sandbox=self.world).exists())
        self.assertFalse(Match.objects.filter(sandbox=self.world).exists())

    def test_refused_late_post_still_commits_due_pick_cleanup(self):
        picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
        self.at(self.event.results_at)
        response = self.browser(self.a).post(reverse("picks", args=[self.event.pk]), {"picks": [self.b.pk]})
        self.assertEqual(response.status_code, 404)
        self.assertFalse(Pick.objects.filter(sandbox=self.world).exists())
        self.event.refresh_from_db()
        self.assertTrue(self.event.results_done)

    def test_no_show_gets_no_history_and_cannot_form_match_from_forged_picks(self):
        Booking.objects.filter(sandbox=self.world, event=self.event, member=self.b).update(checked_in=False)
        Pick.objects.bulk_create([Pick(sandbox=self.world, event=self.event, picker=self.a, picked=self.b, created_at=self.world.now()),
                                  Pick(sandbox=self.world, event=self.event, picker=self.b, picked=self.a, created_at=self.world.now())])
        self.at(self.event.results_at)
        picks.finish_results(self.world, self.event.pk)
        self.assertFalse(Match.objects.filter(sandbox=self.world).exists())
        self.b.refresh_from_db()
        self.assertIsNone(self.b.last_seated_at)
        self.assertEqual(PriorPair.objects.filter(sandbox=self.world).count(), 3)

    def test_reveal_and_venue_are_gated_by_membership_and_time(self):
        client = self.browser(self.a)
        route = reverse("table", args=[self.event.pk])
        self.at(self.event.reveal_at - timedelta(seconds=1))
        self.assertEqual(client.get(route).status_code, 404)
        self.at(self.event.reveal_at)
        response = client.get(route)
        self.assertContains(response, self.event.venue_name)
        self.assertContains(response, self.event.venue_address)
        self.assertEqual(len(response.context["profiles"]), 3)
        for profile in response.context["profiles"]:
            self.assertEqual(profile["age_band"], "27–29")
            for forbidden in ("age", "gender", "seeks", "area", "same_gender_ok"):
                self.assertNotIn(forbidden, profile)
        self.assertEqual(self.browser(self.members[4]).get(route).status_code, 404)
        self.at(self.event.results_at)
        self.assertEqual(client.get(route).status_code, 404)

    def test_own_selection_is_the_only_selection_exposed(self):
        picks.set_picks(self.world, self.b, self.event.pk, [self.a.pk])
        client = self.browser(self.a)
        response = client.get(reverse("picks", args=[self.event.pk]), {"member_id": self.b.pk})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(any(person["selected"] for person in response.context["candidates"]))
        picks.set_picks(self.world, self.a, self.event.pk, [self.c.pk])
        response = client.get(reverse("picks", args=[self.event.pk]))
        self.assertEqual([person["id"] for person in response.context["candidates"] if person["selected"]], [self.c.pk])

    def test_moderator_and_cross_sandbox_cannot_read_or_write_object_routes(self):
        foreign = create_sandbox("moderator")
        mod = Member.objects.get(sandbox=foreign, key="neha")
        foreign_client = self.browser(mod, foreign)
        for name in ("table", "picks", "checkin"):
            route = reverse(name, args=[self.event.pk])
            method = foreign_client.post if name == "checkin" else foreign_client.get
            self.assertEqual(method(route).status_code, 404)
        moderator = Member.objects.create(sandbox=self.world, key="neha", first_name="Neha", kind="moderator", driven=True, joined_at=BASE_TIME)
        for name in ("table", "picks"):
            self.assertEqual(self.browser(moderator).get(reverse(name, args=[self.event.pk])).status_code, 404)
        match = self.match_pair()
        for outsider in (self.c, moderator):
            client = self.browser(outsider)
            for name in ("conversation", "unmatch"):
                route = reverse(name, args=[match.pk])
                self.assertEqual(client.post(route, {"body": "forged"}).status_code, 404)
            self.assertEqual(client.get(reverse("conversation", args=[match.pk])).status_code, 404)
        self.assertEqual(foreign_client.get(reverse("conversation", args=[match.pk])).status_code, 404)

    def test_checkin_window_code_and_replay(self):
        Booking.objects.filter(sandbox=self.world, member=self.a).update(checked_in=False)
        self.at(self.event.starts_at - timedelta(seconds=1))
        with self.assertRaises(ValueError):
            picks.check_in(self.world, self.a, self.event.pk, policy.HOST_CODE_DEMO)
        self.at(self.event.starts_at)
        with self.assertRaises(ValueError):
            picks.check_in(self.world, self.a, self.event.pk, "wrong")
        picks.check_in(self.world, self.a, self.event.pk, policy.HOST_CODE_DEMO)
        picks.check_in(self.world, self.a, self.event.pk, policy.HOST_CODE_DEMO)
        self.assertTrue(Booking.objects.get(sandbox=self.world, event=self.event, member=self.a).checked_in)
        self.at(self.event.ends_at)
        with self.assertRaises(ValueError):
            picks.check_in(self.world, self.a, self.event.pk, policy.HOST_CODE_DEMO)

    def test_message_validation_escaping_and_rate_limit(self):
        match = self.match_pair()
        for body in ("", "  \n ", "x" * (policy.MESSAGE_MAX_CHARS + 1)):
            with self.assertRaises(ValueError):
                messaging.send_message(self.world, self.a, match.pk, body)
        unsafe_text = '<script>alert("fictional")</script>'
        created = messaging.send_message(self.world, self.a, match.pk, "  " + unsafe_text + "  ")
        self.assertEqual(created.body, unsafe_text)
        response = self.browser(self.b).get(reverse("conversation", args=[match.pk]))
        self.assertNotContains(response, unsafe_text)
        self.assertContains(response, "&lt;script&gt;")
        cache.clear()
        fixed_time = time.time()
        with patch("core.ratelimit.time.time", return_value=fixed_time):
            for _ in range(policy.RATE_LIMITS["messages_per_member_minute"]):
                messaging.send_message(self.world, self.a, match.pk, "x" * policy.MESSAGE_MAX_CHARS)
            with self.assertRaisesMessage(ValueError, "Too many messages"):
                messaging.send_message(self.world, self.a, match.pk, "one too many")

    def test_restriction_and_blocks_refuse_direct_message_posts(self):
        match = self.match_pair()
        client = self.browser(self.a)
        Member.objects.filter(pk=self.a.pk).update(restricted=True)
        response = client.post(reverse("conversation", args=[match.pk]), {"body": "not allowed"})
        self.assertEqual(response.status_code, 400)
        self.assertFalse(Message.objects.filter(sandbox=self.world).exists())
        Member.objects.filter(pk=self.a.pk).update(restricted=False)
        Block.objects.create(sandbox=self.world, blocker=self.b, blocked=self.a, created_at=self.world.now())
        response = client.post(reverse("conversation", args=[match.pk]), {"body": "still not allowed"})
        self.assertContains(response, "This connection has ended.", status_code=400)
        self.assertFalse(Message.objects.filter(sandbox=self.world).exists())

    def test_unmatch_hides_both_sides_and_never_reopens(self):
        match = self.match_pair()
        message = messaging.send_message(self.world, self.a, match.pk, "A private fictional note.")
        messaging.end_match(self.world, self.b, match.pk)
        messaging.end_match(self.world, self.a, match.pk)
        message.refresh_from_db()
        self.assertTrue(message.hidden)
        for member in (self.a, self.b):
            response = self.browser(member).get(reverse("conversation", args=[match.pk]))
            self.assertContains(response, "This connection has ended.")
            self.assertNotContains(response, message.body)
            with self.assertRaises(ValueError):
                messaging.send_message(self.world, member, match.pk, "cannot reopen")
        # Replayed results cannot replace an ended match or undo later history.
        later = self.event.starts_at + timedelta(days=10)
        Member.objects.filter(pk=self.a.pk).update(last_seated_at=later)
        picks.finish_results(self.world, self.event.pk)
        match.refresh_from_db()
        self.a.refresh_from_db()
        self.assertIsNotNone(match.ended_at)
        self.assertEqual(self.a.last_seated_at, later)
        self.assertEqual(Match.objects.filter(sandbox=self.world).count(), 1)

    def test_database_prevents_self_pick_and_duplicate_match(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Pick.objects.create(sandbox=self.world, event=self.event, picker=self.a, picked=self.a, created_at=self.world.now())
        match = self.match_pair()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Match.objects.create(sandbox=self.world, event=self.event, member_a_id=match.member_a_id,
                                 member_b_id=match.member_b_id, created_at=self.world.now())

    def test_platform_cancellation_removes_private_picks_immediately(self):
        picks.set_picks(self.world, self.a, self.event.pk, [self.b.pk])
        booking.cancel_event(self.world, self.event.pk)
        self.assertFalse(Pick.objects.filter(sandbox=self.world).exists())

    def test_csrf_on_checkin_picks_messages_and_unmatch(self):
        client = self.browser(self.a, csrf=True)
        for name in ("checkin", "picks"):
            self.assertEqual(client.post(reverse(name, args=[self.event.pk])).status_code, 403)
        match = self.match_pair()
        for name in ("conversation", "unmatch"):
            self.assertEqual(client.post(reverse(name, args=[match.pk]), {"body": "hello"}).status_code, 403)
