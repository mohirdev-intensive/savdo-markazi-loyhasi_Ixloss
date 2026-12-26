from django.conf import settings
from django.db.models import Count
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.decorators.http import require_GET

from .models import Category, Floor, Store
from .services import clean_query, current_promotions, search_stores
from .texts import get_text
from .throttle import throttle


def read_version() -> str:
    """The release version: one line in the VERSION file at the repo root."""
    try:
        return (settings.BASE_DIR / "VERSION").read_text(encoding="utf-8").strip()
    except OSError:
        return "unknown"


@require_GET
@throttle()
def home(request):
    """GET /: the public home page (hero, search, categories, current promotions, facts).

    A promotion is current when it has started (or has no start date) and
    its end date is today or later (dates are in the Asia/Tashkent zone).
    """
    current = current_promotions()
    context = {
        "categories": Category.objects.annotate(store_count=Count("stores")),
        "promotions": current.select_related("store")[:6],
        "promo_count": current.count(),
        "store_count": Store.objects.count(),
        "floor_count": Floor.objects.count(),
    }
    return render(request, "home.html", context)


def floors_of(store) -> list[str]:
    """Floor names of the store, taken from its zones (no duplicates, floor order)."""
    names = []
    for zone in store.zones.all():
        if zone.floor.name not in names:
            names.append(zone.floor.name)
    return names


@require_GET
@throttle()
def store_list(request):
    """GET /stores/?q=...&category=<slug>: the catalogue with search and filter (F2, F3)."""
    query = clean_query(request.GET.get("q"))
    slug = (request.GET.get("category") or "").strip()
    category = Category.objects.filter(slug=slug).first() if slug else None
    stores = search_stores(query, category)
    for store in stores:
        store.floor_names = floors_of(store)
    context = {
        "stores": stores,
        "query": query,
        "category": category,
        "categories": Category.objects.all(),
        "filtered": bool(query or category),
    }
    return render(request, "store_list.html", context)


@require_GET
@throttle()
def store_detail(request, slug):
    """GET /stores/<slug>/: the store card with its own URL (F5)."""
    store = get_object_or_404(
        Store.objects.defer("photo_data").prefetch_related("categories", "zones__floor"),
        slug=slug,
    )
    context = {
        "store": store,
        "zones": list(store.zones.all()),
        "promotions": current_promotions().filter(store=store),
        "has_photo": Store.objects.filter(pk=store.pk, photo_data__isnull=False).exists(),
    }
    return render(request, "store_detail.html", context)


@require_GET
@throttle()
def store_photo(request, pk):
    """GET /media/stores/<id>/photo: the store photo, read from the database (F6).

    The type was checked when the photo was uploaded (catalog/images.py). The
    answer is also sent with nosniff, so a browser never guesses another type.
    """
    store = get_object_or_404(Store.objects.only("photo_data", "photo_type", "updated_at"), pk=pk)
    if not store.photo_data:
        raise Http404("no photo")
    response = HttpResponse(bytes(store.photo_data), content_type=store.photo_type or "application/octet-stream")
    response["X-Content-Type-Options"] = "nosniff"
    response["Cache-Control"] = "public, max-age=3600"
    return response


@require_GET
@throttle(as_json=True)
def api_stores(request):
    """GET /api/stores/?q=...&category=<slug>: read-only JSON for search and the map."""
    query = clean_query(request.GET.get("q"))
    slug = (request.GET.get("category") or "").strip()
    category = None
    if slug:
        category = Category.objects.filter(slug=slug).first()
        if category is None:
            return JsonResponse({"error": get_text("error.api_not_found")}, status=404)
    stores = search_stores(query, category)
    data = [
        {
            "id": store.id,
            "name": store.name,
            "slug": store.slug,
            "url": f"/stores/{store.slug}/",
            "categories": [c.name for c in store.categories.all()],
            "floors": floors_of(store),
        }
        for store in stores
    ]
    return JsonResponse({"count": len(data), "stores": data})


def not_found(request, exception=None):
    """Custom 404 page (uses the shared layout, so it looks like the site)."""
    return render(request, "404.html", status=404)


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
