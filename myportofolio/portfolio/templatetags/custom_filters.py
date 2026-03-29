from django import template

register = template.Library()

@register.filter
def split(value, arg):
    """Sépare une chaîne par le délimiteur donné"""
    return value.split(arg)

@register.filter
def truncate_chars(value, arg):
    """Tronque une chaîne à un nombre de caractères"""
    if len(value) > int(arg):
        return value[:int(arg)] + '...'
    return value