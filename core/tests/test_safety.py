import time
from contextlib import contextmanager
from datetime import timedelta
from unittest.mock import patch

from django.core.cache import cache
from django.db import transaction
from django.http import Http404
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from core import clock, policy
from core.models import AuditLog, Block, Booking, CreditLedger, Event, Match, Member, Message, Pick, Report, SeatRequest
from core.services import booking, messaging, picks, safety
from core.services.sandbox import create_sandbox, set_seat_request


@override_settings(DEBUG=False, SECURE_SSL_REDIRECT=False, ALLOWED_HOSTS=["testserver"])
class SafetyTests(TestCase):
    def setUp(self):
        cache.clear()
        self.world = create_sandbox("priya")
        self.priya = Member.objects.get(sandbox=self.world, key="priya")
        self.arjun = Member.objects.get(sandbox=self.world, key="arjun")
        self.mod = Member.objects.get(sandbox=self.world, kind="moderator")
        self.event = Event.objects.filter(sandbox=self.world).first()
        set_seat_request(self.world, self.priya, self.event.pk, "request")
        self.at(self.event.seating_at + timedelta(minutes=1))
        self.book = Booking.objects.get(sandbox=self.world, event=self.event, member=self.priya)
        booking.confirm_credit(self.world, self.priya, self.book.pk)
        self.at(self.event.reveal_at + timedelta(minutes=1))

    def at(self, instant):
        self.world.clock_offset_seconds += int((instant - self.world.now()).total_seconds()) + 1
        self.world.save(update_fields=["clock_offset_seconds"])
        clock.advance(self.world)

    def browser(self, member, world=None, csrf=False):
        Member.objects.filter(pk=member.pk).update(driven=True)
        client = Client(enforce_csrf_checks=csrf)
        session = client.session
        session["sandbox_id"], session["member_id"] = str((world or self.world).pk), str(member.pk)
        session.save()
        return client

    def match(self):
        self.at(self.event.starts_at + timedelta(minutes=1))
        picks.check_in(self.world, self.priya, self.event.pk, policy.HOST_CODE_DEMO)
        self.at(self.event.ends_at + timedelta(minutes=1))
        picks.set_picks(self.world, self.priya, self.event.pk, [self.arjun.pk])
        self.at(self.event.results_at + timedelta(minutes=1))
        return Match.objects.get(sandbox=self.world, member_a_id=min(self.priya.pk, self.arjun.pk), member_b_id=max(self.priya.pk, self.arjun.pk))

    def test_seeded_normal_report_and_implied_block(self):
        report = Report.objects.get(sandbox=self.world)
        self.assertEqual((report.reporter.key, report.subject.key, report.category, report.severity, report.status),
                         ("meera", "farhan", "spam", "normal", "open"))
        self.assertTrue(Block.objects.filter(sandbox=self.world, blocker=report.reporter, blocked=report.subject).exists())
        self.assertFalse(report.subject.restricted)

    def test_block_releases_safety_seat_restores_once_and_prevents_pair(self):
        safety.block_member(self.world, self.priya, "arjun")
        safety.block_member(self.world, self.priya, "arjun")
        self.book.refresh_from_db()
        self.priya.refresh_from_db()
        self.assertEqual((self.book.state, self.priya.free_credits), ("cancelled", 1))
        self.assertEqual(CreditLedger.objects.filter(booking=self.book, reason="restore").count(), 1)
        self.assertEqual(Block.objects.filter(sandbox=self.world, blocker=self.priya, blocked=self.arjun).count(), 1)
        self.assertFalse(Booking.objects.filter(sandbox=self.world, event=self.event, member=self.priya, state__in=Booking.ACTIVE).exists())

    def test_high_report_restricts_and_hides_line_immediately(self):
        for category in policy.HIGH_SEVERITY:
            with transaction_scope():
                report = safety.submit_report(self.world, self.priya, "arjun", category, "line", "Fictional concern.")
                self.arjun.refresh_from_db()
                self.assertEqual(report.severity, "high")
                self.assertTrue(self.arjun.restricted)
                self.assertTrue(self.arjun.line_hidden)
                self.assertEqual(picks.preview(self.arjun)["line"], "")
                self.assertTrue(Block.objects.filter(sandbox=self.world, blocker=self.priya, blocked=self.arjun).exists())

    def test_normal_report_count_never_restricts_and_limit_applies(self):
        with patch("core.ratelimit.time.time", return_value=time.time()):
            for _ in range(policy.RATE_LIMITS["reports_per_member_hour"]):
                safety.submit_report(self.world, self.priya, "arjun", "spam", "line")
            with self.assertRaisesMessage(ValueError, "Too many reports"):
                safety.submit_report(self.world, self.priya, "arjun", "spam", "line")
        self.arjun.refresh_from_db()
        self.assertFalse(self.arjun.restricted)
        self.assertFalse(self.arjun.line_hidden)
        self.assertEqual(Report.objects.filter(sandbox=self.world, subject=self.arjun).count(), 10)

    def test_normal_report_does_not_clear_an_existing_restriction(self):
        Member.objects.filter(pk=self.arjun.pk).update(restricted=True, line_hidden=True)
        safety.submit_report(self.world, self.priya, "arjun", "rude", "line")
        self.arjun.refresh_from_db()
        self.assertTrue(self.arjun.restricted)

    def test_restriction_blocks_requests_and_messages(self):
        match = self.match()
        safety.submit_report(self.world, self.priya, "arjun", "impersonation", "conduct")
        self.arjun.refresh_from_db()
        second = Event.objects.filter(sandbox=self.world).last()
        with self.assertRaises(ValueError):
            set_seat_request(self.world, self.arjun, second.pk, "request")
        with self.assertRaises(ValueError):
            messaging.send_message(self.world, self.arjun, match.pk, "Blocked reply.")
        response = self.browser(self.arjun).get("/app/")
        self.assertContains(response, "Your account is restricted while a person reviews a report.")

    def test_restricted_existing_request_is_excluded_from_seating(self):
        second = Event.objects.filter(sandbox=self.world).last()
        set_seat_request(self.world, self.arjun, second.pk, "request")
        safety.submit_report(self.world, self.priya, "arjun", "impersonation", "line")
        self.at(second.seating_at + timedelta(minutes=1))
        request = SeatRequest.objects.get(sandbox=self.world, event=second, member=self.arjun)
        self.assertEqual(request.reason_code, "RESTRICTED")
        self.assertFalse(Booking.objects.filter(sandbox=self.world, event=second, member=self.arjun).exists())

    def test_block_voids_choices_and_ends_messages_for_both(self):
        self.at(self.event.starts_at + timedelta(minutes=1))
        picks.check_in(self.world, self.priya, self.event.pk, policy.HOST_CODE_DEMO)
        self.at(self.event.ends_at + timedelta(minutes=1))
        picks.set_picks(self.world, self.priya, self.event.pk, [self.arjun.pk])
        safety.block_member(self.world, self.priya, "arjun")
        self.assertFalse(Pick.objects.filter(sandbox=self.world, picker=self.priya, picked=self.arjun).exists())
        self.assertFalse(Pick.objects.filter(sandbox=self.world, picker=self.arjun, picked=self.priya).exists())
        self.priya.refresh_from_db()
        self.assertEqual(self.priya.free_credits, 0)
        self.at(self.event.results_at + timedelta(minutes=1))
        self.assertFalse(Match.objects.filter(sandbox=self.world, member_a_id=min(self.priya.pk,self.arjun.pk), member_b_id=max(self.priya.pk,self.arjun.pk)).exists())

    def test_message_report_is_scoped_and_lift_does_not_restore_blocked_history(self):
        match = self.match()
        message = messaging.send_message(self.world, self.arjun, match.pk, "Fictional reported message.")
        report = safety.submit_report(self.world, self.priya, "arjun", "threat", "message", message_id=message.pk)
        message.refresh_from_db()
        match.refresh_from_db()
        self.assertTrue(message.hidden)
        self.assertEqual(match.ended_reason, "block")
        safety.decide(self.world, self.mod, report.pk, "lift")
        message.refresh_from_db()
        self.assertTrue(message.hidden)
        for member in (self.priya, self.arjun):
            response = self.browser(member).get(reverse("conversation", args=[match.pk]))
            self.assertContains(response, "This connection has ended.")
            self.assertNotContains(response, message.body)

    def test_appeal_lift_and_audit_work_through_routes(self):
        client = self.browser(self.priya)
        response = client.post("/app/report", {"subject":"arjun", "context":"line", "category":"impersonation", "note":"Fictional concern."})
        self.assertContains(response, "Your report was received.")
        report = Report.objects.get(sandbox=self.world, subject=self.arjun)
        client.post("/app/persona/arjun")
        response = client.post("/app/appeal", {"appeal":"Please review this fictional case."})
        self.assertContains(response, "Your appeal was saved")
        report.refresh_from_db()
        self.assertEqual(report.appeal_text, "Please review this fictional case.")
        self.assertIsNotNone(report.appealed_at)
        client.post("/app/persona/moderator")
        response = client.get("/app/moderation")
        self.assertContains(response, report.appeal_text)
        self.assertEqual(response.context["reports"][0].pk, report.pk)
        response = client.post(reverse("moderation-decision", args=[report.pk,"lift"]), follow=True)
        self.arjun.refresh_from_db()
        self.assertFalse(self.arjun.restricted)
        self.assertFalse(self.arjun.line_hidden)
        self.assertContains(response, "lift")
        self.assertTrue(AuditLog.objects.filter(sandbox=self.world, actor=self.mod, action="lift", target_id=report.pk).exists())

    def test_uphold_dismiss_and_other_active_cases(self):
        first = safety.submit_report(self.world, self.priya, "arjun", "spam", "line")
        safety.decide(self.world, self.mod, first.pk, "uphold")
        second = safety.submit_report(self.world, self.priya, "arjun", "impersonation", "line")
        safety.decide(self.world, self.mod, second.pk, "lift")
        self.arjun.refresh_from_db()
        self.assertTrue(self.arjun.restricted)
        safety.decide(self.world, self.mod, first.pk, "dismiss")
        self.arjun.refresh_from_db()
        self.assertFalse(self.arjun.restricted)
        self.assertEqual(AuditLog.objects.filter(sandbox=self.world).count(), 3)

    def test_ownership_role_and_context_boundaries(self):
        stranger = create_sandbox("moderator")
        other_mod = Member.objects.get(sandbox=stranger, kind="moderator")
        report = safety.submit_report(self.world, self.priya, "arjun", "spam", "line", "Only in the first sandbox.")
        for actor, world in ((self.priya,self.world),(other_mod,stranger)):
            with self.assertRaises(Http404):
                safety.decide(world, actor, report.pk, "uphold")
        self.assertEqual(self.browser(self.priya).get("/app/moderation").status_code, 404)
        response = self.browser(other_mod,stranger).get("/app/moderation")
        self.assertNotContains(response, report.note)
        self.assertNotIn(report.pk, [item.pk for item in response.context["reports"]])
        for key in ("priya", "neha", "joseph", "missing"):
            with self.assertRaises(Http404):
                safety.block_member(self.world, self.priya, key)
        with self.assertRaises(Http404):
            safety.appeal(self.world, self.priya, "Not my case")
        with self.assertRaises(ValueError):
            safety.submit_report(self.world, self.priya, "arjun", "invented", "line")
        with self.assertRaises(ValueError):
            safety.submit_report(self.world, self.priya, "arjun", "spam", "line", "x"*(policy.REPORT_NOTE_MAX_CHARS+1))

    def test_safety_posts_require_csrf(self):
        report = safety.submit_report(self.world, self.priya, "arjun", "impersonation", "line")
        client = self.browser(self.mod, csrf=True)
        for route in (reverse("block",args=["arjun"]), "/app/report", "/app/appeal", reverse("moderation-decision",args=[report.pk,"lift"])):
            self.assertEqual(client.post(route).status_code, 403)
        self.assertEqual(client.get(reverse("moderation-decision",args=[report.pk,"lift"])).status_code, 405)


@contextmanager
def transaction_scope():
    with transaction.atomic():
        yield
        transaction.set_rollback(True)
