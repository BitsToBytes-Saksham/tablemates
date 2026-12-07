import secrets
import uuid

from django.db import models
from django.utils import timezone

from core import policy


def sandbox_label():
    return secrets.token_hex(3).upper()


class Sandbox(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(default=timezone.now)
    last_seen_at = models.DateTimeField(default=timezone.now, db_index=True)
    clock_offset_seconds = models.PositiveIntegerField(default=0)
    lead_persona = models.CharField(max_length=20)
    label = models.CharField(max_length=6, default=sandbox_label)

    def now(self):
        from core.clock import now

        return now(self)


class Member(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    key = models.SlugField(max_length=24)
    first_name = models.CharField(max_length=40)
    gender = models.CharField(max_length=1, blank=True)
    seeks = models.CharField(max_length=5, blank=True)
    age = models.PositiveSmallIntegerField(null=True, blank=True)
    age_min = models.PositiveSmallIntegerField(null=True, blank=True)
    age_max = models.PositiveSmallIntegerField(null=True, blank=True)
    area = models.CharField(max_length=80, blank=True)
    line = models.CharField(max_length=policy.PROFILE_LINE_MAX_CHARS, blank=True)
    intent = models.CharField(max_length=40, blank=True)
    kind = models.CharField(max_length=12, choices=[(v, v) for v in ("persona", "synthetic", "moderator")])
    driven = models.BooleanField(default=False)
    same_gender_ok = models.BooleanField(default=False)
    joined_at = models.DateTimeField()
    last_seated_at = models.DateTimeField(null=True, blank=True)
    free_credits = models.IntegerField(default=0)
    restricted = models.BooleanField(default=False)
    line_hidden = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["sandbox", "key"], name="member_key_per_sandbox"),
            models.CheckConstraint(condition=models.Q(free_credits__gte=0), name="member_nonnegative_credits"),
        ]

    def wait_weeks(self, at):
        return max(0, (at - (self.last_seated_at or self.joined_at)).days // 7)


class Event(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    title = models.CharField(max_length=80)
    venue_name = models.CharField(max_length=120)
    venue_address = models.CharField(max_length=240)
    area = models.CharField(max_length=80)
    language = models.CharField(max_length=40, default="English")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    capacity = models.PositiveSmallIntegerField(default=policy.SEATS_MAX)
    price_paise = models.PositiveIntegerField(default=policy.PRICE_PAISE)
    status = models.CharField(max_length=12, default="scheduled", choices=[("scheduled", "scheduled"), ("cancelled", "cancelled")])
    seating_done = models.BooleanField(default=False)
    reveal_done = models.BooleanField(default=False)
    checkin_done = models.BooleanField(default=False)
    picks_scripted_done = models.BooleanField(default=False)
    results_done = models.BooleanField(default=False)

    class Meta:
        ordering = ["starts_at", "id"]

    @property
    def seating_at(self):
        return self.starts_at - policy.SEATING_BEFORE

    @property
    def reveal_at(self):
        return self.starts_at - policy.REVEAL_BEFORE

    @property
    def results_at(self):
        return self.ends_at + policy.PICK_WINDOW_AFTER_END


class SeatRequest(models.Model):
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    created_at = models.DateTimeField()
    status = models.CharField(max_length=12, default="requested", choices=[(v, v) for v in ("requested", "seated", "waitlisted", "withdrawn")])
    reason_code = models.CharField(max_length=80, blank=True)
    queue_position = models.PositiveSmallIntegerField(null=True, blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["event", "member"], name="one_request_per_event_member")]


class Booking(models.Model):
    ACTIVE = ("held", "confirmed")
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    state = models.CharField(max_length=24, default="held", choices=[(v, v) for v in (
        "held", "confirmed", "released", "expired", "cancelled", "cancelled_late", "cancelled_by_platform")])
    hold_expires_at = models.DateTimeField()
    pay_mode = models.CharField(max_length=12, null=True, blank=True, choices=[(v, v) for v in ("free_credit", "paid", "auto")])
    payment = models.ForeignKey("Payment", on_delete=models.SET_NULL, null=True, blank=True, related_name="+")
    checked_in = models.BooleanField(default=False)
    created_at = models.DateTimeField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=["event", "member"], condition=models.Q(state__in=["held", "confirmed"]), name="one_active_booking")]


class Payment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="payments")
    amount_paise = models.PositiveIntegerField(default=policy.PRICE_PAISE)
    status = models.CharField(max_length=12, default="pending", choices=[(v, v) for v in ("pending", "succeeded", "failed", "refunded")])
    ever_succeeded = models.BooleanField(default=False)
    created_at = models.DateTimeField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=["booking"], condition=models.Q(status="pending"), name="one_pending_payment_per_booking")]


class Refund(models.Model):
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    payment = models.OneToOneField(Payment, on_delete=models.CASCADE)
    reason = models.CharField(max_length=60)
    created_at = models.DateTimeField()


class CreditLedger(models.Model):
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    delta = models.SmallIntegerField()
    reason = models.CharField(max_length=8, choices=[("consume", "consume"), ("restore", "restore")])
    created_at = models.DateTimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["booking"], condition=models.Q(reason="consume"), name="one_credit_consume"),
            models.UniqueConstraint(fields=["booking"], condition=models.Q(reason="restore"), name="one_credit_restore"),
            models.CheckConstraint(condition=models.Q(reason="consume", delta=-1) | models.Q(reason="restore", delta=1), name="ledger_reason_matches_delta"),
        ]


class Block(models.Model):
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    blocker = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="blocks_made")
    blocked = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="blocks_received")
    created_at = models.DateTimeField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=["blocker", "blocked"], name="one_block_per_direction")]


class PriorPair(models.Model):
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    member_a = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="prior_pairs_a")
    member_b = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="prior_pairs_b")
    event = models.ForeignKey(Event, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["member_a", "member_b", "event"], name="one_prior_pair_per_event"),
            models.CheckConstraint(condition=models.Q(member_a__lt=models.F("member_b")), name="prior_pair_ordered"),
        ]


class Pick(models.Model):
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    picker = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="picks_made")
    picked = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="picks_received")
    created_at = models.DateTimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["event", "picker", "picked"], name="one_pick_per_pair_event"),
            models.CheckConstraint(condition=~models.Q(picker=models.F("picked")), name="cannot_pick_self"),
        ]


class Match(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    member_a = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="matches_a")
    member_b = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="matches_b")
    created_at = models.DateTimeField()
    ended_at = models.DateTimeField(null=True, blank=True)
    ended_reason = models.CharField(max_length=24, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["member_a", "member_b"], name="one_match_per_pair_ever"),
            models.CheckConstraint(condition=models.Q(member_a__lt=models.F("member_b")), name="match_pair_ordered"),
        ]


class Message(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    sender = models.ForeignKey(Member, on_delete=models.CASCADE)
    body = models.TextField(max_length=policy.MESSAGE_MAX_CHARS)
    created_at = models.DateTimeField()
    hidden = models.BooleanField(default=False)

    class Meta:
        ordering = ["created_at", "id"]


class Report(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    reporter = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="reports_made")
    subject = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="reports_received")
    category = models.CharField(max_length=20, choices=list(policy.REPORT_CATEGORIES.items()))
    severity = models.CharField(max_length=6, choices=[("high", "high"), ("normal", "normal")])
    context = models.CharField(max_length=8, choices=[(v, v) for v in ("line", "message", "conduct")])
    message = models.ForeignKey(Message, on_delete=models.SET_NULL, null=True, blank=True)
    note = models.TextField(max_length=policy.REPORT_NOTE_MAX_CHARS, blank=True)
    status = models.CharField(max_length=10, default="open", choices=[(v, v) for v in ("open", "upheld", "lifted", "dismissed")])
    created_at = models.DateTimeField()
    appeal_text = models.TextField(max_length=policy.APPEAL_MAX_CHARS, blank=True)
    appealed_at = models.DateTimeField(null=True, blank=True)
    decided_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=~models.Q(reporter=models.F("subject")), name="cannot_report_self")]


class AuditLog(models.Model):
    sandbox = models.ForeignKey(Sandbox, on_delete=models.CASCADE)
    actor = models.ForeignKey(Member, on_delete=models.CASCADE)
    action = models.CharField(max_length=24)
    target_type = models.CharField(max_length=24)
    target_id = models.UUIDField()
    created_at = models.DateTimeField()
