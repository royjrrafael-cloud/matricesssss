from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.routers import auth, matrices, usuarios

app = FastAPI(
    title="API de multiplicación de matrices",
    description="Evaluación de Unidad II - Lenguajes de Programación II",
    version="1.0.0",
)


@app.exception_handler(RequestValidationError)
async def errores_de_validacion(request: Request, exc: RequestValidationError):
    mensajes = []
    for e in exc.errors():
        campo = ".".join(str(p) for p in e["loc"] if p != "body")
        texto = e["msg"].removeprefix("Value error, ")
        mensajes.append(f"{campo}: {texto}" if campo else texto)
    return JSONResponse(status_code=422, content={"detail": mensajes})


@app.get("/", include_in_schema=False)
def inicio():
    return {"mensaje": "API activa. Documentación en /docs"}


app.include_router(auth.router)
app.include_router(matrices.router)
app.include_router(usuarios.router)
