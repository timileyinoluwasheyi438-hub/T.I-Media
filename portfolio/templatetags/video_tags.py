from django import template
import re

register = template.Library()

@register.filter
def youtube_id(url):
    if not url:
        return ''

    # Better patterns that handle extra parameters like &si=
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([0-9A-Za-z_-]{11})',
        r'(?:v=)([0-9A-Za-z_-]{11})',
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    return ''