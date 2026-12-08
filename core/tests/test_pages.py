import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.db import OperationalError
from django.http import HttpResponse
from django.test import Client, SimpleTestCase, TestCase, override_settings
from django.urls import path

from core.middleware import CSP
from tablemates.settings import load_env_files
from tablemates.urls import urlpatterns as public_patterns


def crash(request):
    raise RuntimeError("private-error-detail")


def accept_post(request):
    return HttpResponse("accepted")


urlpatterns = public_patterns + [path("test-crash", crash), path("test-post", accept_post)]
handler404 = "core.views.public.not_found"
handler500 = "core.views.public.server_error"


@override_settings(DEBUG=False, SECURE_SSL_REDIRECT=False, ALLOWED_HOSTS=["testserver"])
class PageTests(TestCase):
    def test_every_public_page_has_metadata_footer_and_no_external_assets(self):
        for route in ("/", "/how-it-works", "/safety", "/privacy", "/terms", "/about", "/guide", "/credits", "/login"):
            with self.subTest(route=route):
                response = self.client.get(route)
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'lang="en"')
                self.assertContains(response, 'name="description"')
                self.assertContains(response, 'property="og:title"')
                self.assertContains(response, 'property="og:description"')
                self.assertNotContains(response, 'property="og:image"')
                self.assertContains(response, "It is not an eLitmus service.")
                self.assertContains(response, "All people, venues and payments in this demo are fictional.")
                self.assertNotRegex(response.content.decode(), r'(?:src|href)="https?://[^\"]+\.(?:js|css|woff|png|jpg)')

    def test_notice_precedes_entry_and_logins_are_not_collapsed(self):
        response = self.client.get("/")
        html = response.content.decode()
        self.assertLess(html.index("This is a synthetic demo."), html.index('action="/demo/start/priya"'))
        self.assertNotIn("<details", html)
        for text in ("early-career professionals", "Bengaluru", "No swiping", "A fair, explained queue", "tablemates-moderator"):
            self.assertIn(text, html)

    def test_safety_and_privacy_copy_is_honest(self):
        safety = self.client.get("/safety")
        self.assertContains(safety, "112")
        self.assertContains(safety, "target at launch: within 24 hours")
        self.assertNotContains(safety, "24/7")
        self.assertContains(safety, "A count of reports alone never restricts anyone.")
        privacy = self.client.get("/privacy")
        for text in ("Delete this sandbox", "Vercel", "Neon", "essential session and CSRF cookies", "physical cleanup may occur on a later visit"):
            self.assertContains(privacy, text)

    def test_guide_and_credits_cover_the_required_flow_and_inventory(self):
        guide = self.client.get("/guide")
        for text in ("Try as Priya", "Confirm with free credit", "4821", "See again: Arjun", "Meera", "Vikram"):
            self.assertContains(guide, text)
        credits = self.client.get("/credits")
        for text in ("Django", "WhiteNoise", "dj-database-url", "psycopg", "OpenAI Codex", "Saksham"):
            self.assertContains(credits, text)

    def test_landing_has_notice_and_working_demo_entry(self):
        response = self.client.get("/")
        self.assertContains(response, "Meet first.")
        self.assertContains(response, "This is a synthetic demo.")
        self.assertContains(response, "Please don't enter real personal information.")
        for persona in ("priya", "arjun", "vikram", "moderator"):
            self.assertContains(response, f"{persona}.demo")
            self.assertContains(response, f"tablemates-{persona}")
        self.assertContains(response, 'action="/demo/start/priya"')
        self.assertContains(response, 'action="/demo/start/vikram"')
        self.assertContains(response, "Try as Priya")
        self.assertContains(response, "Try as Vikram")
        self.assertContains(response, 'href="/static/core/app.css"')
        self.assertContains(response, 'href="#main"')

    @override_settings(VERSION="CP1-test")
    def test_health_checks_database_and_reports_version(self):
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"ok": True, "db": True, "version": "CP1-test"})
        self.assertEqual(response["Cache-Control"], "no-store")

    def test_database_failure_is_unhealthy_without_disclosing_details(self):
        with patch("core.views.public.connection.cursor", side_effect=OperationalError("private-db-detail")):
            response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 503)
        self.assertFalse(response.json()["db"])
        self.assertFalse(response.json()["ok"])
        self.assertNotContains(response, "private-db-detail", status_code=503)

    def test_security_headers_on_pages_health_and_errors(self):
        for route in ("/", "/healthz", "/missing", "/admin/"):
            with self.subTest(route=route):
                response = self.client.get(route, secure=True)
                self.assertEqual(response["Content-Security-Policy"], CSP)
                self.assertEqual(response["X-Frame-Options"], "DENY")
                self.assertEqual(response["X-Content-Type-Options"], "nosniff")
                self.assertEqual(response["Referrer-Policy"], "same-origin")

    def test_custom_not_found_and_no_admin(self):
        for route in ("/missing", "/admin/"):
            response = self.client.get(route)
            self.assertContains(response, "That page isn't here.", status_code=404)
            self.assertTemplateUsed(response, "errors/404.html")

    @override_settings(ROOT_URLCONF=__name__)
    def test_server_error_uses_safe_template(self):
        response = Client(raise_request_exception=False).get("/test-crash")
        self.assertContains(response, "Something went wrong.", status_code=500)
        self.assertNotContains(response, "private-error-detail", status_code=500)
        self.assertEqual(response["Content-Security-Policy"], CSP)

    @override_settings(ROOT_URLCONF=__name__)
    def test_post_without_csrf_is_refused(self):
        response = Client(enforce_csrf_checks=True).post("/test-post", {})
        self.assertEqual(response.status_code, 403)

    def test_public_routes_reject_mutation_methods(self):
        for route in ("/", "/healthz"):
            self.assertEqual(self.client.post(route).status_code, 405)

    @override_settings(MAINTENANCE_MODE=True)
    def test_maintenance_blocks_only_demo_paths(self):
        for route in ("/login", "/login/", "/demo/start/priya", "/app", "/app/", "/app/demo/reset"):
            for method in (self.client.get, self.client.post):
                with self.subTest(route=route, method=method.__name__):
                    response = method(route)
                    self.assertContains(response, "The demo is taking a break.", status_code=503)
                    self.assertEqual(response["Cache-Control"], "no-store")
                    self.assertEqual(response["Content-Security-Policy"], CSP)
                    self.assertEqual(response["X-Frame-Options"], "DENY")
        for route in ("/", "/healthz"):
            self.assertEqual(self.client.get(route).status_code, 200)
        for route in ("/application", "/demography", "/login-help"):
            self.assertEqual(self.client.get(route).status_code, 404)

    def test_maintenance_off_allows_login(self):
        response = self.client.get("/login")
        self.assertContains(response, "Start my private demo")
        self.assertContains(response, "This is a synthetic demo.")

    @override_settings(SECURE_SSL_REDIRECT=True, SECURE_HSTS_SECONDS=3600)
    def test_https_redirect_and_trusted_proxy(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 301)
        self.assertEqual(response["Location"], "https://testserver/")
        response = self.client.get("/", HTTP_X_FORWARDED_PROTO="https")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Strict-Transport-Security"], "max-age=3600")

    def test_templates_do_not_use_inline_scripts_or_styles(self):
        for template in (settings.BASE_DIR / "core" / "templates").rglob("*.html"):
            with self.subTest(template=template.name):
                source = template.read_text(encoding="utf-8")
                self.assertNotRegex(source, r"(?is)<script\b(?![^>]*\bsrc\s*=)")
                self.assertNotRegex(source, r"(?i)\bstyle\s*=")
                self.assertNotRegex(source, r"(?i)<style\b")


class EnvironmentTests(SimpleTestCase):
    def test_env_local_overrides_file_but_not_process(self):
        with TemporaryDirectory() as directory, patch.dict(os.environ, {"EXISTING": "process"}, clear=True):
            root = Path(directory)
            (root / ".env").write_text('# ignored\nBASE=value\nEXISTING=file\nSHARED=base\n', encoding="utf-8")
            (root / ".env.local").write_text('SHARED="local=with#literal"\nEXISTING=local\nEMPTY=\n', encoding="utf-8")
            load_env_files(root)
            self.assertEqual(os.environ["BASE"], "value")
            self.assertEqual(os.environ["EXISTING"], "process")
            self.assertEqual(os.environ["SHARED"], "local=with#literal")
            self.assertEqual(os.environ["EMPTY"], "")

    def test_missing_files_are_optional(self):
        with TemporaryDirectory() as directory, patch.dict(os.environ, {}, clear=True):
            load_env_files(Path(directory))
            self.assertEqual(dict(os.environ), {})

    def test_malformed_entry_does_not_disclose_value(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".env").write_text("invalid entry containing private value", encoding="utf-8")
            with self.assertRaisesMessage(ImproperlyConfigured, "Invalid environment entry in .env"):
                load_env_files(root)
