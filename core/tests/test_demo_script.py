import time
from unittest.mock import patch

from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse

from core import policy
from core.models import Booking, CreditLedger, Event, Match, Member, Message, Payment, Pick, PriorPair, Refund, Sandbox, SeatRequest
from core.services import messaging, picks


@override_settings(SECURE_SSL_REDIRECT=False, DEBUG=False, ALLOWED_HOSTS=["testserver"])
class DemoScriptTests(TestCase):
    def setUp(self):
        cache.clear()
        response = self.client.post("/demo/start/priya", follow=True)
        self.assertContains(response, "Synthetic demo: everyone here is fictional")
        self.world = Sandbox.objects.get(pk=self.client.session["sandbox_id"])
        self.priya = Member.objects.get(sandbox=self.world, key="priya")
        self.first, self.second = Event.objects.filter(sandbox=self.world)

    def skip(self):
        return self.client.post("/app/demo/skip", follow=True)

    def attend_first(self):
        self.assertFalse(SeatRequest.objects.filter(sandbox=self.world, event=self.first, member=self.priya).exists())
        response = self.client.post(reverse("request-seat", args=[self.first.pk]), follow=True)
        self.assertContains(response, "Request recorded.")
        self.assertTrue(SeatRequest.objects.filter(sandbox=self.world, event=self.first, member=self.priya, status="requested").exists())
        response = self.skip()
        self.assertContains(response, "Your seat is on hold.")
        held = Booking.objects.get(sandbox=self.world, event=self.first, member=self.priya)
        self.assertEqual(held.state, "held")
        self.assertEqual(held.hold_expires_at, self.first.seating_at + policy.HOLD_FOR)
        response = self.client.post(reverse("confirm-credit", args=[held.pk]), follow=True)
        self.assertContains(response, "Seat confirmed.")
        self.priya.refresh_from_db()
        self.assertEqual(self.priya.free_credits, 0)
        self.assertEqual(CreditLedger.objects.filter(sandbox=self.world, member=self.priya, reason="consume").count(), 1)
        self.skip()
        response = self.client.get(reverse("table", args=[self.first.pk]))
        self.assertContains(response, "5 tablemates")
        self.assertContains(response, self.first.venue_name)
        self.assertContains(response, self.first.venue_address)
        self.assertEqual(len(response.context["profiles"]), 5)
        response = self.skip()
        self.assertContains(response, "Check in")
        self.assertContains(response, policy.HOST_CODE_DEMO)
        response = self.client.get(reverse("table", args=[self.first.pk]))
        self.assertContains(response, policy.HOST_CODE_DEMO)
        response = self.client.post(reverse("checkin", args=[self.first.pk]), {"host_code": policy.HOST_CODE_DEMO}, follow=True)
        self.assertContains(response, "You're checked in.")
        held.refresh_from_db()
        self.assertTrue(held.checked_in)
        self.assertFalse(Booking.objects.get(sandbox=self.world, event=self.first, member__key="rahul").checked_in)
        response = self.skip()
        self.assertContains(response, "Make private picks")
        response = self.client.get(reverse("picks", args=[self.first.pk]))
        self.assertEqual(len(response.context["candidates"]), 4)
        self.assertNotContains(response, "See again: Rahul")
        self.assertFalse(any(item["selected"] for item in response.context["candidates"]))
        return held

    def test_full_priya_vikram_paid_second_table_and_cancellation(self):
        first_booking = self.attend_first()
        arjun = Member.objects.get(sandbox=self.world, key="arjun")
        response = self.client.post(reverse("picks", args=[self.first.pk]), {"picks": [arjun.pk]})
        self.assertContains(response, "Your private choices are saved.")
        self.assertTrue(Pick.objects.filter(sandbox=self.world, event=self.first, picker=self.priya, picked=arjun).exists())
        self.assertFalse(Match.objects.filter(sandbox=self.world).exists())
        response = self.skip()
        self.assertContains(response, "It's mutual with Arjun")
        match = Match.objects.filter(sandbox=self.world, event=self.first).filter(member_a=self.priya).first() or Match.objects.get(sandbox=self.world, event=self.first, member_b=self.priya)
        self.assertSetEqual({match.member_a_id, match.member_b_id}, {self.priya.pk, arjun.pk})
        self.assertFalse(Pick.objects.filter(sandbox=self.world, event=self.first).exists())
        self.assertEqual(PriorPair.objects.filter(sandbox=self.world, event=self.first).count(), 10)
        response = self.client.post(reverse("conversation", args=[match.pk]), {"body": "Lovely meeting you at the fictional table!"}, follow=True)
        self.assertContains(response, "Lovely meeting you at the fictional table!")
        self.assertTrue(Message.objects.filter(sandbox=self.world, match=match, sender=self.priya, body="Lovely meeting you at the fictional table!").exists())
        self.assertEqual(Message.objects.filter(sandbox=self.world, match=match, sender=arjun).count(), 1)
        response = self.client.post("/app/persona/vikram", follow=True)
        self.assertContains(response, "#2")
        self.assertContains(response, "Paying can&#x27;t move anyone up.")
        self.assertEqual(SeatRequest.objects.get(sandbox=self.world, event=self.first, member__key="vikram").queue_position, 2)
        self.client.post("/app/persona/priya")
        self.client.post(reverse("request-seat", args=[self.second.pk]))
        response = self.skip()
        self.assertContains(response, "Your seat is on hold.")
        second_booking = Booking.objects.get(sandbox=self.world, event=self.second, member=self.priya)
        self.assertEqual(second_booking.state, "held")
        self.assertSetEqual(set(Booking.objects.filter(sandbox=self.world, event=self.second).values_list("member__key", flat=True)),
                            {"priya", "divya", "tanvi", "dev", "vikram", "sameer"})
        route = reverse("checkout", args=[second_booking.pk])
        response = self.client.get(route)
        self.assertContains(response, "SIMULATED PAYMENT")
        self.assertContains(response, "₹299.00")
        payment = Payment.objects.get(sandbox=self.world, booking=second_booking, status="pending")
        response = self.client.post(route, {"payment_id": payment.pk, "outcome": "success"})
        self.assertContains(response, "Your seat is confirmed.")
        second_booking.refresh_from_db()
        payment.refresh_from_db()
        self.assertEqual((second_booking.state, second_booking.pay_mode, second_booking.payment_id), ("confirmed", "paid", payment.pk))
        self.assertEqual(payment.status, "succeeded")
        response = self.client.post(route, {"payment_id": payment.pk, "outcome": "success"})
        self.assertContains(response, "already processed")
        self.assertFalse(Refund.objects.filter(payment=payment).exists())
        response = self.client.post("/app/demo/venue-cancel", follow=True)
        self.assertContains(response, "cancelled by the platform")
        self.assertContains(response, "refunded")
        payment.refresh_from_db()
        self.assertEqual(payment.status, "refunded")
        self.assertEqual(Refund.objects.filter(payment=payment).count(), 1)
        first_booking.refresh_from_db()
        self.assertEqual(first_booking.state, "confirmed")

    def test_pick_not_returned_shows_no_rejection_signal(self):
        self.attend_first()
        meera = Member.objects.get(sandbox=self.world, key="meera")
        self.client.post(reverse("picks", args=[self.first.pk]), {"picks": [meera.pk]})
        response = self.skip()
        self.assertContains(response, "No mutual picks this time. Nobody will ever see who picked whom.")
        self.assertFalse(Match.objects.filter(sandbox=self.world, member_a=self.priya).exists())
        self.assertFalse(Match.objects.filter(sandbox=self.world, member_b=self.priya).exists())
        self.assertFalse(Pick.objects.filter(sandbox=self.world, event=self.first).exists())
        self.assertNotContains(response, meera.line)
        self.assertEqual(self.client.get(reverse("table", args=[self.first.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("picks", args=[self.first.pk])).status_code, 404)

    def test_kabir_is_mutual_according_to_the_explicit_seed_script(self):
        self.attend_first()
        kabir = Member.objects.get(sandbox=self.world, key="kabir")
        self.client.post(reverse("picks", args=[self.first.pk]), {"picks": [kabir.pk]})
        response = self.skip()
        self.assertContains(response, "It's mutual with Kabir")

    def test_pending_hold_skip_requires_confirmation_and_stale_confirmation_does_not_skip(self):
        self.client.post(reverse("request-seat", args=[self.first.pk]))
        self.skip()
        self.world.refresh_from_db()
        before = self.world.clock_offset_seconds
        response = self.skip()
        self.assertContains(response, "Your seat offer expires at")
        self.assertContains(response, "Skipping will release it.")
        self.world.refresh_from_db()
        self.assertEqual(self.world.clock_offset_seconds, before)
        self.client.post("/app/demo/skip", {"confirm": "yes", "target": "stale"})
        self.world.refresh_from_db()
        self.assertEqual(self.world.clock_offset_seconds, before)
        self.client.post("/app/demo/skip", {"confirm": "yes", "target": response.context["skip_target"]})
        self.assertEqual(Booking.objects.get(sandbox=self.world, event=self.first, member=self.priya).state, "expired")

    def test_missing_checkin_skip_warns_and_no_show_cannot_pick(self):
        self.client.post(reverse("request-seat", args=[self.first.pk]))
        self.skip()
        held = Booking.objects.get(sandbox=self.world, event=self.first, member=self.priya)
        self.client.post(reverse("confirm-credit", args=[held.pk]))
        self.skip()  # Reveal.
        self.skip()  # Start.
        response = self.skip()
        self.assertContains(response, "You haven't checked in.")
        self.client.post("/app/demo/skip", {"confirm": "yes", "target": response.context["skip_target"]})
        self.assertEqual(self.client.get(reverse("picks", args=[self.first.pk])).status_code, 404)
        self.skip()
        self.assertFalse(Match.objects.filter(sandbox=self.world, member_a=self.priya).exists())
        self.assertFalse(Match.objects.filter(sandbox=self.world, member_b=self.priya).exists())

    def test_script_does_not_overwrite_a_driven_personas_choice(self):
        self.attend_first()
        arjun = Member.objects.get(sandbox=self.world, key="arjun")
        meera = Member.objects.get(sandbox=self.world, key="meera")
        self.client.post("/app/persona/arjun")
        self.client.post(reverse("picks", args=[self.first.pk]), {"picks": [meera.pk]})
        picks.scripted_picks(self.world, self.first)
        self.assertEqual(list(Pick.objects.filter(sandbox=self.world, event=self.first, picker=arjun).values_list("picked_id", flat=True)), [meera.pk])

    def test_scripted_opener_counts_toward_the_same_message_budget(self):
        fixed_time = time.time()
        with patch("core.ratelimit.time.time", return_value=fixed_time):
            self.attend_first()
            arjun = Member.objects.get(sandbox=self.world, key="arjun")
            self.client.post(reverse("picks", args=[self.first.pk]), {"picks": [arjun.pk]})
            self.skip()
            match = Match.objects.filter(sandbox=self.world, member_a=self.priya).first() or Match.objects.get(sandbox=self.world, member_b=self.priya)
            self.assertEqual(Message.objects.filter(sandbox=self.world, match=match, sender=arjun).count(), 1)
            self.client.post("/app/persona/arjun")
            self.world.refresh_from_db()
            for _ in range(policy.RATE_LIMITS["messages_per_member_minute"] - 1):
                messaging.send_message(self.world, arjun, match.pk, "A fictional reply.")
            with self.assertRaisesMessage(ValueError, "Too many messages"):
                messaging.send_message(self.world, arjun, match.pk, "Over budget.")

    def test_late_clock_advance_runs_script_before_results_and_deletes_all_picks(self):
        self.client.post(reverse("request-seat", args=[self.first.pk]))
        self.skip()
        held = Booking.objects.get(sandbox=self.world, event=self.first, member=self.priya)
        self.client.post(reverse("confirm-credit", args=[held.pk]))
        self.world.refresh_from_db()
        self.world.clock_offset_seconds += int((self.first.results_at - self.world.now()).total_seconds()) + 60
        self.world.save(update_fields=["clock_offset_seconds"])
        self.client.get("/app/")
        ananya = Member.objects.get(sandbox=self.world, key="ananya")
        kabir = Member.objects.get(sandbox=self.world, key="kabir")
        self.assertTrue(Match.objects.filter(sandbox=self.world, member_a_id=min(ananya.pk, kabir.pk), member_b_id=max(ananya.pk, kabir.pk)).exists())
        self.assertFalse(Pick.objects.filter(sandbox=self.world, event=self.first).exists())
        self.priya.refresh_from_db()
        self.assertIsNone(self.priya.last_seated_at)
