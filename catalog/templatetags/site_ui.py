from django import template

register = template.Library()


@register.filter
def initials(name):
    """"Namuna Kiyim A1" -> "NK": up to two capital letters for a placeholder."""
    words = [w for w in str(name or "").split() if w[:1].isalpha()]
    return "".join(w[0] for w in words[:2]).upper() or "?"


@register.filter
def tone(pk):
    """Placeholder colour variant 0, 1 or 2 from an id (the same store always gets the same one)."""
    try:
        return int(pk) % 3
    except (TypeError, ValueError):
        return 0
