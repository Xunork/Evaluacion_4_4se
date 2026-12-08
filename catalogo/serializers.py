from rest_framework import serializers

from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'categoria', 'precio', 'stock']

    def validate_nombre(self, nombre):
        nombre = nombre.strip()
        if len(nombre) < 3:
            raise serializers.ValidationError('El nombre debe tener al menos 3 caracteres.')

        productos = Producto.objects.filter(nombre__iexact=nombre)
        if self.instance:
            productos = productos.exclude(id=self.instance.id)
        if productos.exists():
            raise serializers.ValidationError('Ya existe un producto con ese nombre.')

        return nombre

    def validate_precio(self, precio):
        if precio <= 0:
            raise serializers.ValidationError('El precio debe ser mayor a 0.')
        return precio
