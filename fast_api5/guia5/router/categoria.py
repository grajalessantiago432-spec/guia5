import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

import seguridad
from database import obtener_conexion

router = APIRouter(prefix="/categoria", tags=["Categorias"])


class CategoriaEntrada(BaseModel):
    nombre: str


@router.get("")
def listar_categorias():
    conexion = obtener_conexion()
    try:
        filas = conexion.execute(
            "SELECT id, nombre FROM categorias ORDER BY id"
        ).fetchall()
        return [dict(fila) for fila in filas]
    finally:
        conexion.close()


@router.get("/{categoria_id}")
def obtener_categoria(categoria_id: int):
    conexion = obtener_conexion()
    try:
        fila = conexion.execute(
            "SELECT id, nombre FROM categorias WHERE id = ?",
            (categoria_id,),
        ).fetchone()
        if fila is None:
            raise HTTPException(status_code=404, detail="Categoria no encontrada")
        return dict(fila)
    finally:
        conexion.close()


@router.post("", status_code=201)
def crear_categoria(
    categoria: CategoriaEntrada,
    usuario: dict = Depends(seguridad.obtener_usuario_actual),
):
    conexion = obtener_conexion()
    try:
        cursor = conexion.execute(
            "INSERT INTO categorias (nombre) VALUES (?)",
            (categoria.nombre,),
        )
        conexion.commit()
        return {"id": cursor.lastrowid, "nombre": categoria.nombre}
    except sqlite3.IntegrityError:
        conexion.rollback()
        raise HTTPException(status_code=400, detail="La categoria ya existe")
    finally:
        conexion.close()


@router.put("/{categoria_id}")
def actualizar_categoria(
    categoria_id: int,
    categoria: CategoriaEntrada,
    usuario: dict = Depends(seguridad.obtener_usuario_actual),
):
    conexion = obtener_conexion()
    try:
        try:
            cursor = conexion.execute(
                "UPDATE categorias SET nombre = ? WHERE id = ?",
                (categoria.nombre, categoria_id),
            )
            conexion.commit()
        except sqlite3.IntegrityError:
            conexion.rollback()
            raise HTTPException(status_code=400, detail="La categoria ya existe")

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Categoria no encontrada")

        fila = conexion.execute(
            "SELECT id, nombre FROM categorias WHERE id = ?",
            (categoria_id,),
        ).fetchone()
        return dict(fila)
    finally:
        conexion.close()


@router.delete("/{categoria_id}")
def eliminar_categoria(
    categoria_id: int,
    admin: dict = Depends(seguridad.requerir_admin),
):
    conexion = obtener_conexion()
    try:
        try:
            cursor = conexion.execute(
                "DELETE FROM categorias WHERE id = ?",
                (categoria_id,),
            )
            conexion.commit()
        except sqlite3.IntegrityError:
            conexion.rollback()
            raise HTTPException(
                status_code=400,
                detail="No se puede eliminar la categoria porque tiene productos asociados",
            )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Categoria no encontrada")

        return {"mensaje": "Categoria eliminada"}
    finally:
        conexion.close()


@router.get("/{categoria_id}/productos")
def obtener_categoria_con_productos(categoria_id: int):
    conexion = obtener_conexion()
    try:
        categoria = conexion.execute(
            "SELECT id, nombre FROM categorias WHERE id = ?",
            (categoria_id,),
        ).fetchone()
        if categoria is None:
            raise HTTPException(status_code=404, detail="Categoria no encontrada")

        filas = conexion.execute(
            """
            SELECT p.id, p.nombre, p.precio, c.nombre AS categoria
            FROM productos p
            JOIN categorias c ON c.id = p.categoria_id
            WHERE c.id = ?
            ORDER BY p.id
            """,
            (categoria_id,),
        ).fetchall()

        return {
            "id": categoria["id"],
            "nombre": categoria["nombre"],
            "productos": [
                {
                    "id": fila["id"],
                    "nombre": fila["nombre"],
                    "precio": fila["precio"],
                    "categoria": fila["categoria"],
                }
                for fila in filas
            ],
        }
    finally:
        conexion.close()
