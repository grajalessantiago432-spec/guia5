from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import crear_tablas, sembrar_datos
from router import auth
from router import categoria
from router import producto
from router import proveedor
from router import usuario


@asynccontextmanager
async def lifespan(app: FastAPI):
    crear_tablas()
    sembrar_datos()
    yield


app = FastAPI(
    title="API de la Tienda",
    description="CRUD de productos, categorias, proveedores y usuarios con autenticacion, autorizacion y persistencia SQLite",
    version="5.0.0",
    lifespan=lifespan,
)

# Se conservan los routers existentes de la Guía 3.
app.include_router(auth.router)
app.include_router(producto.router)
app.include_router(categoria.router)
app.include_router(proveedor.router)
app.include_router(usuario.router)


@app.get("/", tags=["Inicio"])
def inicio():
    return {"Mensaje": "Api Tienda"}
