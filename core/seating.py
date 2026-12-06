"""Pure one-table port of the E1 allocator; no Django or payment dependencies."""

import hashlib
from dataclasses import dataclass, field
from itertools import combinations

from core import policy

CAPACITY_REASON = "CAPACITY_COMPATIBLE_MEMBERS_SEATED_BY_LONGER_WAIT"


@dataclass(frozen=True)
class Candidate:
    id: str
    gender: str
    seeks: frozenset[str]
    age: int
    age_min: int
    age_max: int
    wait: int = 0
    active: bool = True
    restricted: bool = False
    requested: bool = True
    same_gender_ok: bool = False


@dataclass(frozen=True)
class Table:
    id: str
    capacity: int = policy.SEATS_MAX


@dataclass
class Pool:
    members: dict[str, Candidate]
    blocks: set[frozenset[str]] = field(default_factory=set)
    prior: set[frozenset[str]] = field(default_factory=set)

    def conflict(self, a, b):
        pair = frozenset((a, b))
        return pair in self.blocks or pair in self.prior


def reciprocal(a, b):
    """Check gender and age preferences in both directions."""
    return (b.gender in a.seeks and a.gender in b.seeks
            and a.age_min <= b.age <= a.age_max and b.age_min <= a.age <= b.age_max)


def exclusion(member, event):
    """Return the first H1 exclusion, or None when eligible."""
    if not member.active:
        return "INACTIVE"
    if member.restricted:
        return "RESTRICTED"
    if member.age < policy.ADULT_AGE:
        return "UNDER_18"
    if not member.requested:
        return "NOT_REQUESTED"
    return None


def violations(pool, event, ids, k=policy.MIN_RECIPROCAL):
    """List every H1–H4 violation; an empty result means the table is valid."""
    problems = []
    if not policy.SEATS_MIN <= len(ids) <= min(event.capacity, policy.SEATS_MAX):
        problems.append("size")
    if len(set(ids)) != len(ids):
        problems.append("duplicate member")
    members = [pool.members[key] for key in ids]
    problems.extend(exclusion(member, event) for member in members if exclusion(member, event))
    for a, b in combinations(ids, 2):
        if pool.conflict(a, b):
            problems.append("blocked or prior pair")
    for member in members:
        if sum(reciprocal(member, other) for other in members if other.id != member.id) < k:
            problems.append("too few reciprocal candidates")
    if len({member.gender for member in members}) == 1 and not all(member.same_gender_ok for member in members):
        problems.append("single-gender table without unanimous opt-in")
    return problems


class SearchLimit(Exception):
    pass


def find_table(pool, event, head, candidates, size, k, budget):
    """Search depth-first in queue order, retaining E1's reciprocal-count pruning."""
    ids = [head] + candidates
    reciprocal_ids = {a: {b for b in ids if a != b and reciprocal(pool.members[a], pool.members[b])
                          and not pool.conflict(a, b)} for a in ids}
    candidates = [key for key in candidates if not pool.conflict(head, key)]
    chosen, nodes = [head], 0

    def promising(start):
        rest, needed = set(candidates[start:]), size - len(chosen)
        return all(sum(other in reciprocal_ids[key] for other in chosen)
                   + min(needed, len(reciprocal_ids[key] & rest)) >= k for key in chosen)

    def search(start):
        nonlocal nodes
        nodes += 1
        if nodes > budget:
            raise SearchLimit
        if len(chosen) == size:
            return list(chosen) if not violations(pool, event, chosen, k) else None
        if not promising(start):
            return None
        for index in range(start, len(candidates) - (size - len(chosen)) + 1):
            candidate = candidates[index]
            if any(pool.conflict(candidate, key) for key in chosen):
                continue
            chosen.append(candidate)
            result = search(index + 1)
            chosen.pop()
            if result:
                return result
        return None

    return search(0)


def queue_order(pool, event, ids):
    """Longest wait first, then the approved stable event/member hash."""
    return sorted(ids, key=lambda key: (-pool.members[key].wait,
                  hashlib.sha256(f"{event.id}:{key}".encode()).hexdigest()))


def table_for(pool, event, head, candidates, budget):
    """Prefer a balanced six, then the remaining approved shapes."""
    for size, minimum in policy.SEATING_SHAPES:
        if size <= event.capacity:
            table = find_table(pool, event, head, candidates, size, minimum, budget)
            if table:
                return table
    return None


def allocate(pool, event, budget=policy.SEATING_SEARCH_BUDGET, explain="full"):
    """Choose one table and explain every other request using the entire pool."""
    if explain != "full":
        raise ValueError("The demo always uses full explanations.")
    excluded = {key: reason for key, member in pool.members.items() if (reason := exclusion(member, event))}
    queue = queue_order(pool, event, [key for key in pool.members if key not in excluded])
    table, limited = [], set()
    for head in queue:
        try:
            table = table_for(pool, event, head, [key for key in queue if key != head], budget) or []
        except SearchLimit:
            limited.add(head)
        if table:
            break
    unseated, position = {}, 0
    for key in queue:
        if key in table:
            continue
        compatible = [other for other in queue if other != key and reciprocal(pool.members[key], pool.members[other])
                      and not pool.conflict(key, other)]
        if len(compatible) < policy.MIN_RECIPROCAL:
            reason = "NO_COMPATIBLE_MEMBERS_IN_POOL"
        else:
            try:
                exists = table_for(pool, event, key, [other for other in queue if other != key], budget) is not None
            except SearchLimit:
                exists = None
            reason = ("UNDETERMINED_SEARCH_LIMIT" if exists is None or key in limited else
                      CAPACITY_REASON if exists else "NO_VALID_TABLE_UNDER_CONSTRAINTS")
        if reason == CAPACITY_REASON:
            position += 1
        unseated[key] = {"reason": reason, "queue_position": position if reason == CAPACITY_REASON else None,
                         "compatible_in_pool": len(compatible)}
    return {"tables": [table] if table else [], "unseated": unseated, "excluded": excluded}


def refill_or_cancel(pool, event, remaining, waitlist):
    """Try each replacement in queue order, then keep a valid smaller table or cancel."""
    for key in queue_order(pool, event, waitlist):
        proposed = remaining + [key]
        if not exclusion(pool.members[key], event) and not violations(pool, event, proposed):
            return {"outcome": "REFILLED", "table": proposed, "added": key}
    if not violations(pool, event, remaining):
        return {"outcome": "KEPT_SMALLER", "table": remaining}
    return {"outcome": "TABLE_CANCELLED_CREDITS_RESTORED", "table": [], "members_keep_queue_priority": remaining}
