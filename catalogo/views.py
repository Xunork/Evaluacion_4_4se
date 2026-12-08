from django.shortcuts import get_object_or_404, render

from .models import Producto


def catalogo(request):
    categoria = request.GET.get('categoria', '')
    busqueda = request.GET.get('q', '').strip()

    productos = Producto.objects.all()
    if categoria:
        productos = productos.filter(categoria=categoria)
    if busqueda:
        productos = productos.filter(nombre__icontains=busqueda)

    categorias = []
    for valor, nombre in Producto.CATEGORIAS:
        total = Producto.objects.filter(categoria=valor).count()
        categorias.append({'valor': valor, 'nombre': nombre, 'total': total})

    contexto = {
        'productos': productos,
        'categorias': categorias,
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
