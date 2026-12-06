from django.urls import path

from core.views import demo, member, public

urlpatterns = [
    path("", public.home, name="home"),
    path("healthz", public.healthz, name="healthz"),
    path("login", demo.login, name="login"),
    path("logout", demo.logout, name="logout"),
    path("demo/start/<slug:persona>", demo.start, name="demo-start"),
    path("app/", member.home, name="app-home"),
    path("app/events/<uuid:event_id>/request", member.request_seat, name="request-seat"),
    path("app/persona/<slug:key>", demo.switch_persona, name="switch-persona"),
    path("app/demo/skip", demo.skip, name="demo-skip"),
    path("app/demo/reset", demo.reset, name="demo-reset"),
    path("app/demo/delete", demo.delete, name="demo-delete"),
]

handler404 = "core.views.public.not_found"
handler500 = "core.views.public.server_error"
