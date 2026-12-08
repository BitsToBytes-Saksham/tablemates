from django.conf import settings
from django.db import DatabaseError, connection
from django.http import JsonResponse
from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

PUBLIC_PAGES = {
    "how-it-works": ("How it works", "The table timeline, fair queue, private choices and cancellation rules."),
    "safety": ("Safety centre", "Blocking, reporting, human review, appeals and meeting safely."),
    "privacy": ("Privacy notice", "What this fictional demo stores and how to delete your sandbox."),
    "terms": ("Demo terms and guidelines", "Synthetic-only terms, community expectations and seat policies."),
    "about": ("Why Tablemates", "The product thesis, proposed business model and untested launch hypotheses."),
    "guide": ("Evaluate the demo", "A short walkthrough from a private sandbox to a mutual match and message."),
    "credits": ("Credits and AI use", "The third-party components and AI assistance used in this project."),
}


@require_safe
def home(request):
    return render(request, "public/home.html")


@require_safe
def information(request, page_name):
    if page_name not in PUBLIC_PAGES:
        raise Http404
    heading, description = PUBLIC_PAGES[page_name]
    return render(request, f"public/{page_name}.html", {"heading": heading,
                  "page_title": f"{heading} · Tablemates", "meta_description": description})


@require_safe
def healthz(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            database_ok = cursor.fetchone() == (1,)
    except DatabaseError:
        database_ok = False
    response = JsonResponse(
        {"ok": database_ok, "db": database_ok, "version": settings.VERSION},
        status=200 if database_ok else 503,
    )
    response["Cache-Control"] = "no-store"
    return response


def not_found(request, exception):
    return render(request, "errors/404.html", status=404)


def server_error(request):
    return render(request, "errors/500.html", status=500)
