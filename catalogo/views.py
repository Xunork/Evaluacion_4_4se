from django.db.models import Count
from django.shortcuts import get_object_or_404, render

from .models import Producto


def catalogo(request):
    productos = Producto.objects.all()
    categoria = request.GET.get('categoria', '')
    busqueda = request.GET.get('q', '').strip()

    if categoria:
        productos = productos.filter(categoria=categoria)
    if busqueda:
        productos = productos.filter(nombre__icontains=busqueda)

    conteo = dict(
        Producto.objects.values_list('categoria').annotate(total=Count('id'))
    )
    categorias = [
        (valor, etiqueta, conteo.get(valor, 0))
        for valor, etiqueta in Producto.CATEGORIAS
    ]

    return render(request, 'catalogo/lista.html', {
        'productos': productos,
        'categorias': categorias,
        'categoria': categoria,
        'busqueda': busqueda,
    })


def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    relacionados = (
        Producto.objects.filter(categoria=producto.categoria)
        .exclude(pk=producto.pk)[:4]
    )
    return render(request, 'catalogo/detalle.html', {
        'producto': producto,
        'relacionados': relacionados,
    })
