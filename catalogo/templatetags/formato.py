from django import template

register = template.Library()


@register.filter
def clp(precio):
    texto = f'{precio:,}'
    return '$' + texto.replace(',', '.')
