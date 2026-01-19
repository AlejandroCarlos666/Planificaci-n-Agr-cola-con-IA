from fastapi import FastAPI
from app.routers import planificacion ,llamada

app = FastAPI(title="Prototipo Planificación Agrícola" , description="API para la planificación agrícola utilizando modelos de lenguaje.")

# Registrar router
app.include_router(planificacion.router)
app.include_router(llamada.router)

@app.get("/")
def root():
    return {"mensaje": "Bienvenido al prototipo de planificación agrícola"}
