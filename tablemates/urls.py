from django.urls import path

from core.views import public

urlpatterns = [
    path("", public.home, name="home"),
    path("healthz", public.healthz, name="healthz"),
]

handler404 = "core.views.public.not_found"
handler500 = "core.views.public.server_error"
