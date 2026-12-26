"""Search and promotion rules shared by the pages and the JSON endpoint."""

import unicodedata

from django.db.models import Q
from django.utils import timezone

from .models import Promotion, Store

# Uzbek Latin writes o' and g' with a mark that people (and phones) type in
# many ways. All of these become the plain apostrophe before comparing (F3).
APOSTROPHES = "\u2018\u2019\u02bb\u02bc\u02b9\u02c8\u02ca\u2032`\u00b4\uff07"
_APOSTROPHE_TABLE = {ord(char): "'" for char in APOSTROPHES}

MAX_QUERY_LENGTH = 100


def normalize(text: str) -> str:
    """Lower-case, unify the apostrophe variants and collapse spaces."""
    # Replace the apostrophes first: NFKC would turn the acute accent into
    # "space + combining mark" and the match would be lost.
    text = unicodedata.normalize("NFKC", (text or "").translate(_APOSTROPHE_TABLE))
    text = text.casefold()
    return " ".join(text.split())


def clean_query(raw: str | None) -> str:
    """Trim the user's search text and cap its length."""
    return (raw or "").strip()[:MAX_QUERY_LENGTH]


def current_promotions(today=None):
    """Promotions that have started (or have no start date) and not yet ended."""
    today = today or timezone.localdate()
    return Promotion.objects.filter(
        Q(starts_at__isnull=True) | Q(starts_at__lte=today), ends_at__gte=today
    )


def upcoming_promotions(today=None):
    """Promotions that have a start date after today (shown as "coming soon")."""
    today = today or timezone.localdate()
    return Promotion.objects.filter(starts_at__gt=today)


def search_stores(query: str = "", category=None) -> list:
    """Stores matching every word of the query in the name or a category name.

    The matching is done in Python on normalised text, because the database
    cannot treat the apostrophe variants as equal in the same way on SQLite
    and PostgreSQL. This is fine for a few hundred stores (ASSUMPTION, see
    docs/decisions.md); revisit if the catalogue grows into the thousands.
    The photo column is never loaded here.
    """
    stores = Store.objects.defer("photo_data").prefetch_related("categories", "zones__floor")
    if category is not None:
        stores = stores.filter(categories=category)
    found = list(stores)
    terms = normalize(query).split()
    if not terms:
        return found

    def haystack(store) -> str:
        names = [store.name] + [c.name for c in store.categories.all()]
        return normalize(" ".join(names))

    return [store for store in found if all(term in haystack(store) for term in terms)]


# Floor plans share one coordinate space (ASSUMPTION, docs/decisions.md).
PLAN_WIDTH, PLAN_HEIGHT = 1000, 500


def parse_shape(shape):
    """Validate a zone shape and return a list of (x, y) tuples, or None.

    A shape is a list of at least three [x, y] numbers inside the plan.
    Anything else (empty, text, nested junk) is refused, so the map page never
    puts unchecked admin input into the SVG.
    """
    if not isinstance(shape, list) or len(shape) < 3:
        return None
    points = []
    for item in shape:
        if not (isinstance(item, (list, tuple)) and len(item) == 2):
            return None
        x, y = item
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (x, y)):
            return None
        if not (0 <= x <= PLAN_WIDTH and 0 <= y <= PLAN_HEIGHT):
            return None
        points.append((x, y))
    return points


def zone_geometry(shape):
    """Return the SVG numbers of a zone, or None for a bad shape.

    Everything is returned as ready text with a decimal POINT. The site
    language is Uzbek, and Django would print 255.5 as "255,5" in a template,
    which is not a valid SVG number and silently breaks the drawing.
    """
    points = parse_shape(shape)
    if points is None:
        return None
    cx = sum(x for x, _ in points) / len(points)
    cy = sum(y for _, y in points) / len(points)
    return {
        "points": " ".join(f"{x:g},{y:g}" for x, y in points),
        "cx": f"{cx:.1f}",
        "cy": f"{cy:.1f}",
        "marker_y": f"{cy - 34:.1f}",
    }
