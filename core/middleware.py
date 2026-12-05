from django.conf import settings
from django.shortcuts import render

CSP = (
    "default-src 'self'; img-src 'self' data:; style-src 'self'; "
    "script-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'self'"
)


class SecurityHeadersMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response["Content-Security-Policy"] = CSP
        return response


class MaintenanceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        protected = any(
            request.path == root or request.path.startswith(root + "/")
            for root in ("/login", "/demo", "/app")
        )
        if settings.MAINTENANCE_MODE and protected:
            response = render(request, "errors/maintenance.html", status=503)
            response["Cache-Control"] = "no-store"
            return response
        return self.get_response(request)
