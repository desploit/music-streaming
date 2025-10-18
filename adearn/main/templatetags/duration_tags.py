from django import template

register = template.Library()

@register.filter
def duration_mmss(value):
    if not value:
        return "0:00"
    total_seconds = int(value.total_seconds())
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes}:{seconds:02d}"