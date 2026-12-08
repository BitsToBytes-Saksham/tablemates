from django.core.management.base import BaseCommand, CommandError

from core import clock, policy
from core.models import AuditLog, Booking, Event, Match, Member, Message, Pick, Refund, Sandbox, SeatRequest
from core.services import booking, messaging, picks, safety
from core.services.sandbox import create_sandbox, set_seat_request


class Command(BaseCommand):
    help = "Run the fictional Priya flow on a new temporary sandbox and remove only that sandbox."

    def handle(self, *args, **options):
        world, failure, stage = None, None, "create"
        try:
            world = create_sandbox("priya", purge=False)
            priya = Member.objects.get(sandbox=world, key="priya")
            arjun = Member.objects.get(sandbox=world, key="arjun")
            first, second = Event.objects.filter(sandbox=world)
            stage = "seat and credit"
            set_seat_request(world, priya, first.pk, "request")
            clock.skip_ahead(world)
            held = Booking.objects.get(sandbox=world, event=first, member=priya, state="held")
            booking.confirm_credit(world, priya, held.pk)
            priya.refresh_from_db()
            if priya.free_credits != 0:
                raise AssertionError
            stage = "reveal and attendance"
            clock.skip_ahead(world)
            picks.participant_event(world, priya, first.pk, "reveal")
            if Booking.objects.filter(sandbox=world, event=first, state="confirmed").count() != policy.SEATS_MAX:
                raise AssertionError
            clock.skip_ahead(world)
            picks.check_in(world, priya, first.pk, policy.HOST_CODE_DEMO)
            stage = "private picks and mutual result"
            clock.skip_ahead(world)
            picks.set_picks(world, priya, first.pk, [arjun.pk])
            clock.skip_ahead(world)
            match = Match.objects.get(sandbox=world, member_a_id=min(priya.pk, arjun.pk), member_b_id=max(priya.pk, arjun.pk))
            if Pick.objects.filter(sandbox=world, event=first).exists():
                raise AssertionError
            stage = "message and queue"
            messaging.send_message(world, priya, match.pk, "Fictional self-check message.")
            if SeatRequest.objects.get(sandbox=world, event=first, member__key="vikram").queue_position != 2:
                raise AssertionError
            stage = "second table payment and restore"
            set_seat_request(world, priya, second.pk, "request")
            clock.skip_ahead(world)
            paid_seat = Booking.objects.get(sandbox=world, event=second, member=priya, state="held")
            payment = booking.start_checkout(world, priya, paid_seat.pk)
            booking.settle_checkout(world, priya, paid_seat.pk, payment.pk, "success")
            booking.cancel_event(world, second.pk)
            if Refund.objects.filter(sandbox=world, payment=payment).count() != 1:
                raise AssertionError
            stage = "report appeal and moderation"
            report = safety.submit_report(world, priya, "arjun", "impersonation", "conduct", "Fictional self-check report.")
            safety.appeal(world, arjun, "Fictional self-check appeal.")
            moderator = Member.objects.get(sandbox=world, kind="moderator")
            safety.decide(world, moderator, report.pk, "lift")
            arjun.refresh_from_db()
            if arjun.restricted or not AuditLog.objects.filter(sandbox=world, target_id=report.pk, action="lift").exists():
                raise AssertionError
            if Message.objects.filter(sandbox=world, match=match, hidden=False).exists():
                raise AssertionError
        except Exception as error:
            failure = f"FAIL at {stage}: {type(error).__name__}"
        finally:
            if world is not None:
                try:
                    Sandbox.objects.filter(pk=world.pk).delete()
                except Exception as error:
                    failure = f"FAIL at temporary-sandbox cleanup: {type(error).__name__}"
        if failure:
            raise CommandError(failure) from None
        self.stdout.write("PASS: Priya flow, payment and safety checks; temporary sandbox removed.")
