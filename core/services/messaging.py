from django.db import transaction
from django.db.models import Q
from django.http import Http404

from core import policy
from core.models import Match, Member, Message
from core.ratelimit import allow_action
from core.services.picks import blocked_ids
from core.services.sandbox import own_object


def owned_match(sandbox, member, match_id, lock=False):
    """Restrict a conversation to one of its two participants in the same sandbox."""
    if member.sandbox_id != sandbox.pk:
        raise Http404
    matches = Match.objects.select_for_update() if lock else Match.objects.all()
    matches = matches.filter(Q(member_a=member) | Q(member_b=member)).select_related("member_a", "member_b")
    return own_object(matches, sandbox, pk=match_id)


def counterpart(match, member):
    """Return the already-authorized conversation's other participant."""
    return match.member_b if match.member_a_id == member.pk else match.member_a


def is_open(sandbox, member, match):
    """Treat blocks as closed even before the moderation/block action updates the match row."""
    return match.ended_at is None and counterpart(match, member).pk not in blocked_ids(sandbox, member)


@transaction.atomic
def send_message(sandbox, member, match_id, body):
    """Send trimmed bounded plain text only on an active, unblocked mutual connection."""
    match = owned_match(sandbox, member, match_id, lock=True)
    if not is_open(sandbox, member, match):
        raise ValueError("This connection has ended.")
    if Member.objects.filter(sandbox=sandbox, pk=member.pk, restricted=True).exists():
        raise ValueError("Your account is under review. Messaging is paused.")
    body = body.strip()
    if not 1 <= len(body) <= policy.MESSAGE_MAX_CHARS:
        raise ValueError(f"Write between 1 and {policy.MESSAGE_MAX_CHARS} characters.")
    if not allow_action("messages_per_member_minute", member.pk):
        raise ValueError("Too many messages. Please wait a minute.")
    return Message.objects.create(sandbox=sandbox, match=match, sender=member, body=body, created_at=sandbox.now())


@transaction.atomic
def end_match(sandbox, member, match_id, reason="unmatch"):
    """End a connection once and hide its messages for both participants permanently."""
    match = owned_match(sandbox, member, match_id, lock=True)
    if match.ended_at is None:
        match.ended_at, match.ended_reason = sandbox.now(), reason
        match.save(update_fields=["ended_at", "ended_reason"])
    Message.objects.filter(sandbox=sandbox, match=match).update(hidden=True)
