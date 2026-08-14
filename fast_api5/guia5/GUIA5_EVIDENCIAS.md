# Guía 5 — Evidencias sugeridas

## GA5-AA2-EV02
- Ejecutar `python taller_sql.py`.
- Capturar la tabla `estudiantes` y las operaciones INSERT, SELECT, UPDATE y DELETE.
- Capturar `row_factory`, `rowcount` y la demostración de consulta insegura frente a la consulta parametrizada.

## GA5-AA3-EV03
- Abrir `/docs` y probar los cinco endpoints de productos.
- Probar lectura pública y operaciones protegidas con JWT.
- Abrir `tienda.db` con SQLite Viewer y mostrar `categorias`, `productos` y `usuarios`.
- Mostrar que las contraseñas de `usuarios` están como hash.
- Crear un producto, detener FastAPI, iniciar nuevamente y demostrar que el producto permanece.

## GA5-AA4-EV04
- Probar los seis endpoints del módulo de categorías, incluido `GET /categoria/{categoria_id}/productos`.
- Capturar `400` al intentar eliminar una categoría que tenga productos asociados.
- Capturar `403` al intentar borrar con usuario cliente.
- Capturar `404` con un ID inexistente.
- Mostrar la consulta relacionada con JOIN en la respuesta del endpoint.
