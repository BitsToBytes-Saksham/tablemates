#!/usr/bin/env python3
"""E3 (Gate A, finding F07): do seat holds, free credits and simulated payments conserve
capacity, credits and money under races, retries, late callbacks and cancellations?

A disposable state-model probe, not product code and not a stack choice: SQLite (standard
library) is used only as a convenient transactional engine. No real payment provider, card
data or money; "payments" and "refunds" are rows in a simulation.

Rules under test (PRODUCT_THESIS.md section 4.7):
  R1 A seat offer is a HOLD that expires after HOLD_H hours; capacity counts holds + confirmed.
  R2 A hold is confirmed by one free first-seat credit or by one successful simulated payment.
  R3 Every write is idempotent: hold and payment start take an idempotency key; provider
     callbacks are de-duplicated by event id.
  R4 A success that arrives after the hold expired, or for a booking that is already confirmed
     or cancelled, never confirms a seat: it is refunded exactly once.
  R5 Member cancellation up to CUTOFF_H hours before the start restores the credit or refunds
     the payment once; later cancellation restores nothing. Platform (venue) cancellation
     restores or refunds every confirmed seat once and releases every hold.

Checks: (1) a 50-thread race for the last seats, repeated 20 times, plus a deliberately unsafe
check-then-insert variant as a negative control; (2) 3,000 random operation sequences with
invariants checked after every step, plus a mutant that confirms late payments, to show the
invariants can fail. Usage: python3 -I experiments/gateA/e3_booking_probe.py
"""
import json
import os
import random
import sqlite3
import tempfile
import threading
import time

HOLD_H, CUTOFF_H, PRICE_PAISE = 12, 24, 29_900
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e3_results.json")
SCHEMA = """
CREATE TABLE events(id TEXT PRIMARY KEY, capacity INT NOT NULL, starts_at INT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'scheduled');
CREATE TABLE members(id TEXT PRIMARY KEY, free_credits INT NOT NULL CHECK (free_credits >= 0));
CREATE TABLE bookings(id INTEGER PRIMARY KEY, event_id TEXT NOT NULL, member_id TEXT NOT NULL,
                      state TEXT NOT NULL, pay_mode TEXT, payment_id INT,
                      hold_expires_at INT NOT NULL, idem_key TEXT UNIQUE);
CREATE UNIQUE INDEX one_active ON bookings(event_id, member_id) WHERE state IN ('held','confirmed');
CREATE TABLE payments(id INTEGER PRIMARY KEY, booking_id INT NOT NULL, idem_key TEXT UNIQUE,
                      amount_paise INT NOT NULL, status TEXT NOT NULL, ever_succeeded INT DEFAULT 0);
CREATE TABLE provider_events(id TEXT PRIMARY KEY);
CREATE TABLE refunds(payment_id INT PRIMARY KEY, reason TEXT NOT NULL);
CREATE TABLE ledger(id INTEGER PRIMARY KEY, member_id TEXT, booking_id INT, delta INT, reason TEXT);
CREATE UNIQUE INDEX one_consume ON ledger(booking_id) WHERE reason = 'consume';
CREATE UNIQUE INDEX one_restore ON ledger(booking_id) WHERE reason = 'restore';
"""
ACTIVE = ("held", "confirmed")
MUTANT = {"late_confirm": False}


def connect(path=":memory:"):
    c = sqlite3.connect(path, timeout=30, isolation_level=None, check_same_thread=False)
    c.execute("PRAGMA foreign_keys=ON")
    return c


class Tx:
    """BEGIN IMMEDIATE takes the write lock up front, so check-then-act happens atomically."""

    def __init__(self, c):
        self.c = c

    def __enter__(self):
        self.c.execute("BEGIN IMMEDIATE")
        return self.c

    def __exit__(self, et, ev, tb):
        self.c.execute("COMMIT" if et is None else "ROLLBACK")
        return False


def one(c, sql, *a):
    return c.execute(sql, a).fetchone()


def _release_expired(c, now, event_id=None):
    q = "UPDATE bookings SET state='expired' WHERE state='held' AND hold_expires_at <= ?"
    c.execute(q + (" AND event_id=?" if event_id else ""), (now, event_id) if event_id else (now,))


def hold(c, member, event, now, idem):
    with Tx(c):
        prev = one(c, "SELECT id FROM bookings WHERE idem_key=?", idem)
        if prev:
            return "REPLAY", prev[0]
        ev = one(c, "SELECT capacity, starts_at, status FROM events WHERE id=?", event)
        if ev is None or ev[2] != "scheduled" or now >= ev[1]:
            return "CLOSED", None
        _release_expired(c, now, event)
        taken = one(c, "SELECT COUNT(*) FROM bookings WHERE event_id=? AND state IN ('held','confirmed')",
                    event)[0]
        if taken >= ev[0]:
            return "FULL", None
        try:
            cur = c.execute("INSERT INTO bookings(event_id, member_id, state, hold_expires_at, idem_key)"
                            " VALUES (?,?,?,?,?)", (event, member, "held", now + HOLD_H, idem))
        except sqlite3.IntegrityError:
            return "ALREADY_BOOKED", None
        return "HELD", cur.lastrowid


def confirm_free(c, booking, now):
    with Tx(c):
        b = one(c, "SELECT state, hold_expires_at, member_id FROM bookings WHERE id=?", booking)
        if b is None:
            return "NO_BOOKING"
        if b[0] == "confirmed":
            return "ALREADY_CONFIRMED"
        if b[0] != "held" or b[1] <= now:
            return "NOT_HELD_OR_EXPIRED"
        if one(c, "SELECT free_credits FROM members WHERE id=?", b[2])[0] < 1:
            return "NO_CREDIT"
        c.execute("UPDATE members SET free_credits = free_credits - 1 WHERE id=?", (b[2],))
        c.execute("INSERT INTO ledger(member_id, booking_id, delta, reason) VALUES (?,?,?,?)",
                  (b[2], booking, -1, "consume"))
        c.execute("UPDATE bookings SET state='confirmed', pay_mode='free_credit' WHERE id=?", (booking,))
        return "CONFIRMED"


def start_payment(c, booking, now, idem):
    with Tx(c):
        prev = one(c, "SELECT id FROM payments WHERE idem_key=?", idem)
        if prev:
            return "REPLAY", prev[0]
        b = one(c, "SELECT state, hold_expires_at FROM bookings WHERE id=?", booking)
        if b is None or b[0] != "held" or b[1] <= now:
            return "NOT_HELD_OR_EXPIRED", None
        cur = c.execute("INSERT INTO payments(booking_id, idem_key, amount_paise, status) VALUES (?,?,?,?)",
                        (booking, idem, PRICE_PAISE, "pending"))
        return "PENDING", cur.lastrowid


def _refund(c, payment, reason):
    c.execute("INSERT INTO refunds(payment_id, reason) VALUES (?,?)", (payment, reason))
    c.execute("UPDATE payments SET status='refunded' WHERE id=?", (payment,))


def callback(c, provider_event, payment, outcome, now):
    with Tx(c):
        try:
            c.execute("INSERT INTO provider_events(id) VALUES (?)", (provider_event,))
        except sqlite3.IntegrityError:
            return "DUPLICATE_EVENT_IGNORED"
        p = one(c, "SELECT status, booking_id FROM payments WHERE id=?", payment)
        if p is None:
            return "UNKNOWN_PAYMENT"
        if outcome == "failed":
            if p[0] == "pending":
                c.execute("UPDATE payments SET status='failed' WHERE id=?", (payment,))
            return "FAILED"
        if p[0] in ("succeeded", "refunded"):
            return "ALREADY_SETTLED"
        c.execute("UPDATE payments SET status='succeeded', ever_succeeded=1 WHERE id=?", (payment,))
        b = one(c, "SELECT state, hold_expires_at FROM bookings WHERE id=?", p[1])
        if b[0] == "held" and (b[1] > now or MUTANT["late_confirm"]):
            c.execute("UPDATE bookings SET state='confirmed', pay_mode='paid', payment_id=? WHERE id=?",
                      (payment, p[1]))
            return "CONFIRMED"
        if MUTANT["late_confirm"] and b[0] == "expired":
            try:   # the deliberately wrong rule: honour a success that arrived after expiry
                c.execute("UPDATE bookings SET state='confirmed', pay_mode='paid', payment_id=? WHERE id=?",
                          (payment, p[1]))
            except sqlite3.IntegrityError:
                return "MUTANT_BLOCKED_BY_UNIQUE_INDEX"
            return "CONFIRMED_LATE_MUTANT"
        _refund(c, payment, "late_or_duplicate_success")
        return "REFUNDED_LATE_OR_DUPLICATE"


def _restore(c, booking_id, member, pay_mode, payment_id, reason):
    if pay_mode == "free_credit":
        c.execute("UPDATE members SET free_credits = free_credits + 1 WHERE id=?", (member,))
        c.execute("INSERT INTO ledger(member_id, booking_id, delta, reason) VALUES (?,?,?,?)",
                  (member, booking_id, 1, "restore"))
    elif pay_mode == "paid":
        _refund(c, payment_id, reason)


def cancel(c, booking, now):
    with Tx(c):
        b = one(c, "SELECT b.state, b.member_id, b.pay_mode, b.payment_id, e.starts_at FROM bookings b"
                   " JOIN events e ON e.id=b.event_id WHERE b.id=?", booking)
        if b is None:
            return "NO_BOOKING"
        if b[0] == "held":
            c.execute("UPDATE bookings SET state='released' WHERE id=?", (booking,))
            return "RELEASED"
        if b[0] != "confirmed":
            return "NOTHING_TO_CANCEL"
        if now <= b[4] - CUTOFF_H:
            c.execute("UPDATE bookings SET state='cancelled' WHERE id=?", (booking,))
            _restore(c, booking, b[1], b[2], b[3], "member_cancelled_in_time")
            return "CANCELLED_RESTORED"
        c.execute("UPDATE bookings SET state='cancelled_late' WHERE id=?", (booking,))
        return "CANCELLED_LATE_NO_RESTORE"


def venue_cancel(c, event):
    with Tx(c):
        c.execute("UPDATE events SET status='cancelled' WHERE id=?", (event,))
        for bid, member, mode, pay in c.execute(
                "SELECT id, member_id, pay_mode, payment_id FROM bookings WHERE event_id=? AND state='confirmed'",
                (event,)).fetchall():
            c.execute("UPDATE bookings SET state='cancelled_by_platform' WHERE id=?", (bid,))
            _restore(c, bid, member, mode, pay, "platform_cancelled")
        c.execute("UPDATE bookings SET state='released' WHERE event_id=? AND state='held'", (event,))
        return "EVENT_CANCELLED"


def invariants(c, initial_credits):
    bad = []
    for eid, cap, status in c.execute("SELECT id, capacity, status FROM events").fetchall():
        n = one(c, "SELECT COUNT(*) FROM bookings WHERE event_id=? AND state IN ('held','confirmed')", eid)[0]
        if n > cap:
            bad.append("I1 capacity exceeded on %s: %d > %d" % (eid, n, cap))
        if status == "cancelled" and one(c, "SELECT COUNT(*) FROM bookings WHERE event_id=? AND state IN"
                                            " ('held','confirmed')", eid)[0]:
            bad.append("I5 active booking on cancelled event %s" % eid)
    for row in c.execute("SELECT event_id, member_id, COUNT(*) FROM bookings WHERE state IN ('held','confirmed')"
                         " GROUP BY 1,2 HAVING COUNT(*) > 1").fetchall():
        bad.append("I2 two active bookings %s" % (row,))
    for mid, credits in c.execute("SELECT id, free_credits FROM members").fetchall():
        led = one(c, "SELECT COALESCE(SUM(delta),0) FROM ledger WHERE member_id=?", mid)[0]
        if credits < 0 or credits != initial_credits[mid] + led:
            bad.append("I3 credit mismatch for %s" % mid)
    for pid, bid, status, ever in c.execute("SELECT id, booking_id, status, ever_succeeded FROM payments").fetchall():
        b = one(c, "SELECT state, payment_id FROM bookings WHERE id=?", bid)
        confirming = b[1] == pid and b[0] in ("confirmed", "cancelled_late")
        if status == "succeeded" and not confirming:
            bad.append("I4 kept payment %d without a seat" % pid)
        if status == "refunded" and (not ever or one(c, "SELECT COUNT(*) FROM refunds WHERE payment_id=?", pid)[0] != 1):
            bad.append("I4 bad refund on payment %d" % pid)
    for bid, state, mode, pay in c.execute("SELECT id, state, pay_mode, payment_id FROM bookings"
                                           " WHERE state LIKE 'cancelled%'").fetchall():
        restored = one(c, "SELECT COUNT(*) FROM ledger WHERE booking_id=? AND reason='restore'", bid)[0]
        refunded = pay is not None and one(c, "SELECT COUNT(*) FROM refunds WHERE payment_id=?", pay)[0]
        should = state in ("cancelled", "cancelled_by_platform")
        got = restored if mode == "free_credit" else refunded
        if bool(got) != should:
            bad.append("I7 booking %d (%s, %s) restored=%s" % (bid, state, mode, bool(got)))
    kept = one(c, "SELECT COALESCE(SUM(amount_paise),0) FROM payments WHERE status='succeeded'")[0]
    seats = one(c, "SELECT COUNT(*) FROM bookings WHERE pay_mode='paid' AND state IN ('confirmed','cancelled_late')")[0]
    if kept != seats * PRICE_PAISE:
        bad.append("I6 money kept %d != paid seats %d x price" % (kept, seats))
    return bad


# ----------------------------------------------------------------------- 1. races
def race(trials=20, threads=50, capacity=6, unsafe=False):
    results = []
    for t in range(trials):
        path = os.path.join(tempfile.mkdtemp(), "race.db")
        c0 = connect(path)
        c0.execute("PRAGMA journal_mode=WAL")
        c0.executescript(SCHEMA)
        c0.execute("INSERT INTO events VALUES ('ev', ?, 100, 'scheduled')", (capacity,))
        outcomes, barrier = [], threading.Barrier(threads)

        def worker(i):
            c = connect(path)
            barrier.wait()
            if unsafe:   # negative control: separate autocommit statements (check, then act)
                n = one(c, "SELECT COUNT(*) FROM bookings WHERE event_id='ev' AND state IN ('held','confirmed')")[0]
                time.sleep(0.002)
                if n < capacity:
                    c.execute("INSERT INTO bookings(event_id, member_id, state, hold_expires_at, idem_key)"
                              " VALUES ('ev', ?, 'held', 12, ?)", ("m%d" % i, "k%d" % i))
                    outcomes.append("HELD")
                else:
                    outcomes.append("FULL")
            else:
                outcomes.append(hold(c, "m%d" % i, "ev", 0, "k%d" % i)[0])
            c.close()

        ts = [threading.Thread(target=worker, args=(i,)) for i in range(threads)]
        for th in ts:
            th.start()
        for th in ts:
            th.join()
        held = one(c0, "SELECT COUNT(*) FROM bookings WHERE state='held'")[0]
        results.append(dict(trial=t, held_rows=held, held_replies=outcomes.count("HELD"),
                            full_replies=outcomes.count("FULL")))
        c0.close()
    return dict(unsafe=unsafe, trials=trials, threads=threads, capacity=capacity,
                trials_oversold=sum(r["held_rows"] > capacity for r in results),
                trials_exactly_full=sum(r["held_rows"] == capacity for r in results),
                max_held=max(r["held_rows"] for r in results))


# -------------------------------------------------------------- 2. random sequences
def random_sequences(n_seq=3000, steps=40, seed=7, mutant=False):
    MUTANT["late_confirm"] = mutant
    rng = random.Random(seed)
    totals = dict(sequences=0, operations=0, violating_sequences=0, outcomes={})
    first = None
    for s in range(n_seq):
        c = connect()
        c.executescript(SCHEMA)
        for e in ("e1", "e2"):
            c.execute("INSERT INTO events VALUES (?, 3, 100, 'scheduled')", (e,))
        members = ["m%d" % i for i in range(6)]
        initial = {m: 1 for m in members}
        for m in members:
            c.execute("INSERT INTO members VALUES (?, 1)", (m,))
        now, bookings, payments, provider_events, violated = 0, [], [], [], False
        for _ in range(steps):
            op = rng.choice(["hold", "hold", "replay_hold", "free", "pay", "replay_pay", "ok", "ok",
                             "fail", "dup_event", "tick", "cancel", "venue"])
            if op in ("hold", "replay_hold"):
                key = "h%d" % rng.randint(0, 25) if op == "replay_hold" else "h%d" % rng.randint(0, 10**9)
                r, bid = hold(c, rng.choice(members), rng.choice(["e1", "e2"]), now, key)
                if bid:
                    bookings.append(bid)
            elif op == "free" and bookings:
                r = confirm_free(c, rng.choice(bookings), now)
            elif op in ("pay", "replay_pay") and bookings:
                key = "p%d" % rng.randint(0, 25) if op == "replay_pay" else "p%d" % rng.randint(0, 10**9)
                r, pid = start_payment(c, rng.choice(bookings), now, key)
                if pid:
                    payments.append(pid)
            elif op in ("ok", "fail") and payments:
                ev = "pe%d" % rng.randint(0, 10**9)
                provider_events.append((ev, op))
                r = callback(c, ev, rng.choice(payments), "succeeded" if op == "ok" else "failed", now)
            elif op == "dup_event" and provider_events:
                ev, kind = rng.choice(provider_events)
                r = callback(c, ev, rng.choice(payments), "succeeded" if kind == "ok" else "failed", now)
            elif op == "tick":
                now += rng.choice([1, 3, 6, 13, 30])
                r = "TICK"
            elif op == "cancel" and bookings:
                r = cancel(c, rng.choice(bookings), now)
            elif op == "venue" and rng.random() < 0.2:
                r = venue_cancel(c, rng.choice(["e1", "e2"]))
            else:
                r = "SKIP"
            r = r if isinstance(r, str) else r[0]
            totals["outcomes"][r] = totals["outcomes"].get(r, 0) + 1
            totals["operations"] += 1
            bad = invariants(c, initial)
            if bad and not violated:
                violated = True
                totals["violating_sequences"] += 1
                if first is None:
                    first = dict(sequence=s, op=op, violations=bad)
        totals["sequences"] += 1
        c.close()
    MUTANT["late_confirm"] = False
    totals["first_violation"] = first
    totals["mutant"] = mutant
    return totals


def main():
    t0 = time.time()
    out = dict(rules=dict(HOLD_H=HOLD_H, CUTOFF_H=CUTOFF_H, PRICE_PAISE=PRICE_PAISE),
               race_safe=race(), race_unsafe_negative_control=race(unsafe=True),
               random_sequences=random_sequences(),
               random_sequences_mutant_negative_control=random_sequences(n_seq=300, mutant=True))
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "random_sequences"}, indent=1)[:2500])
    rs = out["random_sequences"]
    print("random sequences:", rs["sequences"], "operations:", rs["operations"],
          "violating sequences:", rs["violating_sequences"])
    print("outcome counts:", json.dumps(rs["outcomes"]))


if __name__ == "__main__":
    main()
