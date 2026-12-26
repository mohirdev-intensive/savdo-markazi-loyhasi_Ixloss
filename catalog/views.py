from django.conf import settings
from django.db.models import Count
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.decorators.http import require_GET

from .models import Category, Floor, Store, Zone
from .services import clean_query, current_promotions, search_stores, upcoming_promotions, zone_geometry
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
        "promotions": current.select_related("store").defer("store__photo_data")[:6],
        "promo_count": current.count(),
        "store_count": Store.objects.count(),
        "floor_count": Floor.objects.count(),
    }
    return render(request, "home.html", context)


@require_GET
@throttle()
def promotions(request):
    """GET /promotions/: running promotions (soonest ending first) and, below
    them, promotions that start later ("coming soon", soonest start first) (F8).

    Expired promotions are not shown.
    """
    context = {
        "promotions": list(current_promotions().select_related("store").defer("store__photo_data")),
        "upcoming": list(
            upcoming_promotions().select_related("store").defer("store__photo_data").order_by("starts_at", "ends_at")
        ),
    }
    return render(request, "promotions.html", context)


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
    has_photo = bool(store.photo_type)
    context = {
        "store": store,
        "zones": list(store.zones.all()),
        "promotions": current_promotions().filter(store=store),
        "has_photo": has_photo,
        # The gallery block shows only when there is more than one photo. Today a store has one
        # (the cover), so it stays hidden until F5b (several photos) is added.
        "photos": [store.pk] if has_photo else [],
    }
    return render(request, "store_detail.html", context)


@require_GET
@throttle()
def floor_map(request):
    """GET /map/?floor=<id>&store=<slug>: the floor map (F4).

    The page works without JavaScript: every zone is a link to its store card
    and the list under the map links back to this page with the store chosen.
    map.js only adds the popup. A bad floor or store parameter is ignored.
    """
    floors = list(Floor.objects.all())
    slug = (request.GET.get("store") or "").strip()
    selected = None
    selected_zones = []
    if slug:
        selected = Store.objects.defer("photo_data").prefetch_related("categories").filter(slug=slug).first()
    if selected:
        selected_zones = list(Zone.objects.filter(store=selected).select_related("floor"))

    floor = None
    raw_floor = (request.GET.get("floor") or "").strip()
    if raw_floor.isdigit():
        floor = next((f for f in floors if f.id == int(raw_floor)), None)
    if floor is None and selected_zones:
        floor = selected_zones[0].floor
    if floor is None and floors:
        floor = floors[0]

    drawn, stores_here = [], {}
    if floor:
        zones = Zone.objects.filter(floor=floor).select_related("store").prefetch_related("store__categories")
        for zone in zones:
            stores_here.setdefault(zone.store_id, zone.store)
            geometry = zone_geometry(zone.shape)
            if geometry is None:
                continue  # a zone without a valid shape is only listed, not drawn
            where = f"{floor.name}, {zone.label}" if zone.label else floor.name
            drawn.append({
                "zone": zone,
                "store": zone.store,
                "geometry": geometry,
                "selected": bool(selected) and zone.store_id == selected.id,
                "where": where,
                "categories": ", ".join(c.name for c in zone.store.categories.all()),
            })

    selected_floors = []
    for zone in selected_zones:
        if zone.floor not in selected_floors:
            selected_floors.append(zone.floor)
    context = {
        "floors": floors,
        "floor": floor,
        "drawn": drawn,
        "stores_here": sorted(stores_here.values(), key=lambda s: s.name),
        "selected": selected,
        "selected_here": any(item["selected"] for item in drawn),
        "selected_floors": [f for f in selected_floors if floor is None or f.id != floor.id],
        "selected_has_zone": bool(selected_zones),
        "selected_categories": ", ".join(c.name for c in selected.categories.all()) if selected else "",
        "selected_where": ", ".join(
            f"{z.floor.name}, {z.label}" if z.label else z.floor.name for z in selected_zones
        ),
    }
    return render(request, "map.html", context)


@require_GET
@throttle(photos=True)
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
