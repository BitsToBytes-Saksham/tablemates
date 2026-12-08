import logging
from datetime import timedelta
from io import StringIO
from types import SimpleNamespace
from unittest.mock import patch

from django.core.management import call_command, CommandError
from django.test import TestCase, SimpleTestCase
from django.utils import timezone

from core.logging import PrivacyFormatter
from core.models import Sandbox, Member, Event, Booking, Report, Message
from core.services.sandbox import create_sandbox


class SelfCheckTests(TestCase):
    def test_selfcheck_passes_without_touching_other_or_expired_worlds(self):
        existing = create_sandbox("vikram")
        Sandbox.objects.filter(pk=existing.pk).update(last_seen_at=timezone.now()-timedelta(days=10))
        models = (Sandbox, Member, Event, Booking, Report, Message)
        before = [model.objects.count() for model in models]
        out = StringIO()
        call_command("demo_selfcheck", stdout=out)
        self.assertIn("PASS:", out.getvalue())
        self.assertEqual([model.objects.count() for model in models], before)
        self.assertTrue(Sandbox.objects.filter(pk=existing.pk).exists())

    def test_selfcheck_cleans_up_on_failure_without_printing_exception_values(self):
        before = Sandbox.objects.count()
        with patch("core.management.commands.demo_selfcheck.booking.confirm_credit", side_effect=RuntimeError("SECRET-EXCEPTION-VALUE")):
            with self.assertRaises(CommandError) as raised:
                call_command("demo_selfcheck", stdout=StringIO())
        self.assertIn("FAIL at seat and credit: RuntimeError", str(raised.exception))
        self.assertNotIn("SECRET-EXCEPTION-VALUE", str(raised.exception))
        self.assertEqual(Sandbox.objects.count(), before)


class LoggingPrivacyTests(SimpleTestCase):
    def test_error_formatter_omits_bodies_tokens_urls_and_exception_text(self):
        record = logging.LogRecord("django.request", logging.ERROR, "", 0,
                                  "password=PRIVATE-PASSWORD body=PRIVATE-BODY", (),
                                  (ValueError, ValueError("PRIVATE-ERROR"), None))
        record.status_code = 500
        record.request = SimpleNamespace(method="POST", resolver_match=SimpleNamespace(url_name="report"),
                                         POST={"note":"PRIVATE-NOTE"}, META={"HTTP_COOKIE":"PRIVATE-SESSION"})
        result = PrivacyFormatter().format(record)
        self.assertEqual(result, "ERROR status=500 method=POST route=report error=ValueError")
        self.assertNotIn("PRIVATE", result)

    def test_security_warning_without_exception_is_safe(self):
        record = logging.LogRecord("django.security.csrf", logging.WARNING, "", 0, "PRIVATE-DETAIL", (), None)
        self.assertEqual(PrivacyFormatter().format(record), "WARNING status=0 method=OTHER route=unresolved error=none")
