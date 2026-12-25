from django.conf import settings
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_GET

from .models import Category, Floor, Promotion, Store


def read_version() -> str:
    """The release version: one line in the VERSION file at the repo root."""
    try:
        return (settings.BASE_DIR / "VERSION").read_text(encoding="utf-8").strip()
    except OSError:
        return "unknown"


@require_GET
def home(request):
    """GET /: the public home page (hero, categories, current promotions, facts).

    A promotion is current when it has started (or has no start date) and
    its end date is today or later (dates are in the Asia/Tashkent zone).
    """
    today = timezone.localdate()
    current = Promotion.objects.filter(
        Q(starts_at__isnull=True) | Q(starts_at__lte=today), ends_at__gte=today
    )
    context = {
        "categories": Category.objects.annotate(store_count=Count("stores")),
        "promotions": current.select_related("store")[:6],
        "promo_count": current.count(),
        "store_count": Store.objects.count(),
        "floor_count": Floor.objects.count(),
    }
    return render(request, "home.html", context)


@require_GET
def health(request):
    """GET /health: 200 and the version, for deploy checks (AGENTS.md, Phase 5).

    Deliberately does not touch the database, so a sleeping database
    (Neon scale-to-zero) cannot make the health check fail or slow.
    """
    return JsonResponse({"status": "ok", "version": read_version()})


class HealthCheckFirstMiddleware:
    """Answer /health before Django validates the Host header.

    Render's health checker calls the instance by its private IP, which is
    not in ALLOWED_HOSTS, so CommonMiddleware answered 400 (DisallowedHost).
    Only this one path skips host validation; it exposes nothing but
    status and version. Every other path is validated as before.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path == "/health":
            return health(request)
        return self.get_response(request)
