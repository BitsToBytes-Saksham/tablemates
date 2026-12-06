from django.core.management.base import BaseCommand

from core.services.sandbox import purge_idle


class Command(BaseCommand):
    help = "Delete up to 100 sandboxes unused for the policy expiry period."

    def handle(self, *args, **options):
        self.stdout.write(f"Deleted {purge_idle()} expired sandboxes.")
