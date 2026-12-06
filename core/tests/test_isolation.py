import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from io import StringIO
from unittest.mock import patch

from django.core.cache import cache
from django.core.management import call_command
from django.db import connection, connections
from django.test import Client, TestCase, TransactionTestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from core import policy
from core.models import Event, Member, Sandbox, SeatRequest
from core.ratelimit import allow_action, client_ip
from core.services.sandbox import create_sandbox, purge_idle


@override_settings(SECURE_SSL_REDIRECT=False, ALLOWED_HOSTS=["testserver"])
class IsolationTests(TestCase):
    def setUp(self):
        cache.clear()

    def login(self, client=None, persona="priya"):
        client = client or self.client
        response = client.post("/login", {"username": f"{persona}.demo", "password": f"tablemates-{persona}"})
        self.assertRedirects(response, "/app/", fetch_redirect_response=False)
        return Sandbox.objects.get(pk=client.session["sandbox_id"])

    def test_same_login_creates_independent_worlds_and_twenty_distinct_sandboxes(self):
        worlds = [self.login(Client()) for _ in range(20)]
        self.assertEqual(len({world.pk for world in worlds}), 20)
        self.assertEqual(Sandbox.objects.count(), 20)
        self.assertEqual(Member.objects.count(), 20 * 16)

    def test_login_rotates_session_and_csrf_token(self):
        self.client.get("/login")
        csrf_before = self.client.cookies["csrftoken"].value
        first = self.login()
        session_before = self.client.session.session_key
        second = self.login()
        self.assertNotEqual(first.pk, second.pk)
        self.assertNotEqual(session_before, self.client.session.session_key)
        self.assertNotEqual(csrf_before, self.client.cookies["csrftoken"].value)
        self.assertTrue(Sandbox.objects.filter(pk=first.pk).exists())

    def test_invalid_unicode_credentials_and_unknown_persona_create_nothing(self):
        for username, password in (("priya.demo", "wrong"), ("unknown", "tablemates-priya"), ("☕", "💬")):
            self.assertEqual(self.client.post("/login", {"username": username, "password": password}).status_code, 400)
        self.assertEqual(self.client.post("/demo/start/unknown").status_code, 404)
        self.assertEqual(Sandbox.objects.count(), 0)

    def test_one_click_entry_and_post_only_controls(self):
        self.assertRedirects(self.client.post("/demo/start/vikram"), "/app/", fetch_redirect_response=False)
        world = Sandbox.objects.get(pk=self.client.session["sandbox_id"])
        self.assertEqual(world.lead_persona, "vikram")
        for route in ("/demo/start/priya", "/app/persona/arjun", "/app/demo/skip", "/app/demo/reset", "/app/demo/delete", "/logout"):
            self.assertEqual(self.client.get(route).status_code, 405)

    def test_clock_skip_does_not_change_other_world(self):
        first = self.login()
        other = self.login(Client())
        self.client.post("/app/demo/skip", {"sandbox_id": str(other.pk), "offset": 99999999})
        first.refresh_from_db()
        other.refresh_from_db()
        self.assertGreater(first.clock_offset_seconds, 0)
        self.assertEqual(other.clock_offset_seconds, 0)
        self.assertTrue(Event.objects.filter(sandbox=first, seating_done=True).exists())
        self.assertFalse(Event.objects.filter(sandbox=other, seating_done=True).exists())

    def test_event_ids_are_scoped_and_requests_cannot_be_made_for_other_members(self):
        own = self.login()
        foreign = self.login(Client())
        foreign_event = Event.objects.filter(sandbox=foreign).first()
        self.assertEqual(self.client.post(reverse("request-seat", args=[foreign_event.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse("request-seat", args=[uuid.uuid4()])).status_code, 404)
        event = Event.objects.filter(sandbox=own).first()
        arjun = Member.objects.get(sandbox=own, key="arjun")
        response = self.client.post(reverse("request-seat", args=[event.pk]), {"member_id": str(arjun.pk)})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(SeatRequest.objects.filter(sandbox=own, event=event, member__key="priya").exists())
        self.assertEqual(SeatRequest.objects.filter(sandbox=own, event=event, member=arjun).count(), 1)

    def test_missing_malformed_expired_and_cross_world_sessions_redirect(self):
        for value in (None, "invalid", str(uuid.uuid4())):
            session = self.client.session
            session["sandbox_id"], session["member_id"] = value, "bad"
            session.save()
            self.assertRedirects(self.client.get("/app/"), "/login", fetch_redirect_response=False)
        own = self.login()
        other = create_sandbox("priya")
        session = self.client.session
        session["member_id"] = str(Member.objects.get(sandbox=other, key="priya").pk)
        session.save()
        self.assertRedirects(self.client.get("/app/"), "/login", fetch_redirect_response=False)
        self.assertTrue(Sandbox.objects.filter(pk=own.pk).exists())
        expired = self.login()
        Sandbox.objects.filter(pk=expired.pk).update(last_seen_at=timezone.now() - policy.SANDBOX_IDLE_EXPIRY - timedelta(seconds=1))
        self.assertRedirects(self.client.get("/app/"), "/login", fetch_redirect_response=False)
        self.assertFalse(Sandbox.objects.filter(pk=expired.pk).exists())

    def test_switching_is_local_and_driven_flags_stay_set(self):
        own = self.login()
        other = self.login(Client())
        for key in ("arjun", "moderator", "priya"):
            self.assertEqual(self.client.post(f"/app/persona/{key}").status_code, 302)
        self.assertTrue(Member.objects.get(sandbox=own, key="arjun").driven)
        self.assertTrue(Member.objects.get(sandbox=own, key="neha").driven)
        self.assertFalse(Member.objects.get(sandbox=other, key="arjun").driven)
        for key in ("kabir", "unknown"):
            self.assertEqual(self.client.post(f"/app/persona/{key}").status_code, 404)

    def test_reset_preserves_lead_and_replaces_only_the_callers_world(self):
        own = self.login()
        other = self.login(Client())
        old_members = list(Member.objects.filter(sandbox=own).values_list("pk", flat=True))
        self.client.post("/app/persona/arjun")
        self.client.post("/app/demo/skip")
        old_session = self.client.session.session_key
        self.assertEqual(self.client.post("/app/demo/reset", {"sandbox_id": str(other.pk)}).status_code, 302)
        replacement = Sandbox.objects.get(pk=self.client.session["sandbox_id"])
        self.assertNotEqual(replacement.pk, own.pk)
        self.assertEqual(replacement.lead_persona, "priya")
        self.assertEqual(replacement.clock_offset_seconds, 0)
        self.assertFalse(Member.objects.filter(pk__in=old_members).exists())
        self.assertFalse(Event.objects.filter(sandbox_id=own.pk).exists())
        self.assertFalse(SeatRequest.objects.filter(sandbox_id=own.pk).exists())
        self.assertTrue(Sandbox.objects.filter(pk=other.pk).exists())
        self.assertNotEqual(old_session, self.client.session.session_key)

    def test_delete_removes_all_own_data_and_invalidates_old_session(self):
        own = self.login()
        other = self.login(Client())
        old_cookie = self.client.cookies["sessionid"].value
        self.assertRedirects(self.client.post("/app/demo/delete", {"sandbox_id": str(other.pk)}), "/", fetch_redirect_response=False)
        self.assertFalse(Sandbox.objects.filter(pk=own.pk).exists())
        for model in (Member, Event, SeatRequest):
            self.assertFalse(model.objects.filter(sandbox_id=own.pk).exists())
        self.assertTrue(Sandbox.objects.filter(pk=other.pk).exists())
        self.client.cookies["sessionid"] = old_cookie
        self.assertRedirects(self.client.get("/app/"), "/login", fetch_redirect_response=False)

    def test_logout_keeps_sandbox_but_clears_access(self):
        own = self.login()
        self.client.post("/logout")
        self.assertTrue(Sandbox.objects.filter(pk=own.pk).exists())
        self.assertRedirects(self.client.get("/app/"), "/login", fetch_redirect_response=False)

    def test_venue_and_other_members_profiles_are_not_exposed(self):
        own = self.login()
        response = self.client.get("/app/")
        self.assertEqual(response["Cache-Control"], "no-store")
        self.assertContains(response, own.label)
        self.assertContains(response, "Synthetic demo: everyone here is fictional")
        self.assertContains(response, "Verified cohort member (simulated)")
        for event in Event.objects.filter(sandbox=own):
            self.assertNotContains(response, event.venue_name)
            self.assertNotContains(response, event.venue_address)
        for member in Member.objects.filter(sandbox=own).exclude(key="priya"):
            if member.line:
                self.assertNotContains(response, member.line)
        for route in ("/admin/", "/app/moderation"):
            self.assertEqual(self.client.get(route).status_code, 404)

    def test_request_withdraw_replay_cutoff_restriction_and_moderator(self):
        own = self.login()
        event = Event.objects.filter(sandbox=own).first()
        route = reverse("request-seat", args=[event.pk])
        self.client.post(route)
        self.client.post(route)
        self.assertEqual(SeatRequest.objects.filter(sandbox=own, event=event, member__key="priya").count(), 1)
        self.client.post(route, {"action": "withdraw"})
        self.assertEqual(SeatRequest.objects.get(sandbox=own, event=event, member__key="priya").status, "withdrawn")
        self.assertEqual(self.client.post(route, {"action": "invalid"}).status_code, 400)
        Member.objects.filter(sandbox=own, key="priya").update(restricted=True)
        self.assertEqual(self.client.post(route).status_code, 400)
        Member.objects.filter(sandbox=own, key="priya").update(restricted=False)
        self.client.post("/app/demo/skip")
        self.assertEqual(self.client.post(route).status_code, 400)
        self.client.post("/app/persona/moderator")
        second = Event.objects.filter(sandbox=own).last()
        self.assertEqual(self.client.post(reverse("request-seat", args=[second.pk])).status_code, 404)

    def test_csrf_is_required_on_login_entry_and_every_control(self):
        browser = Client(enforce_csrf_checks=True)
        for route in ("/login", "/demo/start/priya"):
            self.assertEqual(browser.post(route).status_code, 403)
        browser.get("/login")
        token = browser.cookies["csrftoken"].value
        response = browser.post("/demo/start/priya", {"csrfmiddlewaretoken": token})
        self.assertEqual(response.status_code, 302)
        world = Sandbox.objects.get(pk=browser.session["sandbox_id"])
        event = Event.objects.filter(sandbox=world).first()
        for route in ("/app/demo/skip", "/app/demo/reset", "/app/demo/delete", "/app/persona/arjun", "/logout", reverse("request-seat", args=[event.pk])):
            self.assertEqual(browser.post(route).status_code, 403)
        self.assertTrue(Sandbox.objects.filter(pk=world.pk).exists())

    def test_rate_limit_covers_all_creation_routes_and_does_not_delete_on_denial(self):
        with patch.dict(policy.RATE_LIMITS, {"sandbox_create_per_ip_hour": 2}):
            own = self.login()
            self.assertEqual(self.client.post("/demo/start/priya").status_code, 302)
            current = self.client.session["sandbox_id"]
            self.assertEqual(self.client.post("/app/demo/reset").status_code, 429)
            self.assertTrue(Sandbox.objects.filter(pk=current).exists())
            self.assertEqual(self.client.post("/demo/start/vikram").status_code, 429)
            self.assertEqual(self.client.session["sandbox_id"], current)
            self.assertTrue(Sandbox.objects.filter(pk=own.pk).exists())

    def test_proxy_ip_priority_and_separate_ip_budgets(self):
        with patch.dict(policy.RATE_LIMITS, {"sandbox_create_per_ip_hour": 1}):
            self.assertEqual(self.client.post("/demo/start/priya", HTTP_X_REAL_IP="203.0.113.1", HTTP_X_FORWARDED_FOR="203.0.113.2").status_code, 302)
            self.assertEqual(self.client.post("/demo/start/priya", HTTP_X_REAL_IP="203.0.113.1", HTTP_X_FORWARDED_FOR="203.0.113.3").status_code, 429)
            self.assertEqual(self.client.post("/demo/start/priya", HTTP_X_REAL_IP="203.0.113.2").status_code, 302)

    def test_expiry_is_real_idle_time_and_purge_is_bounded(self):
        own = self.login()
        Sandbox.objects.filter(pk=own.pk).update(clock_offset_seconds=9999999)
        cutoff = timezone.now() - policy.SANDBOX_IDLE_EXPIRY - timedelta(seconds=1)
        Sandbox.objects.bulk_create([Sandbox(lead_persona="priya", last_seen_at=cutoff) for _ in range(policy.SANDBOX_PURGE_BATCH + 1)])
        self.assertEqual(purge_idle(), policy.SANDBOX_PURGE_BATCH)
        self.assertTrue(Sandbox.objects.filter(pk=own.pk).exists())
        out = StringIO()
        call_command("purge_sandboxes", stdout=out)
        self.assertIn("Deleted 1 expired sandboxes.", out.getvalue())
        self.assertEqual(Sandbox.objects.count(), 1)

    def test_login_automatically_purges_idle_worlds(self):
        stale = create_sandbox("priya")
        Sandbox.objects.filter(pk=stale.pk).update(last_seen_at=timezone.now() - policy.SANDBOX_IDLE_EXPIRY - timedelta(seconds=1))
        self.login()
        self.assertFalse(Sandbox.objects.filter(pk=stale.pk).exists())


class RateLimitConcurrencyTests(TransactionTestCase):
    def setUp(self):
        cache.clear()

    def test_shared_database_counter_cannot_lose_concurrent_increments(self):
        def attempt(_):
            connections.close_all()
            try:
                return allow_action("sandbox_create_per_ip_hour", "shared-test-ip")
            finally:
                connections.close_all()

        with patch.dict(policy.RATE_LIMITS, {"sandbox_create_per_ip_hour": 3}), patch("core.ratelimit.time.time", return_value=1800000000):
            with ThreadPoolExecutor(max_workers=8) as pool:
                results = list(pool.map(attempt, range(12)))
        self.assertEqual(sum(results), 3)


@override_settings(CACHES={"default": {
    "BACKEND": "core.cache.ExpiringDatabaseCache", "LOCATION": "tablemates_cache",
    "OPTIONS": {"MAX_ENTRIES": 1, "CULL_FREQUENCY": 1},
}})
class RateLimitRetentionTests(TestCase):
    def setUp(self):
        cache.clear()

    def test_cache_pressure_does_not_reset_a_live_budget(self):
        with patch.dict(policy.RATE_LIMITS, {"sandbox_create_per_ip_hour": 1}):
            self.assertTrue(allow_action("sandbox_create_per_ip_hour", "original"))
            for index in range(5):
                self.assertTrue(allow_action("sandbox_create_per_ip_hour", f"other-{index}"))
            self.assertFalse(allow_action("sandbox_create_per_ip_hour", "original"))

    def test_pressure_still_removes_expired_entries(self):
        cache.set("expired", "stale")
        with connection.cursor() as cursor:
            cursor.execute("UPDATE tablemates_cache SET expires = %s WHERE cache_key = %s",
                           [connection.ops.adapt_datetimefield_value(timezone.now() - timedelta(days=1)), cache.make_key("expired")])
        cache.set("live-one", 1)
        cache.set("live-two", 2)
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM tablemates_cache WHERE cache_key = %s", [cache.make_key("expired")])
            self.assertEqual(cursor.fetchone()[0], 0)
        self.assertEqual(cache.get("live-one"), 1)
        self.assertEqual(cache.get("live-two"), 2)
