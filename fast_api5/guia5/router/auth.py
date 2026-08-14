import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel

import seguridad
from database import obtener_conexion

router = APIRouter(prefix="/auth", tags=["Autenticacion"])


class RegistroEntrada(BaseModel):
    username: str
    nombre: str
    password: str


@router.post("/login")
def login(datos: OAuth2PasswordRequestForm = Depends()):
    """Inicia sesión y devuelve un token JWT."""
    usuario = seguridad.buscar_usuario(datos.username)

    if usuario is None or not seguridad.verificar_password(
        datos.password,
        usuario["password"],
    ):
        raise HTTPException(
            status_code=401,
            detail="Usuario o contraseña incorrectos",
        )

    token = seguridad.crear_token(usuario["username"])
    return {"access_token": token, "token_type": "bearer"}


@router.post("/registro", status_code=201)
def registrar_usuario(datos: RegistroEntrada):
    """Registra un nuevo usuario con rol cliente y contraseña hasheada."""
    conexion = obtener_conexion()
    try:
        nuevo_hash = seguridad.hashear_password(datos.password)
        cursor = conexion.execute(
            "INSERT INTO usuarios (username, nombre, password, rol) VALUES (?, ?, ?, ?)",
            (datos.username, datos.nombre, nuevo_hash, "cliente"),
        )
        conexion.commit()
    except sqlite3.IntegrityError:
        conexion.rollback()
        raise HTTPException(status_code=400, detail="El usuario ya existe")
    finally:
        conexion.close()

    return {
        "mensaje": "Usuario registrado",
        "username": datos.username,
        "rol": "cliente",
    }


@router.get("/yo")
def quien_soy(usuario: dict = Depends(seguridad.obtener_usuario_actual)):
    """Muestra el usuario asociado al token JWT."""
    return {
        "username": usuario["username"],
        "rol": usuario["rol"],
    }
