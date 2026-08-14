from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


class UsuarioEntrada(BaseModel):
    nombre: str
    correo: str


usuarios = [
    {"id": 1, "nombre": "Luis", "correo": "luis@gmail.com"},
    {"id": 2, "nombre": "Carlos", "correo": "carlos@gmail.com"},
]


@router.get("")
def listar_usuarios():
    return usuarios


@router.get("/{usuario_id}")
def obtener_usuario(usuario_id: int):
    for usuario in usuarios:
        if usuario["id"] == usuario_id:
            return usuario
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


@router.post("", status_code=201)
def ingresar_usuario(datos: UsuarioEntrada):
    nuevo_id = max((u["id"] for u in usuarios), default=0) + 1

    nuevo_usuario = {
        "id": nuevo_id,
        "nombre": datos.nombre,
        "correo": datos.correo,
    }

    usuarios.append(nuevo_usuario)

    return {"Usuario creado": nuevo_usuario}


@router.put("/{usuario_id}")
def actualizar_usuario(usuario_id: int, datos: UsuarioEntrada):
    for usuario in usuarios:
        if usuario["id"] == usuario_id:
            usuario["nombre"] = datos.nombre
            usuario["correo"] = datos.correo
            return {"Usuario actualizado": usuario}

    raise HTTPException(status_code=404, detail="Usuario no encontrado")


@router.delete("/{usuario_id}")
def eliminar_usuario(usuario_id: int):
    for usuario in usuarios:
        if usuario["id"] == usuario_id:
            usuarios.remove(usuario)
            return {"Usuario eliminado": usuario}

    raise HTTPException(status_code=404, detail="Usuario no encontrado")
