"""Request limit for the public pages and the JSON endpoint (AGENTS.md, section 7).

A simple fixed window per client IP, counted in Django's cache. Limits
(settings.THROTTLE_LIMIT per THROTTLE_WINDOW_SECONDS) are generous on purpose:
visitors inside the mall may share one public IP through the mall's Wi-Fi, so
the limit only has to stop scripts, not people.

Known limits (ASSUMPTIONS, docs/decisions.md):
- The cache is per process (LocMemCache). One gunicorn worker means one
  counter; with several workers the real limit is higher.
- The client IP comes from django-ipware (X-Forwarded-For). Whether Render
  passes the real visitor IP is not yet verified (OQ 39); a forged header can
  dodge the limit, but cannot lock anyone else out.
"""

from functools import wraps

from django.conf import settings
from django.core.cache import cache
from django.http import JsonResponse
from django.shortcuts import render
from ipware import get_client_ip

from .texts import get_text


def client_ip(request) -> str:
    ip, _ = get_client_ip(request)
    return ip or request.META.get("REMOTE_ADDR", "unknown")


def throttle(as_json: bool = False, photos: bool = False):
    """Decorator: answer 429 when one IP sends too many requests.

    Store photos have their own counter and a higher limit: one list page can
    ask for 30 photos at once, and they must not eat the budget of the pages.
    """

    def decorator(view):
        @wraps(view)
        def wrapper(request, *args, **kwargs):
            limit = settings.THROTTLE_PHOTO_LIMIT if photos else settings.THROTTLE_LIMIT
            window = settings.THROTTLE_WINDOW_SECONDS
            key = f"throttle{':photo' if photos else ''}:{client_ip(request)}"
            cache.add(key, 0, timeout=window)
            try:
                count = cache.incr(key)
            except ValueError:  # the key expired between add() and incr()
                cache.set(key, 1, timeout=window)
                count = 1
            if count > limit:
                if as_json:
                    response = JsonResponse({"error": get_text("error.api_429")}, status=429)
                else:
                    response = render(request, "429.html", status=429)
                response["Retry-After"] = str(window)
                return response
            return view(request, *args, **kwargs)

        return wrapper

    return decorator
