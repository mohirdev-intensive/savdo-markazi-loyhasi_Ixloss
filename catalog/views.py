from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET


def read_version() -> str:
    """The release version: one line in the VERSION file at the repo root."""
    try:
        return (settings.BASE_DIR / "VERSION").read_text(encoding="utf-8").strip()
    except OSError:
        return "unknown"


@require_GET
def health(request):
    """GET /health: 200 and the version, for deploy checks (AGENTS.md, Phase 5).

    Deliberately does not touch the database, so a sleeping database
    (Neon scale-to-zero) cannot make the health check fail or slow.
    """
    return JsonResponse({"status": "ok", "version": read_version()})
