# API Tienda - Guía 3 + Guía 5

Proyecto de la Guía 3 construido sobre la API anterior y ampliado en la Guía 5 para usar SQLite3 como capa de persistencia.

## Se conserva de la Guía 3

- `router/producto.py`
- `router/categoria.py`
- `router/proveedor.py`
- `router/usuario.py`
- `router/auth.py`
- `main.py`
- `seguridad.py`
- JWT, bcrypt, `Depends()` y roles `admin` / `cliente`
- CRUD de productos, categorías, proveedores y usuarios

## Se agrega en la Guía 5

- `database.py`
- `tienda.db` (se genera y se mantiene en el proyecto)
- `taller_sql.py`
- `taller.db`
- tablas `categorias`, `productos` y `usuarios`
- consultas SQL parametrizadas con `?`
- `commit()`, `row_factory`, `rowcount` y `lastrowid`
- migración de productos a SQLite
- migración de usuarios de autenticación a SQLite
- integridad referencial entre productos y categorías
- consulta relacionada `GET /categoria/{categoria_id}/productos`
- manejo de `sqlite3.IntegrityError`
- prueba de persistencia tras reiniciar FastAPI

## Usuarios de prueba

- `admin / admin123` → rol `admin`
- `ana / ana123` → rol `cliente`

## Instalación

Con el entorno virtual activo:

```bash
python -m pip install -r requirements.txt
```

SQLite no requiere instalación adicional: viene incluido con Python mediante `sqlite3`.

## Ejecución

```bash
uvicorn main:app --reload
```

Abrir:

`http://127.0.0.1:8000/docs`

Al iniciar la aplicación se crean automáticamente `tienda.db` y sus tablas si no existen.

## Tablas SQLite

### categorias
- `id` — llave primaria
- `nombre` — `UNIQUE`

### productos
- `id` — llave primaria
- `nombre`
- `precio`
- `categoria_id` — llave foránea hacia `categorias(id)`

### usuarios
- `id` — llave primaria
- `username` — `UNIQUE`
- `nombre`
- `password` — hash bcrypt
- `rol`

## Reglas de seguridad

### Productos
- GET público.
- POST requiere token.
- PUT requiere token.
- DELETE requiere rol admin.

### Categorías
- GET público.
- POST requiere token.
- PUT requiere token.
- DELETE requiere rol admin.

### Proveedores y usuarios
Se conservan todos sus endpoints de la versión anterior. La Guía 5 solicita persistencia SQLite únicamente para las tablas `categorias`, `productos` y `usuarios` indicadas en la guía.

## Evidencias de la Guía 5

- `taller_sql.py`: ejercicios de SQL y consultas parametrizadas.
- `taller.db`: base de datos del taller.
- `tienda.db`: base de datos de la API.
- `GET /categoria/{categoria_id}/productos`: consulta con JOIN.
- Detención y reinicio de FastAPI para comprobar persistencia.
