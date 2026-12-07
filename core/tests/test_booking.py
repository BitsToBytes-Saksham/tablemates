import random
import threading
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone as dt_timezone
from unittest.mock import patch

from django.core.cache import cache
from django.db import IntegrityError, connections, transaction
from django.test import Client, TestCase, TransactionTestCase, override_settings
from django.urls import reverse

from core import clock, policy
from core.models import Booking, CreditLedger, Event, Member, Payment, Refund, Sandbox, SeatRequest
from core.services import booking as service
from core.services.sandbox import create_sandbox, set_seat_request

BASE_TIME = datetime(2026, 12, 6, 6, tzinfo=dt_timezone.utc)


def booking_world(size=8):
    world = Sandbox.objects.create(lead_persona="priya")
    members = [Member(sandbox=world, key=f"p{i}", first_name=f"Fictional {i}", kind="persona", driven=True,
                      gender="W" if i % 2 else "M", seeks="M" if i % 2 else "W", age=27, age_min=22, age_max=33,
                      joined_at=BASE_TIME-timedelta(weeks=4), free_credits=policy.FREE_FIRST_TABLE_CREDITS) for i in range(size)]
    Member.objects.bulk_create(members)
    events = []
    for i in range(2):
        starts = BASE_TIME + policy.SEATING_BEFORE + timedelta(days=i)
        events.append(Event.objects.create(sandbox=world, title=f"Fictional test table {i}", venue_name="Test café (fictional)",
                      venue_address="Example street (fictional)", area="Bengaluru", starts_at=starts,
                      ends_at=starts+policy.TABLE_LENGTH, seating_done=True))
    SeatRequest.objects.bulk_create([SeatRequest(sandbox=world, member=m, event=e, created_at=BASE_TIME-timedelta(hours=1)) for e in events for m in members])
    return world, members, events


class BookingTests(TestCase):
    def setUp(self):
        self.wall = patch("django.utils.timezone.now", return_value=BASE_TIME)
        self.wall.start()
        self.addCleanup(self.wall.stop)
        self.world, self.members, self.events = booking_world()
        self.member, self.event = self.members[0], self.events[0]
        self.hold = service.offer_seat(self.world, self.member, self.event.pk)

    def at(self, instant):
        self.world.clock_offset_seconds = int((instant-BASE_TIME).total_seconds())
        self.world.save(update_fields=["clock_offset_seconds"])

    def paid(self):
        payment = service.start_checkout(self.world, self.member, self.hold.pk)
        return service.settle_checkout(self.world, self.member, self.hold.pk, payment.pk, "success")[0]

    def test_capacity_idempotent_holds_and_database_active_constraint(self):
        self.assertEqual(service.offer_seat(self.world, self.member, self.event.pk).pk, self.hold.pk)
        results = [service.offer_seat(self.world, member, self.event.pk) for member in self.members[1:]]
        self.assertEqual(sum(result is not None for result in results), policy.SEATS_MAX-1)
        self.assertEqual(Booking.objects.filter(sandbox=self.world, state__in=Booking.ACTIVE).count(), policy.SEATS_MAX)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Booking.objects.create(sandbox=self.world, event=self.event, member=self.member, created_at=self.world.now(), hold_expires_at=self.hold.hold_expires_at)

    def test_credit_confirmation_replay_and_no_credit(self):
        service.confirm_credit(self.world, self.member, self.hold.pk)
        service.confirm_credit(self.world, self.member, self.hold.pk)
        self.member.refresh_from_db()
        self.hold.refresh_from_db()
        self.assertEqual(self.member.free_credits, 0)
        self.assertEqual((self.hold.state, self.hold.pay_mode), ("confirmed", "free_credit"))
        self.assertEqual(CreditLedger.objects.filter(sandbox=self.world, booking=self.hold, reason="consume").count(), 1)
        other = self.members[1]
        Member.objects.filter(pk=other.pk).update(free_credits=0)
        held = service.offer_seat(self.world, other, self.event.pk)
        with self.assertRaises(ValueError):
            service.confirm_credit(self.world, other, held.pk)
        held.refresh_from_db()
        self.assertEqual(held.state, "held")

    def test_expiry_boundary_refuses_credit_and_refunds_late_success_once(self):
        payment = service.start_checkout(self.world, self.member, self.hold.pk)
        self.at(self.hold.hold_expires_at)
        with self.assertRaises(ValueError):
            service.confirm_credit(self.world, self.member, self.hold.pk)
        service.expire_holds(self.world, self.world.now())
        payment, _ = service.settle_checkout(self.world, self.member, self.hold.pk, payment.pk, "success")
        service.settle_checkout(self.world, self.member, self.hold.pk, payment.pk, "success")
        self.hold.refresh_from_db()
        self.assertEqual(self.hold.state, "expired")
        self.assertEqual(payment.status, "refunded")
        self.assertEqual(Refund.objects.filter(sandbox=self.world, payment=payment).count(), 1)

    def test_pending_checkout_reuse_failure_retry_and_processed_replay(self):
        first = service.start_checkout(self.world, self.member, self.hold.pk)
        self.assertEqual(service.start_checkout(self.world, self.member, self.hold.pk).pk, first.pk)
        failed, _ = service.settle_checkout(self.world, self.member, self.hold.pk, first.pk, "failure")
        replay, message = service.settle_checkout(self.world, self.member, self.hold.pk, first.pk, "success")
        self.assertEqual((failed.status, replay.status), ("failed", "failed"))
        self.assertIn("already processed", message)
        self.hold.refresh_from_db()
        self.assertEqual(self.hold.state, "held")
        second = service.start_checkout(self.world, self.member, self.hold.pk)
        self.assertNotEqual(first.pk, second.pk)
        success, _ = service.settle_checkout(self.world, self.member, self.hold.pk, second.pk, "success")
        for outcome in ("success", "failure"):
            result, _ = service.settle_checkout(self.world, self.member, self.hold.pk, second.pk, outcome)
            self.assertEqual(result.status, "succeeded")
        self.assertTrue(success.ever_succeeded)
        self.assertFalse(Refund.objects.filter(sandbox=self.world).exists())

    def test_pending_success_after_credit_confirmation_is_refunded(self):
        pending = service.start_checkout(self.world, self.member, self.hold.pk)
        service.confirm_credit(self.world, self.member, self.hold.pk)
        refunded, _ = service.settle_checkout(self.world, self.member, self.hold.pk, pending.pk, "success")
        self.assertEqual(refunded.status, "refunded")
        self.hold.refresh_from_db()
        self.assertEqual(self.hold.pay_mode, "free_credit")
        self.assertIsNone(self.hold.payment_id)
        self.assertEqual(Refund.objects.filter(payment=pending).count(), 1)

    def test_cancelled_hold_stays_closed_after_pending_success(self):
        pending = service.start_checkout(self.world, self.member, self.hold.pk)
        service.cancel(self.world, self.member, self.hold.pk)
        self.hold.refresh_from_db()
        self.assertEqual(self.hold.state, "released")
        result, _ = service.settle_checkout(self.world, self.member, self.hold.pk, pending.pk, "success")
        self.assertEqual(result.status, "refunded")
        self.assertFalse(Booking.objects.filter(sandbox=self.world, state__in=Booking.ACTIVE).exists())

    def test_credit_cancellation_at_cutoff_restores_exactly_once(self):
        service.confirm_credit(self.world, self.member, self.hold.pk)
        self.at(self.event.reveal_at)
        service.cancel(self.world, self.member, self.hold.pk)
        service.cancel(self.world, self.member, self.hold.pk)
        self.member.refresh_from_db()
        self.hold.refresh_from_db()
        self.assertEqual((self.hold.state, self.member.free_credits), ("cancelled", 1))
        self.assertEqual(CreditLedger.objects.filter(booking=self.hold, reason="restore").count(), 1)

    def test_paid_cancellation_in_time_refunds_once(self):
        payment = self.paid()
        service.cancel(self.world, self.member, self.hold.pk)
        service.cancel(self.world, self.member, self.hold.pk)
        payment.refresh_from_db()
        self.assertEqual(payment.status, "refunded")
        self.assertEqual(Refund.objects.filter(payment=payment).count(), 1)

    def test_late_cancellations_keep_credit_or_payment(self):
        for paid in (False, True):
            world, members, events = booking_world()
            member, event = members[0], events[0]
            hold = service.offer_seat(world, member, event.pk)
            if paid:
                payment = service.start_checkout(world, member, hold.pk)
                service.settle_checkout(world, member, hold.pk, payment.pk, "success")
            else:
                service.confirm_credit(world, member, hold.pk)
            world.clock_offset_seconds = int((event.reveal_at-BASE_TIME).total_seconds()) + 1
            world.save(update_fields=["clock_offset_seconds"])
            service.cancel(world, member, hold.pk)
            hold.refresh_from_db()
            member.refresh_from_db()
            self.assertEqual(hold.state, "cancelled_late")
            self.assertFalse(CreditLedger.objects.filter(sandbox=world, reason="restore").exists())
            self.assertFalse(Refund.objects.filter(sandbox=world).exists())
            if paid:
                payment.refresh_from_db()
                self.assertEqual(payment.status, "succeeded")
            else:
                self.assertEqual(member.free_credits, 0)

    def test_platform_cancellation_restores_all_modes_and_releases_holds(self):
        service.confirm_credit(self.world, self.member, self.hold.pk)
        paid_member, held_member, auto_member = self.members[1:4]
        paid_hold = service.offer_seat(self.world, paid_member, self.event.pk)
        payment = service.start_checkout(self.world, paid_member, paid_hold.pk)
        service.settle_checkout(self.world, paid_member, paid_hold.pk, payment.pk, "success")
        service.offer_seat(self.world, held_member, self.event.pk)
        Member.objects.filter(pk=auto_member.pk).update(driven=False)
        service.offer_seat(self.world, auto_member, self.event.pk)
        self.at(self.event.starts_at + timedelta(minutes=1))
        service.cancel_event(self.world, self.event.pk)
        service.cancel_event(self.world, self.event.pk)
        self.assertFalse(Booking.objects.filter(sandbox=self.world, state__in=Booking.ACTIVE).exists())
        self.assertEqual(Booking.objects.filter(sandbox=self.world, state="cancelled_by_platform").count(), 3)
        self.assertEqual(Booking.objects.filter(sandbox=self.world, state="released").count(), 1)
        self.assertEqual(CreditLedger.objects.filter(sandbox=self.world, reason="restore").count(), 1)
        self.assertEqual(Refund.objects.filter(sandbox=self.world).count(), 1)
        self.assertFalse(Member.objects.filter(sandbox=self.world, last_seated_at__isnull=False).exists())

    def test_safety_exception_restores_after_reveal_before_start(self):
        service.confirm_credit(self.world, self.member, self.hold.pk)
        self.at(self.event.reveal_at + timedelta(minutes=1))
        service.cancel(self.world, self.member, self.hold.pk, safety=True)
        self.hold.refresh_from_db()
        self.member.refresh_from_db()
        self.assertEqual((self.hold.state, self.member.free_credits), ("cancelled", 1))

    def test_no_show_stays_confirmed_and_nothing_is_restored(self):
        service.confirm_credit(self.world, self.member, self.hold.pk)
        self.at(self.event.ends_at + timedelta(minutes=1))
        clock.advance(self.world)
        self.hold.refresh_from_db()
        self.assertEqual(self.hold.state, "confirmed")
        self.assertFalse(self.hold.checked_in)
        self.assertFalse(CreditLedger.objects.filter(sandbox=self.world, reason="restore").exists())

    def test_300_random_sequences_of_30_operations(self):
        rng = random.Random(7)
        for trial in range(300):
            with transaction.atomic():
                world, members, events = booking_world()
                for step in range(30):
                    op = rng.choice(("request", "seat", "seat", "credit", "checkout", "success", "success", "failure", "replay", "skip", "cancel", "venue"))
                    books = list(Booking.objects.filter(sandbox=world)) if op in ("credit", "checkout", "cancel", "success", "failure", "replay") else []
                    payments = list(Payment.objects.filter(sandbox=world)) if op in ("success", "failure", "replay") else []
                    try:
                        if op == "request":
                            set_seat_request(world, rng.choice(members), rng.choice(events).pk, rng.choice(("request", "withdraw")))
                        elif op == "seat":
                            service.offer_seat(world, rng.choice(members), rng.choice(events).pk)
                        elif op in ("credit", "checkout", "cancel") and books:
                            book = rng.choice(books)
                            member = next(m for m in members if m.pk == book.member_id)
                            operation = {"credit": service.confirm_credit, "checkout": service.start_checkout, "cancel": service.cancel}[op]
                            operation(world, member, book.pk)
                        elif op in ("success", "failure", "replay") and payments:
                            payment = rng.choice(payments)
                            book = next(b for b in books if b.pk == payment.booking_id)
                            member = next(m for m in members if m.pk == book.member_id)
                            outcome = "failure" if op == "failure" else "success"
                            service.settle_checkout(world, member, book.pk, payment.pk, outcome)
                            if op == "replay":
                                service.settle_checkout(world, member, book.pk, payment.pk, outcome)
                        elif op == "skip":
                            world.clock_offset_seconds += rng.choice((1, 3, 6, 13, 30)) * 3600
                            world.save(update_fields=["clock_offset_seconds"])
                            clock.advance(world)
                        elif op == "venue" and rng.random() < .2:
                            service.cancel_event(world, rng.choice(events).pk)
                    except ValueError:
                        pass  # Invalid transitions must leave the invariants intact.
                    with self.subTest(sequence=trial, step=step, operation=op):
                        self.assert_invariants(world)
                transaction.set_rollback(True)
        print("Booking properties: 300 sequences × 30 operations; invariants checked after all 9,000 steps.")

    def assert_invariants(self, world):
        books = {row["id"]: row for row in Booking.objects.filter(sandbox=world).values("id", "event_id", "member_id", "state", "pay_mode", "payment_id")}
        payments = {row["id"]: row for row in Payment.objects.filter(sandbox=world).values("id", "booking_id", "status", "ever_succeeded", "amount_paise")}
        refunds = Counter(Refund.objects.filter(sandbox=world).values_list("payment_id", flat=True))
        ledger = list(CreditLedger.objects.filter(sandbox=world).values("booking_id", "member_id", "reason", "delta"))
        credit_delta, ledger_counts = defaultdict(int), Counter()
        for row in ledger:
            credit_delta[row["member_id"]] += row["delta"]
            ledger_counts[(row["booking_id"], row["reason"])] += 1
        for row in Member.objects.filter(sandbox=world).values("id", "free_credits"):
            self.assertGreaterEqual(row["free_credits"], 0)
            self.assertEqual(row["free_credits"], policy.FREE_FIRST_TABLE_CREDITS + credit_delta[row["id"]])
        active = [row for row in books.values() if row["state"] in Booking.ACTIVE]
        self.assertEqual(len(active), len({(row["event_id"], row["member_id"]) for row in active}))
        for event in Event.objects.filter(sandbox=world).values("id", "capacity", "status"):
            taken = sum(row["event_id"] == event["id"] for row in active)
            self.assertLessEqual(taken, event["capacity"])
            if event["status"] == "cancelled":
                self.assertEqual(taken, 0)
        for payment in payments.values():
            book = books[payment["booking_id"]]
            self.assertLessEqual(refunds[payment["id"]], 1)
            if payment["status"] == "succeeded":
                self.assertTrue(payment["ever_succeeded"])
                self.assertEqual(book["payment_id"], payment["id"])
                self.assertIn(book["state"], ("confirmed", "cancelled_late"))
            if payment["status"] == "refunded":
                self.assertTrue(payment["ever_succeeded"])
                self.assertEqual(refunds[payment["id"]], 1)
        for book in books.values():
            self.assertLessEqual(ledger_counts[(book["id"], "consume")], 1)
            self.assertLessEqual(ledger_counts[(book["id"], "restore")], 1)
            restored = book["state"] in ("cancelled", "cancelled_by_platform")
            if book["pay_mode"] == "free_credit":
                self.assertEqual(ledger_counts[(book["id"], "consume")], 1)
                self.assertEqual(ledger_counts[(book["id"], "restore")], int(restored))
            elif book["pay_mode"] == "paid":
                self.assertEqual(refunds[book["payment_id"]], int(restored))
        kept = sum(row["amount_paise"] for row in payments.values() if row["status"] == "succeeded")
        paid_seats = sum(row["pay_mode"] == "paid" and row["state"] in ("confirmed", "cancelled_late") for row in books.values())
        self.assertEqual(kept, paid_seats * policy.PRICE_PAISE)


@override_settings(SECURE_SSL_REDIRECT=False, ALLOWED_HOSTS=["testserver"])
class BookingRouteTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client.post("/demo/start/priya")
        self.world = Sandbox.objects.get(pk=self.client.session["sandbox_id"])
        self.member = Member.objects.get(sandbox=self.world, key="priya")
        self.event = Event.objects.filter(sandbox=self.world).first()
        self.client.post(reverse("request-seat", args=[self.event.pk]))
        self.client.post("/app/demo/skip")
        self.hold = Booking.objects.get(sandbox=self.world, member=self.member, event=self.event)

    def test_priya_confirmation_and_vikrams_queue_text(self):
        response = self.client.get("/app/")
        self.assertContains(response, "Your seat is on hold.")
        self.assertContains(response, "Offer expires")
        self.client.post(reverse("confirm-credit", args=[self.hold.pk]))
        response = self.client.get("/app/")
        self.assertContains(response, "Seat confirmed.")
        self.assertContains(response, "Available free credits: 0")
        self.client.post("/app/persona/vikram")
        response = self.client.get("/app/")
        self.assertContains(response, "#2")
        self.assertContains(response, "Paying can&#x27;t move anyone up.")

    def test_checkout_copy_and_processed_post_replay(self):
        route = reverse("checkout", args=[self.hold.pk])
        response = self.client.get(route)
        self.assertContains(response, "SIMULATED PAYMENT: no money moves and no card details are collected.")
        self.assertContains(response, "18% GST, assumed")
        self.assertNotContains(response, self.event.venue_name)
        payment = Payment.objects.get(sandbox=self.world, booking=self.hold)
        response = self.client.post(route, {"payment_id": payment.pk, "outcome": "success"})
        self.assertContains(response, "Your seat is confirmed.")
        response = self.client.post(route, {"payment_id": payment.pk, "outcome": "success"})
        self.assertContains(response, "already processed")
        self.assertEqual(Refund.objects.filter(sandbox=self.world).count(), 0)

    def test_foreign_and_other_member_booking_routes_return_404(self):
        other = Client()
        other.post("/demo/start/priya")
        for name in ("confirm-credit", "cancel-booking", "checkout"):
            route = reverse(name, args=[self.hold.pk])
            self.assertEqual(other.post(route).status_code, 404)
            if name == "checkout":
                self.assertEqual(other.get(route).status_code, 404)
        self.client.post("/app/persona/arjun")
        for name in ("confirm-credit", "cancel-booking", "checkout"):
            self.assertEqual(self.client.post(reverse(name, args=[self.hold.pk])).status_code, 404)

    def test_foreign_payment_is_not_accepted_for_an_owned_booking(self):
        other_world, members, events = booking_world()
        # Place its first seating time in the present independently of fixed property-test dates.
        events[0].starts_at = other_world.now() + policy.SEATING_BEFORE
        events[0].ends_at = events[0].starts_at + policy.TABLE_LENGTH
        events[0].save(update_fields=["starts_at", "ends_at"])
        other_hold = service.offer_seat(other_world, members[0], events[0].pk)
        other_payment = service.start_checkout(other_world, members[0], other_hold.pk)
        response = self.client.post(reverse("checkout", args=[self.hold.pk]), {"payment_id": other_payment.pk, "outcome": "success"})
        self.assertEqual(response.status_code, 404)
        other_payment.refresh_from_db()
        self.assertEqual(other_payment.status, "pending")

    def test_venue_cancel_is_scoped_and_post_routes_require_csrf(self):
        other = create_sandbox("priya")
        protected = Client(enforce_csrf_checks=True)
        protected.cookies = self.client.cookies
        for route in (reverse("confirm-credit", args=[self.hold.pk]), reverse("cancel-booking", args=[self.hold.pk]),
                      reverse("checkout", args=[self.hold.pk]), "/app/demo/venue-cancel"):
            self.assertEqual(protected.post(route).status_code, 403)
        self.assertEqual(self.client.get("/app/demo/venue-cancel").status_code, 405)
        self.client.post("/app/demo/venue-cancel", {"sandbox_id": str(other.pk)})
        self.event.refresh_from_db()
        self.assertEqual(self.event.status, "cancelled")
        self.assertFalse(Event.objects.filter(sandbox=other, status="cancelled").exists())

    def test_expiry_refills_without_spending_the_expired_members_credit(self):
        response = self.client.post("/app/demo/skip")
        self.assertContains(response, "Your seat offer expires at")
        self.client.post("/app/demo/skip", {"confirm": "yes", "target": response.context["skip_target"]})
        self.hold.refresh_from_db()
        self.member.refresh_from_db()
        self.assertEqual(self.hold.state, "expired")
        self.assertEqual(self.member.free_credits, 1)
        self.assertEqual(Booking.objects.filter(sandbox=self.world, event=self.event, state__in=Booking.ACTIVE).count(), 6)
        self.assertTrue(Booking.objects.filter(sandbox=self.world, event=self.event, member__key="vikram", state="confirmed", pay_mode="auto").exists())

    def test_simultaneous_expiries_are_released_before_any_refill(self):
        # The normal seed auto-confirms Arjun; make his already-held offer driven
        # to exercise the same two-offer expiry that switching before seating creates.
        arjun = Member.objects.get(sandbox=self.world, key="arjun")
        Member.objects.filter(pk=arjun.pk).update(driven=True)
        Booking.objects.filter(sandbox=self.world, event=self.event, member=arjun).update(state="held", pay_mode=None)
        response = self.client.post("/app/demo/skip")
        self.assertContains(response, "Your seat offer expires at")
        self.client.post("/app/demo/skip", {"confirm": "yes", "target": response.context["skip_target"]})
        active = Booking.objects.filter(sandbox=self.world, event=self.event, state__in=Booking.ACTIVE)
        self.assertSetEqual(set(active.values_list("member__key", flat=True)), {"meera", "ananya", "kabir", "rahul", "vikram", "sameer"})
        self.assertEqual(Booking.objects.filter(sandbox=self.world, event=self.event, state="expired").count(), 2)
        self.event.refresh_from_db()
        self.assertEqual(self.event.status, "scheduled")


class BookingRaceTests(TransactionTestCase):
    def test_thirty_threads_compete_for_exactly_six_holds(self):
        world, members, events = booking_world(size=30)
        barrier = threading.Barrier(30)

        def attempt(index):
            connections.close_all()
            try:
                barrier.wait(timeout=15)
                result = service.offer_seat(world, members[index], events[0].pk, at=BASE_TIME)
                return result.pk if result else None
            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=30) as pool:
            results = list(pool.map(attempt, range(30)))
        self.assertEqual(sum(result is not None for result in results), 6)
        self.assertEqual(Booking.objects.filter(sandbox=world, state="held").count(), 6)
        print("Booking race: 30 threads, exactly 6 holds, no overselling.")
