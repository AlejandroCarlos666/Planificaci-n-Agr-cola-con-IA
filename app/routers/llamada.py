from fastapi import APIRouter, HTTPException
from app.db import FAKE_DB
from app.ia_client_prove_v2 import llamar_modelo

# --- CALL LLM ---
router = APIRouter(prefix="/llamada-ia", tags=["llamada-ia"])

@router.post("/{plan_id}/ia")
def enviar_a_ia(plan_id: str):
    if plan_id not in FAKE_DB:
        raise HTTPException(status_code=404, detail="Planificación no encontrada")

    plan_data = FAKE_DB[plan_id]
    ia_response = llamar_modelo(plan_data)

    return {"plan_id": plan_id, "resultado": ia_response}