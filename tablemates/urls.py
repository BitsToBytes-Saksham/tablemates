from django.urls import path

from core.views import demo, member, moderation, public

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
    path("app/bookings/<uuid:booking_id>/confirm-credit", member.confirm_credit, name="confirm-credit"),
    path("app/bookings/<uuid:booking_id>/checkout", member.checkout, name="checkout"),
    path("app/bookings/<uuid:booking_id>/cancel", member.cancel_booking, name="cancel-booking"),
    path("app/demo/venue-cancel", member.venue_cancel, name="venue-cancel"),
    path("app/events/<uuid:event_id>/table", member.table, name="table"),
    path("app/events/<uuid:event_id>/checkin", member.checkin, name="checkin"),
    path("app/events/<uuid:event_id>/picks", member.picks, name="picks"),
    path("app/matches/<uuid:match_id>", member.conversation, name="conversation"),
    path("app/matches/<uuid:match_id>/unmatch", member.unmatch, name="unmatch"),
    path("app/members/<slug:key>/block", moderation.block, name="block"),
    path("app/report", moderation.report, name="report"),
    path("app/appeal", moderation.appeal, name="appeal"),
    path("app/moderation", moderation.queue, name="moderation"),
    path("app/moderation/<uuid:report_id>/<slug:action>", moderation.decision, name="moderation-decision"),
]
urlpatterns += [path(slug, public.information, {"page_name": slug}, name=slug) for slug in public.PUBLIC_PAGES]

handler404 = "core.views.public.not_found"
handler500 = "core.views.public.server_error"
