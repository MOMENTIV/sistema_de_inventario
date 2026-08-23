# Manual de Usuario
# Sistema de Inventario

Introducción

El Sistema de Inventario es una aplicación web diseñada para facilitar
el registro y administración de productos.

El sistema permite registrar, consultar, buscar, modificar y eliminar
productos de un inventario.


- Requisitos

Para utilizar el sistema se necesita:

- Computadora con Windows, Linux o macOS.
- Python 3 instalado.
- Navegador web.
- Dependencias del proyecto instaladas.


Instalación

- Descargar el proyecto

Descargar o clonar el repositorio del proyecto.

- Abrir la carpeta

Abrir una terminal dentro de la carpeta:

text
sistema-inventario

Instalar dependencias

Ejecutar:

pip install -r requirements.txt

Iniciar el sistema

Desde la terminal ejecutar:

python app.py

El sistema mostrará una dirección similar a:

http://127.0.0.1:5000

Abrir esa dirección en un navegador web.

Página principal

Al iniciar el sistema se muestra la página principal.

En ella se puede:

Consultar productos.
Buscar productos.
Registrar productos.
Editar productos.
Eliminar productos.
Registrar un producto

Para registrar un producto:

Presionar el botón "Registrar producto".
Introducir el nombre.
Introducir la categoría.
Introducir el precio.
Introducir la cantidad.
Presionar "Guardar producto".

Ejemplo:

Nombre: Mouse Logitech
Categoría: Accesorios
Precio: 350
Cantidad: 20

Si los datos son correctos, el sistema mostrará:

Producto registrado correctamente.
Consultar productos

Al regresar a la página principal se muestra una tabla
con todos los productos registrados.

La tabla contiene:

ID
Nombre
Categoría
Precio
Cantidad
Acciones

Buscar un producto

Para buscar un producto:

Escribir el nombre o parte del nombre en el buscador.
Presionar "Buscar".

Por ejemplo:

Mouse

El sistema mostrará los productos cuyo nombre coincida con
el término de búsqueda.

- Editar un producto

Para modificar un producto:

Localizar el producto en la tabla.
Presionar "Editar".
Modificar los datos necesarios.
Presionar "Guardar cambios".

El sistema regresará a la página principal y mostrará
la información actualizada.

- Eliminar un producto

Para eliminar un producto:

Localizar el producto.
Presionar "Eliminar".
Confirmar la operación.

El sistema eliminará el producto de la base de datos.

Esta operación debe realizarse con cuidado porque el producto
dejará de aparecer en el inventario.

- Validaciones

El sistema realiza validaciones para evitar información incorrecta.

No se permite:

Nombre vacío.
Categoría vacía.
Precio negativo.
Cantidad negativa.
Precio no numérico.
Cantidad no numérica.

Cuando se detecta un error, el sistema muestra un mensaje
indicando el problema.

- Mensajes del sistema

El sistema puede mostrar mensajes de confirmación como:

Producto registrado correctamente.
Producto actualizado correctamente.
Producto eliminado correctamente.

También puede mostrar mensajes de error cuando los datos
introducidos no son válidos.

- Detener el sistema

Para detener el servidor Flask:

CTRL + C

en la terminal donde se está ejecutando la aplicación.