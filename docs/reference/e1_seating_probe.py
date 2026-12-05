#!/usr/bin/env python3
"""E1 (Gate A, finding F05): can eligible, fair table seating be computed honestly?

A disposable feasibility probe on synthetic data, not product code and not a stack choice.
It checks one candidate rule set (PRODUCT_THESIS.md section 4.6):

  Hard constraints for a table of 4 to 6 members at one slot and zone
    H1 every member is active, an adult (18+) and chose this slot and zone
    H2 no blocked pair (either direction) and no pair who have shared a table before
    H3 every member has at least K_MIN = 2 reciprocal candidates at the table: people whose
       gender each seeks and whose age each accepts, in both directions
    H4 a table whose members all share one gender needs every member's opt-in, because the
       composition would let tablemates infer each other's preferences
  Soft preferences: longest wait first (stable hash tie-break), six seats, then balance
  (every member with 3 or more candidates) before smaller or less balanced tables.

Three checks:
  1. Hand-built fixtures with expected outcomes (feasible, infeasible, blocked, age, repeat,
     inactive, backlog, single-gender opt-in, cancellation refill, bisexual member).
  2. 400 random small pools compared with exhaustive search: the allocator must never output
     an invalid table, must find a table whenever one exists, and its reason codes must agree
     with the exhaustive answer. Packing gaps (fewer tables than the maximum) are reported.
  3. A 26-week, 10-seed simulation of a 200-member pool with 30% women and 50% weekly
     participation, with cancellations and no-shows, to measure waits, reasons and robustness.

Usage: python3 -I experiments/gateA/e1_seating_probe.py   (standard library only)
"""
import hashlib
import itertools
import json
import os
import random
import statistics
import time

K_MIN, MIN_SIZE, CAP, ADULT = 2, 4, 6, 18
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e1_results.json")


def member(mid, g, seeks, age, lo, hi, slots=("SAT",), zones=("C",), same_ok=False,
           active=True, wait=0):
    return dict(id=mid, g=g, seeks=frozenset(seeks), age=age, lo=lo, hi=hi,
                slots=frozenset(slots), zones=frozenset(zones), same_ok=same_ok,
                active=active, wait=wait)


def reciprocal(a, b):
    return (b["g"] in a["seeks"] and a["g"] in b["seeks"]
            and a["lo"] <= b["age"] <= a["hi"] and b["lo"] <= a["age"] <= b["hi"])


class Pool:
    def __init__(self, members, blocks=(), prior=()):
        self.m = {x["id"]: x for x in members}
        self.blocks = {frozenset(p) for p in blocks}
        self.prior = {frozenset(p) for p in prior}

    def conflict(self, a, b):
        p = frozenset((a, b))
        return p in self.blocks or p in self.prior


def exclusion(m, ev):
    if not m["active"]:
        return "INACTIVE"
    if m["age"] < ADULT:
        return "UNDER_18"
    if ev["slot"] not in m["slots"]:
        return "SLOT_NOT_CHOSEN"
    if ev["zone"] not in m["zones"]:
        return "ZONE_NOT_CHOSEN"
    return None


def violations(pool, ev, ids, k=K_MIN):
    """Every hard-constraint violation for a proposed table (empty list = valid)."""
    v = []
    if not MIN_SIZE <= len(ids) <= CAP:
        v.append("size %d" % len(ids))
    ms = [pool.m[i] for i in ids]
    v += ["%s %s" % (m["id"], exclusion(m, ev)) for m in ms if exclusion(m, ev)]
    for a, b in itertools.combinations(ids, 2):
        p = frozenset((a, b))
        if p in pool.blocks:
            v.append("blocked pair %s-%s" % (a, b))
        if p in pool.prior:
            v.append("repeat pair %s-%s" % (a, b))
    for m in ms:
        c = sum(reciprocal(m, o) for o in ms if o is not m)
        if c < k:
            v.append("%s has %d reciprocal candidates" % (m["id"], c))
    if len({m["g"] for m in ms}) == 1 and not all(m["same_ok"] for m in ms):
        v.append("single-gender table without every member's opt-in")
    return v


class SearchLimit(Exception):
    pass


def find_table(pool, ev, head, cands, size, k, budget):
    """Depth-first search, in queue order, for a valid table of `size` that includes `head`."""
    rec = {i: {j for j in [head] + cands if j != i and reciprocal(pool.m[i], pool.m[j])
               and not pool.conflict(i, j)} for i in [head] + cands}
    cands = [c for c in cands if not pool.conflict(head, c)]
    chosen, nodes = [head], [0]

    def promising(start):
        rest = set(cands[start:])
        need = size - len(chosen)
        for x in chosen:
            have = sum(1 for y in chosen if y in rec[x])
            if have + min(need, len(rec[x] & rest)) < k:
                return False
        return True

    def dfs(start):
        nodes[0] += 1
        if nodes[0] > budget:
            raise SearchLimit
        if len(chosen) == size:
            return list(chosen) if not violations(pool, ev, chosen, k) else None
        if not promising(start):
            return None
        for idx in range(start, len(cands) - (size - len(chosen)) + 1):
            c = cands[idx]
            if any(pool.conflict(c, x) for x in chosen):
                continue
            chosen.append(c)
            res = dfs(idx + 1)
            chosen.pop()
            if res:
                return res
        return None

    return dfs(0)


SHAPES = ((6, 3), (6, 2), (5, 2), (4, 2))   # (seats, minimum candidates): balanced six first


def tiebreak(ev_id, mid):
    return hashlib.sha256(("%s:%s" % (ev_id, mid)).encode()).hexdigest()


def queue_order(pool, ev, ids):
    return sorted(ids, key=lambda i: (-pool.m[i]["wait"], tiebreak(ev["id"], i)))


def table_for(pool, ev, head, cands, budget):
    for size, k in SHAPES:
        t = find_table(pool, ev, head, cands, size, k, budget)
        if t:
            return t
    return None


def allocate(pool, ev, max_tables=50, budget=200_000, explain="full"):
    """Seat members in queue order. explain="full" re-searches the whole pool to tell capacity
    from constraints (used on fixtures and small pools); explain="fast" reuses the failed head
    search, which already proves no valid table existed among the members left at that point."""
    excluded = {i: r for i in pool.m if (r := exclusion(pool.m[i], ev))}
    avail = [i for i in pool.m if i not in excluded]
    q = queue_order(pool, ev, avail)
    tables, seated, limited, failed_head = [], set(), set(), set()
    for head in q:
        if head in seated or len(tables) >= max_tables:
            continue
        cands = [c for c in q if c != head and c not in seated]
        try:
            t = table_for(pool, ev, head, cands, budget)
        except SearchLimit:
            limited.add(head)
            t = None
        if t:
            tables.append(t)
            seated.update(t)
        else:
            failed_head.add(head)
    unseated = {}
    waiting = [i for i in q if i not in seated]
    for pos, i in enumerate(waiting, 1):
        compatible = [j for j in avail if j != i and reciprocal(pool.m[i], pool.m[j])
                      and not pool.conflict(i, j)]
        if len(compatible) < K_MIN:
            reason = "NO_COMPATIBLE_MEMBERS_IN_POOL"
        elif explain == "fast":
            if i in limited:
                reason = "UNDETERMINED_SEARCH_LIMIT"
            elif all(j in seated for j in compatible):
                reason = "CAPACITY_COMPATIBLE_MEMBERS_SEATED_BY_LONGER_WAIT"
            elif i in failed_head:
                reason = "NO_VALID_TABLE_WITH_REMAINING_MEMBERS"
            else:
                reason = "CAPACITY_ALL_TABLES_FULL"
        else:
            try:
                exists = table_for(pool, ev, i, [c for c in q if c != i], budget) is not None
            except SearchLimit:
                exists = None
            if exists is None or i in limited:
                reason = "UNDETERMINED_SEARCH_LIMIT"
            elif not exists:
                reason = "NO_VALID_TABLE_UNDER_CONSTRAINTS"
            elif len(tables) >= max_tables:
                reason = "CAPACITY_ALL_TABLES_FULL"
            else:
                reason = "CAPACITY_COMPATIBLE_MEMBERS_SEATED_BY_LONGER_WAIT"
        unseated[i] = dict(reason=reason, queue_position=pos, compatible_in_pool=len(compatible))
    return dict(tables=tables, unseated=unseated, excluded=excluded)


# ---------------------------------------------------------------- 1. fixtures
EV = dict(id="EV1", slot="SAT", zone="C")


def straight(n_w, n_m, age=27, lo=22, hi=33, prefix=("W", "M"), **kw):
    ws = [member("%s%d" % (prefix[0], i + 1), "W", {"M"}, age, lo, hi, **kw) for i in range(n_w)]
    ms = [member("%s%d" % (prefix[1], i + 1), "M", {"W"}, age, lo, hi, **kw) for i in range(n_m)]
    return ws + ms


def fixtures():
    out = []

    def case(name, pool, expect, max_tables=50):
        res = allocate(pool, EV, max_tables)
        invalid = [t for t in res["tables"] if violations(pool, EV, t)]
        ok, detail = expect(res, pool)
        out.append(dict(name=name, passed=bool(ok and not invalid), detail=detail,
                        tables=res["tables"], unseated=res["unseated"], excluded=res["excluded"],
                        invalid_tables=invalid))

    case("F1 feasible full table (3 women, 3 men)", Pool(straight(3, 3)),
         lambda r, p: (len(r["tables"]) == 1 and len(r["tables"][0]) == 6, "one table of six"))

    young = [member("M%d" % i, "M", {"W"}, 24, 21, 27) for i in range(1, 4)]
    older = [member("W%d" % i, "W", {"M"}, 33, 30, 36) for i in range(1, 4)]
    case("F2 incompatible ages: nobody seated, reasons given", Pool(young + older),
         lambda r, p: (not r["tables"] and all(u["reason"] == "NO_COMPATIBLE_MEMBERS_IN_POOL"
                                              for u in r["unseated"].values()),
                       "no table; every member told why"))

    ms = straight(3, 4)
    ms[0]["wait"] = 5   # W1 has waited longest
    case("F3 blocked pair never seated together", Pool(ms, blocks=[("W1", "M1")]),
         lambda r, p: (len(r["tables"]) == 1 and not {"W1", "M1"} <= set(r["tables"][0]),
                       "W1 seated without M1"))

    w1 = member("W1", "W", {"M"}, 27, 25, 30)
    m1 = member("M1", "M", {"W"}, 32, 22, 35)        # W1 does not accept 32
    others = straight(2, 2, prefix=("Wx", "Mx"))
    pool4 = Pool([w1, m1] + others)
    case("F4 age reciprocity counted both ways", pool4,
         lambda r, p: (not reciprocal(w1, m1) and all(not violations(p, EV, t) for t in r["tables"]),
                       "W1-M1 not counted as candidates; any table is valid"))

    case("F5 previous tablemates not reseated together", Pool(straight(3, 4), prior=[("W2", "M2")]),
         lambda r, p: (len(r["tables"]) == 1 and not {"W2", "M2"} <= set(r["tables"][0]),
                       "W2 and M2 kept apart"))

    ms = straight(3, 3) + [member("M9", "M", {"W"}, 27, 22, 33, active=False),
                           member("M8", "M", {"W"}, 17, 16, 20),
                           member("M7", "M", {"W"}, 27, 22, 33, slots=("SUN",))]
    case("F6 inactive, under-18 and wrong-slot members excluded with reasons", Pool(ms),
         lambda r, p: (r["excluded"] == {"M9": "INACTIVE", "M8": "UNDER_18", "M7": "SLOT_NOT_CHOSEN"},
                       "three exclusions with reason codes"))

    ms = straight(3, 9)
    for i, m in enumerate(ms):
        m["wait"] = i       # later men have waited longer
    case("F7 long-side backlog: longest-waiting men seated, the rest queued with reasons",
         Pool(ms),
         lambda r, p: (len(r["tables"]) == 1
                       and {"M7", "M8", "M9"} <= set(r["tables"][0])
                       and all(u["reason"] == "CAPACITY_COMPATIBLE_MEMBERS_SEATED_BY_LONGER_WAIT"
                               for u in r["unseated"].values()),
                       "M7-M9 seated; six men queued with positions"))

    lesb = [member("L%d" % i, "W", {"W"}, 28, 24, 34, same_ok=True) for i in range(1, 7)]
    case("F8a single-gender table when all six opted in", Pool(lesb),
         lambda r, p: (len(r["tables"]) == 1 and len(r["tables"][0]) == 6, "one table of six"))
    lesb2 = [dict(x) for x in lesb]
    lesb2[0]["same_ok"] = False
    lesb2[0]["wait"] = 9
    case("F8b member without opt-in is not placed at a single-gender table", Pool(lesb2),
         lambda r, p: ("L1" not in sum(r["tables"], [])
                       and r["unseated"]["L1"]["reason"] == "NO_VALID_TABLE_UNDER_CONSTRAINTS",
                       "L1 waits with an honest reason; the others still get a table"))

    bi = member("B1", "W", {"M", "W"}, 27, 22, 33)
    case("F10 bisexual member counted correctly", Pool([bi] + straight(2, 3)),
         lambda r, p: (len(r["tables"]) == 1 and "B1" in r["tables"][0], "B1 seated"))

    # F11: determinism. The same members in a different input order give the same tables.
    base = straight(4, 7)
    for i, m in enumerate(base):
        m["wait"] = i % 3
    runs = []
    for shuffle_seed in range(5):
        ms = [dict(m) for m in base]
        random.Random(shuffle_seed).shuffle(ms)
        runs.append(sorted(sorted(t) for t in allocate(Pool(ms), EV)["tables"]))
    out.append(dict(name="F11 deterministic: input order does not change the result",
                    passed=all(r == runs[0] for r in runs) and bool(runs[0]),
                    detail=dict(tables=runs[0], runs=len(runs))))

    # F9: cancellation handling after seating (refill, or cancel and restore).
    pool9 = Pool(straight(3, 4))
    t = allocate(pool9, EV)["tables"][0]
    spare = [i for i in pool9.m if i not in t]
    leaver = next(i for i in t if i.startswith("M"))
    refill = refill_or_cancel(pool9, EV, [i for i in t if i != leaver], spare)
    pool9b = Pool(straight(3, 3))
    t2 = allocate(pool9b, EV)["tables"][0]
    after = [i for i in t2 if i not in ("W1", "W2")]
    cancel = refill_or_cancel(pool9b, EV, after, [])
    out.append(dict(name="F9 cancellation: refill from waitlist, else cancel and restore",
                    passed=(refill["outcome"] == "REFILLED" and not violations(pool9, EV, refill["table"])
                            and cancel["outcome"] == "TABLE_CANCELLED_CREDITS_RESTORED"),
                    detail=dict(refill=refill, cancel=cancel)))
    return out


def refill_or_cancel(pool, ev, remaining, waitlist):
    """After a cancellation: refill from the waitlist in queue order if a valid replacement
    exists; otherwise keep the smaller table if it is still valid; otherwise cancel it, restore
    every member's credit and keep their queue priority."""
    for c in queue_order(pool, ev, waitlist):
        if not exclusion(pool.m[c], ev) and not violations(pool, ev, remaining + [c]):
            return dict(outcome="REFILLED", table=remaining + [c], added=c)
    if not violations(pool, ev, remaining):
        return dict(outcome="KEPT_SMALLER", table=remaining)
    return dict(outcome="TABLE_CANCELLED_CREDITS_RESTORED", table=[], members_keep_queue_priority=remaining)


# ---------------------------------------------------- 2. random pools vs exhaustive search
def random_pool(rng, n):
    ms = []
    for i in range(n):
        g = rng.choices(["W", "M", "N"], [0.47, 0.48, 0.05])[0]
        kind = rng.choices(["straight", "same", "both"], [0.80, 0.10, 0.10])[0]
        other = {"W": {"M"}, "M": {"W"}, "N": {"W", "M"}}[g]
        seeks = {"straight": other, "same": {g}, "both": {"W", "M", "N"}}[kind]
        age = rng.randint(24, 30)
        ms.append(member("P%02d" % i, g, seeks, age, age - rng.randint(2, 5), age + rng.randint(2, 6),
                         slots=("SAT",) if rng.random() < 0.95 else ("SUN",),
                         same_ok=rng.random() < 0.5, active=rng.random() < 0.95,
                         wait=rng.randint(0, 6)))
    pairs = list(itertools.combinations([m["id"] for m in ms], 2))
    return Pool(ms, blocks=[p for p in pairs if rng.random() < 0.03],
                prior=[p for p in pairs if rng.random() < 0.03])


def exhaustive(pool, ev):
    avail = [i for i in pool.m if not exclusion(pool.m[i], ev)]
    valid = [list(c) for s in range(MIN_SIZE, CAP + 1) for c in itertools.combinations(avail, s)
             if not violations(pool, ev, list(c))]

    def pack(start, used):
        best = 0
        for idx in range(start, len(valid)):
            if not used & set(valid[idx]):
                best = max(best, 1 + pack(idx + 1, used | set(valid[idx])))
        return best

    return valid, (pack(0, set()) if len(valid) <= 60 else None)


def random_check(n_pools=400, seed=11):
    rng = random.Random(seed)
    stats = dict(pools=0, pools_with_valid_table=0, invalid_tables=0, double_seated=0,
                 false_empty=0, reason_disagreements=0, packing_gap_hist={}, undetermined=0)
    examples = []
    for _ in range(n_pools):
        pool = random_pool(rng, rng.randint(6, 12))
        res = allocate(pool, EV)
        valid, max_pack = exhaustive(pool, EV)
        stats["pools"] += 1
        stats["pools_with_valid_table"] += bool(valid)
        flat = sum(res["tables"], [])
        stats["double_seated"] += len(flat) - len(set(flat))
        bad = [t for t in res["tables"] if violations(pool, EV, t)]
        stats["invalid_tables"] += len(bad)
        if valid and not res["tables"]:
            stats["false_empty"] += 1
            examples.append(dict(kind="false_empty", members=list(pool.m)))
        for i, u in res["unseated"].items():
            in_some = any(i in t for t in valid)
            if u["reason"] == "UNDETERMINED_SEARCH_LIMIT":
                stats["undetermined"] += 1
            elif u["reason"].startswith("NO_") and in_some:
                stats["reason_disagreements"] += 1
            elif u["reason"].startswith("CAPACITY") and not in_some:
                stats["reason_disagreements"] += 1
        if max_pack is not None:
            gap = max_pack - len(res["tables"])
            stats["packing_gap_hist"][str(gap)] = stats["packing_gap_hist"].get(str(gap), 0) + 1
    return stats, examples[:3]


# ----------------------------------------------------------------- 3. weekly simulation
def make_population(rng, n=200, f_women=0.30):
    ms = []
    for i in range(n):
        g = "W" if rng.random() < f_women else "M"
        kind = rng.choices(["straight", "same", "both"], [0.90, 0.05, 0.05])[0]
        seeks = {"straight": {"M" if g == "W" else "W"}, "same": {g}, "both": {"W", "M"}}[kind]
        age = rng.randint(22, 31)
        ms.append(member("U%03d" % i, g, seeks, age, max(21, age - rng.randint(2, 4)),
                         age + rng.randint(2, 5), zones=rng.choice([("C",), ("C",), ("C", "E")]),
                         same_ok=rng.random() < 0.5, wait=0))
        ms[-1]["kind"] = kind
    return ms


def p_show_ok(table_ids, pool, attended):
    present = [i for i in table_ids if i in attended]
    return all(sum(reciprocal(pool.m[i], pool.m[j]) for j in present if j != i) >= K_MIN
               for i in present) if present else False


def simulate(seed, weeks=26, participation=0.5, cancel_p=0.10, show_p=0.85, max_tables=50):
    rng = random.Random(seed)
    pop = make_population(rng)
    prior = set()
    seats = {m["id"]: [] for m in pop}
    week_stats = []
    silent_drops = 0
    for w in range(weeks):
        part = [dict(m, slots=frozenset({"SAT"}) if rng.random() < participation else frozenset())
                for m in pop]
        pool = Pool(part, prior=prior)
        ev = dict(id="W%02d" % w, slot="SAT", zone="C")
        res = allocate(pool, ev, max_tables=max_tables, budget=20_000, explain="fast")
        participants = {m["id"] for m in part if not exclusion(m, ev)}
        accounted = set(sum(res["tables"], [])) | set(res["unseated"])
        silent_drops += len(participants - accounted)
        waitlist = list(res["unseated"])
        held, cancelled_tables, ok_after_noshow = [], 0, 0
        for t in res["tables"]:
            leavers = [i for i in t if rng.random() < cancel_p]
            remaining = [i for i in t if i not in leavers]
            outcome = refill_or_cancel(pool, ev, remaining, waitlist) if leavers else dict(
                outcome="UNCHANGED", table=t)
            if outcome["outcome"] == "TABLE_CANCELLED_CREDITS_RESTORED":
                cancelled_tables += 1
                continue
            if outcome.get("added"):
                waitlist.remove(outcome["added"])
            held.append(outcome["table"])
        for t in held:
            attended = {i for i in t if rng.random() < show_p}
            ok_after_noshow += p_show_ok(t, pool, attended)
            for a, b in itertools.combinations(t, 2):
                prior.add(frozenset((a, b)))
            for i in t:
                seats[i].append(w)
        seated_now = set(sum(held, []))
        for m in pop:
            m["wait"] = 0 if m["id"] in seated_now else m["wait"] + 1
        week_stats.append(dict(tables=len(held), cancelled=cancelled_tables,
                               ok_after_noshow=ok_after_noshow,
                               reasons=_count(u["reason"] for u in res["unseated"].values())))
    return pop, seats, week_stats, silent_drops


def _count(it):
    d = {}
    for x in it:
        d[x] = d.get(x, 0) + 1
    return d


def sim_summary(seeds=range(1, 11), **kw):
    per_seed = []
    for s in seeds:
        pop, seats, weeks, silent = simulate(s, **kw)
        by = {}
        for m in pop:
            grp = "%s-%s" % (m["g"], m["kind"])
            by.setdefault(grp, []).append(len(seats[m["id"]]))
        held = sum(w["tables"] for w in weeks)
        reasons = {}
        for w in weeks:
            for k, v in w["reasons"].items():
                reasons[k] = reasons.get(k, 0) + v
        per_seed.append(dict(
            seed=s, tables_held=held, tables_cancelled=sum(w["cancelled"] for w in weeks),
            share_tables_ok_after_noshows=round(sum(w["ok_after_noshow"] for w in weeks) / max(1, held), 3),
            silent_drops=silent,
            seats_per_member_26w={g: round(statistics.mean(v), 2) for g, v in sorted(by.items())},
            members_by_group={g: len(v) for g, v in sorted(by.items())},
            never_seated_by_group={g: sum(1 for x in v if x == 0) for g, v in sorted(by.items())},
            unseated_reason_counts=reasons))
    agg = {}
    for key in ("tables_held", "tables_cancelled", "share_tables_ok_after_noshows", "silent_drops"):
        vals = [p[key] for p in per_seed]
        agg[key] = dict(mean=round(statistics.mean(vals), 3), min=min(vals), max=max(vals))
    groups = sorted({g for p in per_seed for g in p["seats_per_member_26w"]})
    agg["mean_weeks_between_seats"] = {}
    for g in groups:
        vals = [p["seats_per_member_26w"].get(g) for p in per_seed if g in p["seats_per_member_26w"]]
        m = statistics.mean(vals)
        agg["mean_weeks_between_seats"][g] = dict(seats_per_26w=round(m, 2),
                                                  weeks_per_seat=round(26 / m, 1) if m else None)
    return dict(per_seed=per_seed, aggregate=agg)


def main():
    t0 = time.time()
    fx = fixtures()
    rc, ex = random_check()
    sim = sim_summary()
    result = dict(
        rules=dict(K_MIN=K_MIN, MIN_SIZE=MIN_SIZE, CAP=CAP, ADULT=ADULT, shapes=SHAPES),
        fixtures=fx, fixtures_passed="%d/%d" % (sum(f["passed"] for f in fx), len(fx)),
        random_vs_exhaustive=rc, random_examples=ex,
        simulation=dict(assumptions=dict(members=200, women_share=0.30, weekly_participation=0.5,
                                         cancel_before_reveal=0.10, show_up=0.85, weeks=26, seeds=10,
                                         orientation_mix="90% straight, 5% same-gender, 5% both",
                                         same_gender_opt_in=0.5),
                        **sim),
        theory=dict(long_side_weekly_seat_share=round(0.3 * 0.5 / 0.7, 3),
                    long_side_weeks_between_seats=round(0.7 / (0.3 * 0.5), 2),
                    p_all_six_attend=round(0.85 ** 6, 3),
                    p_3x3_table_ok_after_independent_noshows=round(
                        (3 * 0.85 ** 2 * 0.15 + 0.85 ** 3) ** 2, 3)),
        runtime_seconds=round(time.time() - t0, 1))
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("fixtures passed:", result["fixtures_passed"])
    for f in fx:
        print(" ", "PASS" if f["passed"] else "FAIL", f["name"])
    print("random vs exhaustive:", json.dumps(rc))
    print("simulation aggregate:", json.dumps(sim["aggregate"], indent=1))
    print("theory:", result["theory"], "runtime_s:", result["runtime_seconds"])


if __name__ == "__main__":
    main()
