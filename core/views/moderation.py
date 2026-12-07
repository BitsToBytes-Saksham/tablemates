from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_POST, require_safe

from core import policy
from core.forms import ReportForm
from core.models import AuditLog, Report
from core.services import safety
from core.services.sandbox import sandbox_required
from core.views.member import home_context


@require_POST
@sandbox_required
def block(request, key):
    safety.block_member(request.sandbox, request.member, key)
    return redirect("app-home")


@require_http_methods(["GET", "POST"])
@sandbox_required
def report(request):
    initial = {"subject": request.GET.get("subject", ""), "context": request.GET.get("context", "line"),
               "message": request.GET.get("message", "")}
    form = ReportForm(request.POST if request.method == "POST" else None, initial=initial)
    error, saved = "", False
    if request.method == "GET":
        safety.related_subject(request.sandbox, request.member, initial["subject"])
    elif form.is_valid():
        values = form.cleaned_data
        try:
            safety.submit_report(request.sandbox, request.member, values["subject"], values["category"],
                                 values["context"], values["note"], values["message"])
            saved = True
        except ValueError as problem:
            error = str(problem)
    context = home_context(request, error)
    context.update(form=form, report_saved=saved, review_copy=policy.SAFETY_REVIEW_COPY)
    return render(request, "app/report.html", context, status=400 if error or (request.method == "POST" and not form.is_valid()) else 200)


@require_POST
@sandbox_required
def appeal(request):
    try:
        safety.appeal(request.sandbox, request.member, request.POST.get("appeal", ""))
    except ValueError as problem:
        return render(request, "app/home.html", home_context(request, str(problem)), status=400)
    context = home_context(request)
    context["appeal_saved"] = True
    return render(request, "app/home.html", context)


@require_safe
@sandbox_required
def queue(request):
    if request.member.kind != "moderator":
        raise Http404
    context = home_context(request)
    context.update(reports=Report.objects.filter(sandbox=request.sandbox).select_related("reporter", "subject", "message").order_by("severity", "created_at", "id"),
                   audit=AuditLog.objects.filter(sandbox=request.sandbox).select_related("actor").order_by("-created_at", "-id"))
    return render(request, "app/moderation.html", context)


@require_POST
@sandbox_required
def decision(request, report_id, action):
    safety.decide(request.sandbox, request.member, report_id, action)
    return redirect("moderation")
