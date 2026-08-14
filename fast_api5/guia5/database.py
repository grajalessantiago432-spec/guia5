from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "tienda.db"


def obtener_conexion() -> sqlite3.Connection:
    """Abre una conexión SQLite configurada para FastAPI."""
    conexion = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def crear_tablas() -> None:
    """Crea las tablas de la Guía 5 si todavía no existen."""
    conexion = obtener_conexion()
    try:
        conexion.executescript(
            """
            CREATE TABLE IF NOT EXISTS categorias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL UNIQUE
            );

            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL,
                categoria_id INTEGER NOT NULL,
                FOREIGN KEY (categoria_id) REFERENCES categorias(id)
            );

            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                nombre TEXT NOT NULL,
                password TEXT NOT NULL,
                rol TEXT NOT NULL DEFAULT 'cliente'
            );
            """
        )
        conexion.commit()
    finally:
        conexion.close()


def sembrar_datos() -> None:
    """Carga datos de ejemplo solo cuando las tablas están vacías."""
    conexion = obtener_conexion()
    try:
        categorias = conexion.execute(
            "SELECT id, nombre FROM categorias ORDER BY id"
        ).fetchall()

        if not categorias:
            conexion.executemany(
                "INSERT INTO categorias (nombre) VALUES (?)",
                [
                    ("Perifericos",),
                    ("Pantallas",),
                    ("Audio",),
                ],
            )
            conexion.commit()

        productos = conexion.execute("SELECT COUNT(*) AS total FROM productos").fetchone()[0]
        if productos == 0:
            categorias_por_nombre = {
                fila["nombre"].lower(): fila["id"]
                for fila in conexion.execute("SELECT id, nombre FROM categorias").fetchall()
            }
            datos = [
                ("Teclado mecanico", 120000, categorias_por_nombre["perifericos"]),
                ("Mouse gamer", 85000, categorias_por_nombre["perifericos"]),
                ("Monitor 24", 650000, categorias_por_nombre["pantallas"]),
            ]
            conexion.executemany(
                "INSERT INTO productos (nombre, precio, categoria_id) VALUES (?, ?, ?)",
                datos,
            )
            conexion.commit()

        # Hashes bcrypt compatibles con la Guía 3.
        usuarios = [
            (
                "admin",
                "Administrador",
                "$2y$12$Im9SSHSk/nGu.MjQ2a.dEe6GkCVuvRBa/kBNyLpru1tvYg7Nk5hdO",
                "admin",
            ),
            (
                "ana",
                "Ana Cliente",
                "$2y$12$ZxzoM1MQZ8uX0mECuB1dJ.nCieNIPIyHkw7W2ygTsnf/CnBY1fBQK",
                "cliente",
            ),
        ]

        for username, nombre, password, rol in usuarios:
            existe = conexion.execute(
                "SELECT id FROM usuarios WHERE username = ?",
                (username,),
            ).fetchone()
            if existe is None:
                conexion.execute(
                    "INSERT INTO usuarios (username, nombre, password, rol) VALUES (?, ?, ?, ?)",
                    (username, nombre, password, rol),
                )

        conexion.commit()
    finally:
        conexion.close()
