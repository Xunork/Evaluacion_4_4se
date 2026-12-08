from django.core.management.base import BaseCommand

from catalogo.models import Producto

PRODUCTOS = [
    ("Martillo carpintero 16oz", "Herramientas", 12990, 25),
    ("Set destornilladores 12 piezas", "Herramientas", 15990, 18),
    ("Alicate universal 8 pulgadas", "Herramientas", 8990, 30),
    ("Llave ajustable 10 pulgadas", "Herramientas", 11990, 20),
    ("Huincha de medir 5m", "Herramientas", 5990, 40),
    ("Nivel de aluminio 60cm", "Herramientas", 13990, 12),
    ("Serrucho manual 20 pulgadas", "Herramientas", 14990, 9),
    ("Caja de herramientas 19 pulgadas", "Herramientas", 19990, 6),
    ("Taladro percutor 750W", "Herramientas", 54990, 4),
    ("Esmeril angular 4 1/2", "Herramientas", 45990, 5),
    ("Tornillos madera 4x40 caja 100u", "Fijaciones", 4990, 50),
    ("Tarugos plásticos 8mm bolsa 50u", "Fijaciones", 3490, 60),
    ("Clavos corrientes 2 pulgadas 1kg", "Fijaciones", 3990, 45),
    ("Pernos hexagonales M8 caja 25u", "Fijaciones", 6990, 30),
    ("Silicona selladora transparente", "Fijaciones", 2990, 35),
    ("Cinta teflón 12mm x 10m", "Fijaciones", 1490, 80),
    ("Pegamento epóxico 2 toneladas", "Fijaciones", 6490, 8),
    ("Candado acero 50mm", "Fijaciones", 8990, 7),
    ("Pintura látex blanco 1 galón", "Pinturas", 24990, 10),
    ("Esmalte sintético negro 1L", "Pinturas", 8990, 15),
    ("Rodillo chiporro 23cm con bandeja", "Pinturas", 5990, 25),
    ("Brocha profesional 3 pulgadas", "Pinturas", 3990, 30),
    ("Pack 5 lijas madera grano 120", "Pinturas", 2490, 50),
    ("Diluyente sintético aguarrás 1L", "Pinturas", 4990, 20),
    ("Cinta masking tape 24mm x 40m", "Pinturas", 1990, 45),
    ("Pasta muro interior 5kg", "Pinturas", 7990, 5),
    ("Rollo cable THHN 12AWG 10m", "Electricidad", 12990, 14),
    ("Interruptor simple embutido", "Electricidad", 2490, 60),
    ("Enchufe doble embutido 10A", "Electricidad", 3490, 55),
    ("Pack 2 ampolletas LED 9W E27", "Electricidad", 5990, 40),
    ("Alargador zapatilla 5m 3 salidas", "Electricidad", 8990, 16),
    ("Linterna LED recargable USB", "Electricidad", 11990, 3),
    ("Cinta aislante eléctrica 20m", "Electricidad", 1490, 70),
    ("Llave de jardín bronce 1/2", "Plomería", 7990, 18),
    ("Par flexibles de agua 40cm", "Plomería", 5990, 22),
    ("Válvula de paso bola 1/2 pulgada", "Plomería", 6990, 20),
    ("Sifón para lavaplatos plástico", "Plomería", 4990, 15),
    ("Rollo soldadura estaño 100g", "Plomería", 8990, 4),
    ("Guantes de seguridad nitrilo", "Plomería", 5990, 28),
    ("Sellador de roscas líquido 50ml", "Plomería", 5490, 24),
]


class Command(BaseCommand):
    help = 'Borra y vuelve a cargar los 40 productos de la ferretería'

    def handle(self, *args, **options):
        Producto.objects.all().delete()

        numero = 1
        for nombre, categoria, precio, stock in PRODUCTOS:
            Producto.objects.create(
                id=numero,
                nombre=nombre,
                categoria=categoria,
                precio=precio,
                stock=stock,
                imagen=f'producto_{numero}.jpg',
            )
            numero += 1

        total = Producto.objects.count()
        self.stdout.write(f'Listo: {total} productos en la BD')
