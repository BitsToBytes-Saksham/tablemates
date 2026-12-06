import hashlib
import itertools
import random
from dataclasses import replace
from datetime import timedelta

from django.db import connection
from django.test import SimpleTestCase, TestCase
from django.test.utils import CaptureQueriesContext

from core import clock, policy, seating
from core.models import Block, Booking, Event, Member, PriorPair, SeatRequest
from core.services.booking import confirm_credit
from core.services.sandbox import create_sandbox, set_seat_request
from core.services.seating_service import seat_event


def straight(women=3, men=3):
    return [seating.Candidate(f"W{i}", "W", frozenset("M"), 27, 22, 33) for i in range(women)] + [
        seating.Candidate(f"M{i}", "M", frozenset("W"), 27, 22, 33) for i in range(men)]


def pool_for(members, blocks=(), prior=()):
    return seating.Pool({member.id: member for member in members}, {frozenset(pair) for pair in blocks}, {frozenset(pair) for pair in prior})


class SeatingTests(SimpleTestCase):
    event = seating.Table("EV1")

    def test_balanced_six_and_both_directions_of_age_reciprocity(self):
        pool = pool_for(straight())
        table = seating.allocate(pool, self.event)["tables"][0]
        self.assertEqual(len(table), policy.SEATS_MAX)
        self.assertFalse(seating.violations(pool, self.event, table, k=3))
        woman = replace(pool.members["W0"], age_min=25, age_max=30)
        man = replace(pool.members["M0"], age=32)
        self.assertFalse(seating.reciprocal(woman, man))
        self.assertFalse(seating.reciprocal(man, woman))
        altered = pool_for([woman, man] + [m for m in straight() if m.id not in {"W0", "M0"}])
        for table in seating.allocate(altered, self.event)["tables"]:
            self.assertFalse(seating.violations(altered, self.event, table))

    def test_incompatible_ages_produce_honest_empty_result(self):
        people = [replace(m, age=33, age_min=30, age_max=36) if m.gender == "W" else
                  replace(m, age=24, age_min=21, age_max=27) for m in straight()]
        result = seating.allocate(pool_for(people), self.event)
        self.assertEqual(result["tables"], [])
        self.assertEqual({r["reason"] for r in result["unseated"].values()}, {"NO_COMPATIBLE_MEMBERS_IN_POOL"})
        self.assertTrue(all(r["queue_position"] is None for r in result["unseated"].values()))

    def test_blocks_and_prior_pairs_are_kept_apart(self):
        people = [replace(m, wait=5) if m.id == "W0" else m for m in straight(3, 4)]
        for kind in ("blocks", "prior"):
            for pair in (("W0", "M0"), ("M0", "W0")):
                pool = pool_for(people, **{kind: [pair]})
                table = seating.allocate(pool, self.event)["tables"][0]
                self.assertIn("W0", table)
                self.assertNotIn("M0", table)
                self.assertFalse(seating.violations(pool, self.event, table))

    def test_inactive_restricted_underage_and_unrequested_are_excluded(self):
        base = straight()[0]
        people = straight() + [replace(base, id="inactive", active=False), replace(base, id="restricted", restricted=True),
                               replace(base, id="minor", age=17), replace(base, id="not-requested", requested=False)]
        result = seating.allocate(pool_for(people), self.event)
        self.assertEqual(result["excluded"], {"inactive": "INACTIVE", "restricted": "RESTRICTED", "minor": "UNDER_18", "not-requested": "NOT_REQUESTED"})
        self.assertEqual(len(result["tables"][0]), 6)

    def test_long_side_wait_and_capacity_only_positions(self):
        people = [replace(m, wait=i) for i, m in enumerate(straight(3, 9))]
        pool = pool_for(people)
        result = seating.allocate(pool, self.event)
        self.assertSetEqual(set(result["tables"][0]), {"W0", "W1", "W2", "M6", "M7", "M8"})
        for position, key in enumerate(["M5", "M4", "M3", "M2", "M1", "M0"], 1):
            self.assertEqual(result["unseated"][key]["reason"], seating.CAPACITY_REASON)
            self.assertEqual(result["unseated"][key]["queue_position"], position)

    def test_single_gender_requires_every_members_opt_in(self):
        people = [seating.Candidate(f"L{i}", "W", frozenset("W"), 28, 24, 34, same_gender_ok=True) for i in range(6)]
        self.assertEqual(len(seating.allocate(pool_for(people), self.event)["tables"][0]), 6)
        people[0] = replace(people[0], wait=9, same_gender_ok=False)
        result = seating.allocate(pool_for(people), self.event)
        self.assertNotIn("L0", result["tables"][0])
        self.assertEqual(result["unseated"]["L0"]["reason"], "NO_VALID_TABLE_UNDER_CONSTRAINTS")

    def test_bisexual_member_and_input_order_determinism(self):
        people = straight(4, 7)
        people[0] = replace(people[0], seeks=frozenset({"M", "W"}), wait=10)
        expected = seating.allocate(pool_for(people), self.event)
        self.assertIn(people[0].id, expected["tables"][0])
        for seed in range(10):
            random.Random(seed).shuffle(people)
            self.assertEqual(seating.allocate(pool_for(people), self.event), expected)

    def test_refill_keep_smaller_and_cancel(self):
        pool = pool_for(straight(3, 4))
        table = seating.allocate(pool, self.event)["tables"][0]
        leaver = next(key for key in table if key.startswith("M"))
        remaining = [key for key in table if key != leaver]
        spare = [key for key in pool.members if key not in table]
        result = seating.refill_or_cancel(pool, self.event, remaining, spare)
        self.assertEqual(result["outcome"], "REFILLED")
        self.assertFalse(seating.violations(pool, self.event, result["table"]))
        self.assertEqual(seating.refill_or_cancel(pool, self.event, remaining, [])["outcome"], "KEPT_SMALLER")
        broken = [key for key in table if key not in ("W0", "W1")]
        self.assertEqual(seating.refill_or_cancel(pool, self.event, broken, [])["outcome"], "TABLE_CANCELLED_CREDITS_RESTORED")

    def test_search_limit_is_reported_without_claiming_incompatibility(self):
        result = seating.allocate(pool_for(straight()), self.event, budget=0)
        self.assertEqual(result["tables"], [])
        self.assertEqual({item["reason"] for item in result["unseated"].values()}, {"UNDETERMINED_SEARCH_LIMIT"})

    def test_300_random_pools_against_independent_exhaustive_oracle(self):
        rng = random.Random(11)
        for trial in range(300):
            people = []
            for i in range(rng.randint(6, 10)):
                gender = rng.choices(["W", "M", "N"], [47, 48, 5])[0]
                opposite = {"W": {"M"}, "M": {"W"}, "N": {"W", "M"}}[gender]
                seeks = rng.choices([opposite, {gender}, {"W", "M", "N"}], [8, 1, 1])[0]
                age = rng.randint(24, 30)
                people.append(seating.Candidate(str(i), gender, frozenset(seeks), age, age-rng.randint(2, 5),
                    age+rng.randint(2, 6), wait=rng.randint(0, 6), active=rng.random() < .95,
                    restricted=rng.random() < .05, requested=rng.random() < .95, same_gender_ok=rng.random() < .5))
            pairs = list(itertools.combinations([m.id for m in people], 2))
            pool = pool_for(people, [p for p in pairs if rng.random() < .03], [p for p in pairs if rng.random() < .03])
            eligible = [m for m in people if m.active and not m.restricted and m.age >= policy.ADULT_AGE and m.requested]
            conflicts = pool.blocks | pool.prior

            def reciprocal(a, b):
                return a.gender in b.seeks and b.gender in a.seeks and b.age_min <= a.age <= b.age_max and a.age_min <= b.age <= a.age_max

            def valid(group):
                if any(frozenset((a.id, b.id)) in conflicts for a, b in itertools.combinations(group, 2)):
                    return False
                if len({m.gender for m in group}) == 1 and not all(m.same_gender_ok for m in group):
                    return False
                return all(sum(reciprocal(m, other) for other in group if m.id != other.id) >= policy.MIN_RECIPROCAL for m in group)

            valid_tables = [frozenset(m.id for m in group) for size in range(policy.SEATS_MIN, policy.SEATS_MAX + 1)
                            for group in itertools.combinations(eligible, size) if valid(group)]
            result = seating.allocate(pool, self.event)
            with self.subTest(pool=trial):
                self.assertEqual(bool(result["tables"]), bool(valid_tables))
                selected = [key for table in result["tables"] for key in table]
                self.assertEqual(len(selected), len(set(selected)))
                for table in result["tables"]:
                    self.assertIn(frozenset(table), valid_tables)
                capacity_keys = []
                for key, item in result["unseated"].items():
                    member = pool.members[key]
                    count = sum(other.id != key and reciprocal(member, other) and frozenset((key, other.id)) not in conflicts for other in eligible)
                    expected = ("NO_COMPATIBLE_MEMBERS_IN_POOL" if count < policy.MIN_RECIPROCAL else
                                seating.CAPACITY_REASON if any(key in table for table in valid_tables) else "NO_VALID_TABLE_UNDER_CONSTRAINTS")
                    self.assertEqual(item["reason"], expected)
                    if expected == seating.CAPACITY_REASON:
                        capacity_keys.append(key)
                    else:
                        self.assertIsNone(item["queue_position"])
                ordered = sorted(capacity_keys, key=lambda key: (-pool.members[key].wait, hashlib.sha256(f"EV1:{key}".encode()).hexdigest()))
                self.assertEqual([result["unseated"][key]["queue_position"] for key in ordered], list(range(1, len(ordered)+1)))
        print("Seating oracle: 300 pools; 0 invalid/double seats, false-empty results or reason disagreements.")


class SeedSeatingTests(TestCase):
    def test_exact_seed_tables_waitlists_and_no_payment_reads(self):
        for _ in range(3):
            world = create_sandbox("priya")
            priya = Member.objects.get(sandbox=world, key="priya")
            first, second = Event.objects.filter(sandbox=world)
            set_seat_request(world, priya, first.pk, "request")
            set_seat_request(world, priya, second.pk, "request")
            world.clock_offset_seconds = int((first.seating_at - world.now()).total_seconds()) + 60
            world.save(update_fields=["clock_offset_seconds"])
            with CaptureQueriesContext(connection) as queries:
                clock.advance(world)
            self.assertFalse(any('FROM "core_payment"' in query["sql"] or 'FROM "core_refund"' in query["sql"] for query in queries))
            self.assertSetEqual(set(Booking.objects.filter(sandbox=world, event=first).values_list("member__key", flat=True)),
                                {"priya", "meera", "ananya", "arjun", "kabir", "rahul"})
            for key, position in (("dev", 1), ("vikram", 2), ("sameer", 3)):
                request = SeatRequest.objects.get(sandbox=world, event=first, member__key=key)
                self.assertEqual((request.reason_code, request.queue_position), (seating.CAPACITY_REASON, position))
            for key in ("zoya", "farhan"):
                request = SeatRequest.objects.get(sandbox=world, event=first, member__key=key)
                self.assertEqual(request.reason_code, "NO_COMPATIBLE_MEMBERS_IN_POOL")
                self.assertIsNone(request.queue_position)
            held = Booking.objects.get(sandbox=world, event=first, member=priya)
            self.assertEqual(held.hold_expires_at, first.seating_at + policy.HOLD_FOR)
            confirm_credit(world, priya, held.pk)
            world.clock_offset_seconds += int((second.seating_at - world.now()).total_seconds()) + 60
            world.save(update_fields=["clock_offset_seconds"])
            clock.advance(world)
            self.assertSetEqual(set(Booking.objects.filter(sandbox=world, event=second).values_list("member__key", flat=True)),
                                {"priya", "divya", "tanvi", "dev", "vikram", "sameer"})
            for key, position in (("nikhil", 1), ("joseph", 2)):
                self.assertEqual(SeatRequest.objects.get(sandbox=world, event=second, member__key=key).queue_position, position)

    def test_database_blocks_and_prior_pairs_are_loaded(self):
        for model in (Block, PriorPair):
            world = create_sandbox("priya")
            first = Event.objects.filter(sandbox=world).first()
            priya = Member.objects.get(sandbox=world, key="priya")
            arjun = Member.objects.get(sandbox=world, key="arjun")
            set_seat_request(world, priya, first.pk, "request")
            if model is Block:
                Block.objects.create(sandbox=world, blocker=priya, blocked=arjun, created_at=world.now())
            else:
                a, b = sorted((priya.pk, arjun.pk))
                PriorPair.objects.create(sandbox=world, member_a_id=a, member_b_id=b, event=first)
            world.clock_offset_seconds = int((first.seating_at - world.now()).total_seconds()) + 60
            world.save(update_fields=["clock_offset_seconds"])
            seat_event(world, first.pk)
            selected = set(Booking.objects.filter(sandbox=world, event=first).values_list("member_id", flat=True))
            self.assertTrue(selected)
            self.assertFalse({priya.pk, arjun.pk} <= selected)
