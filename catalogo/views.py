from django.db.models import Sum
from django.shortcuts import get_object_or_404, render

from .models import Producto


def obtener_categorias():
    categorias = []
    for valor, nombre in Producto.CATEGORIAS:
        productos = Producto.objects.filter(categoria=valor)
        categorias.append({
            'valor': valor,
            'nombre': nombre,
            'total': productos.count(),
            'producto': productos.first(),
        })
    return categorias


def inicio(request):
    total_stock = Producto.objects.aggregate(total=Sum('stock'))['total']
    ejemplo = Producto.objects.first()

    contexto = {
        'total_productos': Producto.objects.count(),
        'total_stock': total_stock or 0,
        'categorias': obtener_categorias(),
        'destacados': Producto.objects.order_by('-precio')[:4],
        'ejemplo': ejemplo,
    }
    return render(request, 'catalogo/inicio.html', contexto)


def catalogo(request):
    categoria = request.GET.get('categoria', '')
    busqueda = request.GET.get('q', '').strip()

    productos = Producto.objects.all()
    if categoria:
        productos = productos.filter(categoria=categoria)
    if busqueda:
        productos = productos.filter(nombre__icontains=busqueda)

    contexto = {
        'productos': productos,
        'categorias': obtener_categorias(),
        'categoria': categoria,
        'busqueda': busqueda,
    }
    return render(request, 'catalogo/lista.html', contexto)


def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    relacionados = Producto.objects.filter(categoria=producto.categoria).exclude(pk=pk)[:4]

    contexto = {
        'producto': producto,
        'relacionados': relacionados,
    }
    return render(request, 'catalogo/detalle.html', contexto)
