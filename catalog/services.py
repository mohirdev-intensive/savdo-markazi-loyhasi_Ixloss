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
