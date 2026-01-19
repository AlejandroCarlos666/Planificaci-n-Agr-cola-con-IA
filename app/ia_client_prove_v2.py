import requests
from app.settings import HF_TOKEN, MODEL
from app.settings import HF_TOKEN, MODEL

HF_URL = "https://router.huggingface.co/v1/chat/completions"

def llamar_modelo(plan_data: dict) -> dict:
    if not HF_TOKEN:
        print("------| HF_TOKEN no está definido en .env")
    if not MODEL:
        print("------| MODELO no está definido en .env")

    prompt = f"Eres un planificador agrícola. Datos: {plan_data} , da la respuesta en español ."

    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Content-Type": "application/json"
    }

    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "Eres un experto en planificación agrícola."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 512,
    }

    response = requests.post(HF_URL, headers=headers, json=body)

    if response.status_code != 200:
        return {"error": response.text}

    data = response.json()
    # Extraer solo el texto generado
    try:
        return {"respuesta": data["choices"][0]["message"]["content"]}
    except Exception:
        return {"error": data}
