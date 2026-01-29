from django.db import models
import datetime

# Producto
class Producto(models.Model):
    productoName = models.CharField(max_length=200)
    productoDescription = models.CharField(blank=True, max_length=200)
    productoPrice = models.DecimalField(max_digits=10, decimal_places=2)
    productoImage = models.ImageField(null=True, blank=True, upload_to='images/')
    # create_at = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return self.productoName


# Persona abstracta
class Person(models.Model):
    nombre = models.CharField('Nombre', max_length=100, default="SinNombre")
    apellido = models.CharField('Apellido', max_length=200, default="SinApellido")
    foto = models.ImageField(null=True, blank=True, upload_to='fotos/')

    class Meta:
        abstract = True



# Cliente
class Client(Person):
    email = models.EmailField(blank=True)

    def __str__(self):
        return '{0}, {1}'.format(self.apellido, self.nombre)


# Venta
class Venta(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name='Cliente ok', null=False)
    fecha = models.DateTimeField(default=datetime.datetime.now)
    description = models.TextField(blank=True)

    def __str__(self):
        return '{0}'.format(self.id)


# VentaProducto
class VentaProducto(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, verbose_name='Nro Venta', null=False, blank=True)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, verbose_name='Producto', null=True, blank=True)
    cantidad = models.PositiveIntegerField(default=0)
    preciounit = models.FloatField(default=0.0)
    modified = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    state = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.venta} to {self.producto}'

    class Meta:
        indexes = [
            models.Index(fields=['venta', 'producto']),
        ]