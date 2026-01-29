Documentación del Caso de Estudio: Sistema de Ventas
1. Introducción
Este proyecto corresponde al caso de estudio desarrollado en la segunda videoconferencia, aplicando los conocimientos avanzados de arquitectura MVC en la capa de Modelo.
El sistema simula un proceso de ventas, permitiendo la gestión de clientes, productos y transacciones de venta.
Se ha implementado en Python con el framework Django, utilizando MySQL como base de datos relacional.

2. Tecnologías utilizadas
- Lenguaje de programación: Python 3.13
- Framework: Django
- Base de datos: MySQL
- Arquitectura: MVC (Modelo implementado en esta etapa)
- Pruebas unitarias: Django TestCase

3. Modelos implementados
Se definieron cuatro modelos principales:
- Client: Representa a los clientes del sistema.
- Campos: nombre, apellido, foto.
- Producto: Representa los productos disponibles para la venta.
- Campos: nombre, precio, stock.
- Venta: Representa una transacción de venta realizada por un cliente.
- Campos: cliente, fecha, descripcion.
- VentaProducto: Relaciona una venta con los productos vendidos.
- Campos: venta, producto, cantidad, preciounit, created_at, modified, state.

4. Casos de uso
El sistema cubre al menos tres casos de uso principales:
- Registrar un cliente
- El usuario puede crear un nuevo cliente con sus datos básicos (nombre, apellido, foto).
- Caso de uso: Client.objects.create(nombre="Ruben", apellido="Sejas").
- Registrar un producto
- El usuario puede añadir productos al catálogo con nombre, precio y stock disponible.
- Caso de uso: Producto.objects.create(nombre="Laptop", precio=4500, stock=10).
- Registrar una venta con productos asociados
- El usuario puede crear una venta vinculada a un cliente y asociar productos con cantidad y precio unitario.
- Caso de uso:
venta = Venta.objects.create(cliente=cliente, descripcion="Compra de equipos", fecha=timezone.now())
VentaProducto.objects.create(venta=venta, producto=producto, cantidad=2, preciounit=4500)


5. Pruebas unitarias
Se implementaron pruebas unitarias para cada modelo, verificando:
- Creación de clientes.
- Creación de productos.
- Registro de ventas.
- Asociación de productos a una venta.
Resultado de ejecución:
Ran 4 tests in 0.076s
OK

6. Entrega
El proyecto se entrega en un archivo comprimido (CarpetaEmpresa.zip) que contiene:
- Código fuente del proyecto Django.
- Carpeta api con los modelos y pruebas.
- Configuración de base de datos en settings.py.