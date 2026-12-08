from django.db import models


class Producto(models.Model):
    CATEGORIAS = [
        ('Herramientas', 'Herramientas'),
        ('Fijaciones', 'Fijaciones'),
        ('Pinturas', 'Pinturas'),
        ('Electricidad', 'Electricidad'),
        ('Plomería', 'Plomería'),
    ]

    nombre = models.CharField(max_length=120)
    categoria = models.CharField(max_length=50, choices=CATEGORIAS)
    precio = models.PositiveIntegerField(help_text='Precio en CLP')
    stock = models.PositiveIntegerField(default=0)
    imagen = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f'{self.nombre} (${self.precio})'

    def ruta_imagen(self):
        if self.imagen:
            return f'catalogo/img/productos/{self.imagen}'
        return 'catalogo/img/sin_imagen.svg'
