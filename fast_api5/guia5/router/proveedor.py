from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/proveedores", tags=["Proveedores"])


class ProveedorEntrada(BaseModel):
    nombre: str
    telefono: str


proveedores = [
    {"id": 1, "nombre": "Tech Colombia", "telefono": "3001234567"},
    {"id": 2, "nombre": "CompuStore", "telefono": "3017654321"},
]


@router.get("")
def listar_proveedores():
    return proveedores


@router.get("/{proveedor_id}")
def obtener_proveedor(proveedor_id: int):
    for proveedor in proveedores:
        if proveedor["id"] == proveedor_id:
            return proveedor
    raise HTTPException(status_code=404, detail="Proveedor no encontrado")


@router.post("", status_code=201)
def ingresar_proveedor(datos: ProveedorEntrada):
    nuevo_id = max((p["id"] for p in proveedores), default=0) + 1

    nuevo_proveedor = {
        "id": nuevo_id,
        "nombre": datos.nombre,
        "telefono": datos.telefono,
    }

    proveedores.append(nuevo_proveedor)

    return {"Proveedor creado": nuevo_proveedor}


@router.put("/{proveedor_id}")
def actualizar_proveedor(proveedor_id: int, datos: ProveedorEntrada):
    for proveedor in proveedores:
        if proveedor["id"] == proveedor_id:
            proveedor["nombre"] = datos.nombre
            proveedor["telefono"] = datos.telefono
            return {"Proveedor actualizado": proveedor}

    raise HTTPException(status_code=404, detail="Proveedor no encontrado")


@router.delete("/{proveedor_id}")
def eliminar_proveedor(proveedor_id: int):
    for proveedor in proveedores:
        if proveedor["id"] == proveedor_id:
            proveedores.remove(proveedor)
            return {"Proveedor eliminado": proveedor}

    raise HTTPException(status_code=404, detail="Proveedor no encontrado")
