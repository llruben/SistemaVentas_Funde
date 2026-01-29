from django.test import TestCase

# producto 
from django.test import TestCase
from .models import Producto

class ProductoTest(TestCase):
    def test_crear_producto(self):
        producto = Producto.objects.create(
            productoName="Cemento",
            productoDescription="Para construcción",
            productoPrice=55.00
        )
        self.assertEqual(producto.productoName, "Cemento")
        self.assertEqual(float(producto.productoPrice), 55.00)


# client
from .models import Client

class ClientTest(TestCase):
    def test_crear_cliente(self):
        cliente = Client.objects.create(
            nombre="Ruben",
            apellido="Quispe",
            email="ruben@test.com"
        )
        self.assertEqual(cliente.nombre, "Ruben")
        self.assertIn("@", cliente.email)

# venta
from .models import Venta, Client
import datetime

class VentaTest(TestCase):
    def test_crear_venta(self):
        cliente = Client.objects.create(
            nombre="Ana",
            apellido="Perez",
            email="ana@test.com"
        )
        venta = Venta.objects.create(
            client=cliente,
            fecha=datetime.datetime.now(),
            description="Venta de prueba"
        )
        self.assertEqual(venta.client.nombre, "Ana")
        self.assertEqual(venta.description, "Venta de prueba")
        
# venta producto
from .models import VentaProducto, Producto, Venta, Client

class VentaProductoTest(TestCase):
    def test_crear_venta_producto(self):
        cliente = Client.objects.create(
            nombre="Luis",
            apellido="Lopez",
            email="luis@test.com"
        )
        producto = Producto.objects.create(
            productoName="Laptop",
            productoDescription="Dell Inspiron",
            productoPrice=1200.00
        )
        venta = Venta.objects.create(
            client=cliente,
            description="Venta de laptop"
        )
        venta_producto = VentaProducto.objects.create(
            venta=venta,
            producto=producto,
            cantidad=2,
            preciounit=1200.00
        )
        self.assertEqual(venta_producto.cantidad, 2)
        self.assertEqual(venta_producto.producto.productoName, "Laptop")
        
#