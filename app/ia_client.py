import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
MODEL = os.getenv("MODELO")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def llamar_modelo(plan_data: dict) -> dict:
    """
    Envía un prompt hardcodeado con los datos de la planificación
    al modelo de IA vía OpenRouter.
    """
    # Construcción del prompt hardcodeado
    prompt = f"""
    Eres un planificador agrícola para una cooperativa.
    Datos generales:
    - Área total: {plan_data['datos']['area_total']} ha
    - Agua disponible: {plan_data['datos']['agua_disponible']} m³
    - Fertilizante disponible: {plan_data['datos']['fertilizante_disponible']} kg ({plan_data['datos']['fertilizante_tipo']})
    - Mano de obra disponible: {plan_data['datos']['mano_obra_disponible']} jornales
    - Tipo de suelo: {plan_data['datos']['tipo_suelo']}
    - Temporada: {plan_data['datos']['temporada']}
    - Objetivo: {plan_data['datos']['objetivo']}

    Cultivos disponibles:
    {", ".join([c['nombre'] for c in plan_data['cultivos_disponibles']])}

    Restricciones:
    {", ".join([r['descripcion'] for r in plan_data['restricciones']]) if plan_data['restricciones'] else "Ninguna"}

    Devuelve un plan en formato JSON con:
    [ {{cultivo, area_asignada, epoca_siembra, recursos_requeridos, justificacion}} ]
    """

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "Eres un experto en planificación agrícola."},
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=body)

    if response.status_code != 200:
        return {"error": response.text}

    return response.json()
