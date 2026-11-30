from django import template
register = template.Library()


@register.filter(name='phone')
def phone(value):
    return value.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')