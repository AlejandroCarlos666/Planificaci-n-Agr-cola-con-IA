from fastapi import APIRouter, HTTPException
import uuid
from typing import Dict
from app.schemas import PlanificacionRequest
from app.db import FAKE_DB

router = APIRouter(prefix="/planificacion", tags=["planificacion"])

# --- CREATE ---
@router.post("/", response_model=dict)
def crear_planificacion(request: PlanificacionRequest):
    plan_id = str(uuid.uuid4())
    FAKE_DB[plan_id] = request.model_dump()
    return {"plan_id": plan_id, "mensaje": "Planificación creada exitosamente"}

# --- READ ALL ---
@router.get("/", response_model=Dict[str, dict])
def listar_planificaciones():
    return FAKE_DB

# --- READ ONE ---
@router.get("/{plan_id}", response_model=dict)
def obtener_planificacion(plan_id: str):
    if plan_id not in FAKE_DB:
        raise HTTPException(status_code=404, detail="Planificación no encontrada")
    return FAKE_DB[plan_id]

# --- UPDATE ---
@router.put("/{plan_id}", response_model=dict)
def actualizar_planificacion(plan_id: str, request: PlanificacionRequest):
    if plan_id not in FAKE_DB:
        raise HTTPException(status_code=404, detail="Planificación no encontrada")
    FAKE_DB[plan_id] = request.model_dump()
    return {"plan_id": plan_id, "mensaje": "Planificación actualizada exitosamente"}

# --- DELETE ---
@router.delete("/{plan_id}", response_model=dict)
def eliminar_planificacion(plan_id: str):
    if plan_id not in FAKE_DB:
        raise HTTPException(status_code=404, detail="Planificación no encontrada")
    del FAKE_DB[plan_id]
    return {"plan_id": plan_id, "mensaje": "Planificación eliminada exitosamente"}
