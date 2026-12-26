from django import template

from catalog.texts import get_text

register = template.Library()


@register.simple_tag
def t(key, **params):
    """{% t "home.title" %} or {% t "home.category_count" n=5 %}.

    The result is HTML-escaped by Django, so texts and parameters are safe.
    """
    return get_text(key, **params)
