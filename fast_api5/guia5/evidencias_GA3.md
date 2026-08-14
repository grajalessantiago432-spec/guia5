# Evidencias para la Guía 3

## GA3-AA1-EV01 - Reflexión inicial

1. Una API sin protección permitiría que cualquier persona cree registros falsos, modifique información y elimine datos mediante POST, PUT y DELETE.
2. Después del login, el servidor entrega un token que el cliente presenta en las siguientes peticiones.
3. Autenticación es comprobar quién es el usuario; autorización es comprobar qué acciones puede realizar según sus permisos.
4. Si las contraseñas se almacenan en texto plano y se roba la tabla, quedarían expuestas. Se reduce el riesgo guardando hashes con bcrypt y verificando las contraseñas contra esos hashes.

## GA3-AA1-EV02 - Mapa conceptual

Flujo principal:

`Login -> usuario/contraseña -> verificación del hash -> JWT -> Authorization: Bearer <token> -> Depends() -> autorización por rol -> endpoint`

- 401: no autenticado o token inválido.
- 403: autenticado, pero sin permiso.
- Hashing: protege la contraseña almacenada.
- Rol: determina las operaciones autorizadas.

## GA3-AA2-EV03 - Laboratorio

Se añadió `seguridad.py`, el router `auth.py`, hashing bcrypt, JWT y dependencias con `Depends()`. Los GET de productos y categorías siguen siendo públicos. POST y PUT requieren autenticación y DELETE requiere rol admin.

## GA3-AA3-EV04 - Reto de categorías

Se protegieron POST y PUT de `/categoria` con autenticación y DELETE con rol admin, conservando los GET públicos.
