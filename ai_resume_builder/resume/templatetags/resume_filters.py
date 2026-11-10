from django import template

register = template.Library()

@register.filter(name='splitlines')
def splitlines_filter(value):
    """Splits a string by lines and returns non-empty stripped lines."""
    if not value:
        return []
    if isinstance(value, str):
        return [line.strip() for line in value.splitlines() if line.strip()]
    return value

@register.filter(name='clean_url')
def clean_url_filter(value):
    """Cleans a URL for display in resumes (removes protocol and trailing slashes)."""
    if not value:
        return ''
    cleaned = str(value).strip()
    cleaned = cleaned.replace('https://', '').replace('http://', '').replace('www.', '')
    return cleaned.rstrip('/')
