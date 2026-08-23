- Sistema de Inventario

Sistema web básico para la gestión de productos de un inventario.

El proyecto fue desarrollado como parte de la materia
Aplicaciones de la Ingeniería en Software, con el objetivo de
aplicar conceptos de análisis de requerimientos, modelado,
arquitectura, desarrollo, pruebas y documentación de software.

-  Descripción del proyecto

Muchas pequeñas empresas necesitan llevar un control de los productos
que tienen disponibles. Cuando este proceso se realiza manualmente,
pueden producirse errores, pérdida de información y dificultades para
consultar o actualizar los datos.

Este proyecto propone un sistema web sencillo que permite administrar
un inventario mediante operaciones CRUD.

El sistema permite:

- Registrar productos.
- Consultar productos.
- Buscar productos.
- Modificar productos.
- Eliminar productos.
- Validar información introducida.
- Mostrar mensajes de éxito y error.


-  Objetivo

Desarrollar un sistema básico funcional que permita administrar
productos de un inventario utilizando una aplicación web y una base
de datos.


- Funcionalidades

- Registrar producto

El sistema permite registrar un producto proporcionando:

- Nombre.
- Categoría.
- Precio.
- Cantidad.


- Consultar productos

El sistema muestra una lista de todos los productos almacenados
en la base de datos.


- Buscar producto

El sistema permite buscar productos utilizando su nombre.


- Modificar producto

El sistema permite modificar la información de un producto
existente.

---

- Eliminar producto

El sistema permite eliminar productos registrados.



-Validaciones

El sistema valida que:

- El nombre no esté vacío.
- La categoría no esté vacía.
- El precio sea numérico.
- La cantidad sea numérica.
- El precio no sea negativo.
- La cantidad no sea negativa.

Las validaciones se realizan tanto en el formulario HTML como
en el servidor Flask.