import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict

import seguridad
from database import obtener_conexion

router = APIRouter(prefix="/productos", tags=["Productos"])


class ProductosEntrada(BaseModel):
    model_config = ConfigDict(extra="ignore")
    nombre: str
    precio: float
    categoria: str | None = None
    categoria_id: int | None = None


def _resolver_categoria_id(conexion, datos: ProductosEntrada) -> int:
    if datos.categoria_id is not None:
        fila = conexion.execute(
            "SELECT id FROM categorias WHERE id = ?",
            (datos.categoria_id,),
        ).fetchone()
    elif datos.categoria is not None:
        fila = conexion.execute(
            "SELECT id FROM categorias WHERE lower(nombre) = lower(?)",
            (datos.categoria,),
        ).fetchone()
    else:
        fila = None

    if fila is None:
        raise HTTPException(
            status_code=400,
            detail="La categoria no existe",
        )
    return fila["id"]


def _fila_a_producto(fila):
    return {
        "id": fila["id"],
        "nombre": fila["nombre"],
        "precio": fila["precio"],
        "categoria": fila["categoria"],
    }


@router.get("")
def ListarProductos():
    conexion = obtener_conexion()
    try:
        filas = conexion.execute(
            """
            SELECT p.id, p.nombre, p.precio, c.nombre AS categoria
            FROM productos p
            JOIN categorias c ON c.id = p.categoria_id
            ORDER BY p.id
            """
        ).fetchall()
        return [_fila_a_producto(fila) for fila in filas]
    finally:
        conexion.close()


@router.get("/{id_producto}")
def ObtenerProducto(id_producto: int):
    conexion = obtener_conexion()
    try:
        fila = conexion.execute(
            """
            SELECT p.id, p.nombre, p.precio, c.nombre AS categoria
            FROM productos p
            JOIN categorias c ON c.id = p.categoria_id
            WHERE p.id = ?
            """,
            (id_producto,),
        ).fetchone()
        if fila is None:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        return _fila_a_producto(fila)
    finally:
        conexion.close()


@router.post("", status_code=201)
def IngresarProductos(
    datos: ProductosEntrada,
    usuario: dict = Depends(seguridad.obtener_usuario_actual),
):
    conexion = obtener_conexion()
    try:
        categoria_id = _resolver_categoria_id(conexion, datos)
        cursor = conexion.execute(
            "INSERT INTO productos (nombre, precio, categoria_id) VALUES (?, ?, ?)",
            (datos.nombre, datos.precio, categoria_id),
        )
        conexion.commit()
        nuevo_id = cursor.lastrowid
        fila = conexion.execute(
            """
            SELECT p.id, p.nombre, p.precio, c.nombre AS categoria
            FROM productos p
            JOIN categorias c ON c.id = p.categoria_id
            WHERE p.id = ?
            """,
            (nuevo_id,),
        ).fetchone()
        nuevo_producto = _fila_a_producto(fila)
        return {
            "Producto Creado": nuevo_producto,
            "creado_por": usuario["username"],
        }
    finally:
        conexion.close()


@router.put("/{id_producto}")
def ActualizarProductos(
    id_producto: int,
    datos: ProductosEntrada,
    usuario: dict = Depends(seguridad.obtener_usuario_actual),
):
    conexion = obtener_conexion()
    try:
        categoria_id = _resolver_categoria_id(conexion, datos)
        cursor = conexion.execute(
            """
            UPDATE productos
            SET nombre = ?, precio = ?, categoria_id = ?
            WHERE id = ?
            """,
            (datos.nombre, datos.precio, categoria_id, id_producto),
        )
        conexion.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        fila = conexion.execute(
            """
            SELECT p.id, p.nombre, p.precio, c.nombre AS categoria
            FROM productos p
            JOIN categorias c ON c.id = p.categoria_id
            WHERE p.id = ?
            """,
            (id_producto,),
        ).fetchone()
        return {"Producto actualizado": _fila_a_producto(fila)}
    finally:
        conexion.close()


@router.delete("/{id_producto}")
def EliminarProductos(
    id_producto: int,
    admin: dict = Depends(seguridad.requerir_admin),
):
    conexion = obtener_conexion()
    try:
        fila = conexion.execute(
            """
            SELECT p.id, p.nombre, p.precio, c.nombre AS categoria
            FROM productos p
            JOIN categorias c ON c.id = p.categoria_id
            WHERE p.id = ?
            """,
            (id_producto,),
        ).fetchone()
        if fila is None:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        conexion.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        conexion.commit()
        return {"Producto eliminado ": _fila_a_producto(fila)}
    finally:
        conexion.close()
