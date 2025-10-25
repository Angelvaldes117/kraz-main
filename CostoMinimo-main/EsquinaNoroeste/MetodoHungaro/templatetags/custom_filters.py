from django import template

register = template.Library()

@register.filter
def get_item(lst, index):
    try:
        return lst[int(index)]
    except (IndexError, TypeError, ValueError):
        return ""

@register.filter
def get_range(value):
    """Devuelve un rango(0, value) para usar en bucles for."""
    try:
        return range(int(value))
    except (TypeError, ValueError):
        return []