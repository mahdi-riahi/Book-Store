from django import template
from django.utils.safestring import mark_safe
import re


register = template.Library()


@register.filter
def join_2_element(value1, value2):
    return f'{value1} {value2}'


@register.filter
def capitalize_sentences(value):
    sentences = re.split(r'([.!?]+\s*)', value)
    result = []
    capitalize_next = True

    for part in sentences:
        if capitalize_next and part.strip():
            for i, char in enumerate(part):
                if char.isalpha():
                    part = part[:i] + char.upper() + part[i + 1:]
                    break
            capitalize_next = False
        result.append(part)

        if part.strip() and part.rstrip()[-1] in '.!?':
            capitalize_next = True

    return ''.join(result)


@register.filter
def star_show(value):
    avg = int(value)
    stars = '<i class="bi bi-star-fill"></i>' * avg + '<i class="bi bi-star"></i>' * (5-avg)
    return mark_safe(f'<span class="star-rating-display">{stars}</span>')
