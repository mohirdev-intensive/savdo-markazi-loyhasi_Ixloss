from django.core.cache import cache

from .models import Store


def demo_banner(request):
    """Show the "this is a demo" notice while any demo store exists (PRD F11).

    The answer is cached for a minute so every page does not ask the database.
    If the database cannot answer, the notice is simply left out: an error
    page must still render.
    """
    try:
        show = cache.get_or_set("demo_banner", lambda: Store.objects.filter(is_demo=True).exists(), 60)
    except Exception:  # noqa: BLE001 - never let the banner break a page
        show = False
    return {"show_demo_banner": show}
