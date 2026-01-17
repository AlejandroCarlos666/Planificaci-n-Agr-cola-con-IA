"""
Ejemplo : 

def llamar_modelo(prompt: str) -> dict:
    
    # Simula la llamada a un modelo de IA con un prompt.
    # En producción, aquí iría la llamada real a la API externa.

    # Respuesta simulada
    return {
        "respuesta_modelo": [
            {
                "cultivo": "maíz",
                "area_asignada": 50,
                "epoca_siembra": "primavera",
                "recursos_requeridos": {
                    "agua": 2000,
                    "fertilizante": 500,
                    "mano_obra": 20
                },
                "justificacion": "Se eligió maíz por alto rendimiento y disponibilidad de agua."
            },
            {
                "cultivo": "frijol",
                "area_asignada": 70,
                "epoca_siembra": "verano",
                "recursos_requeridos": {
                    "agua": 1500,
                    "fertilizante": 300,
                    "mano_obra": 25
                },
                "justificacion": "Frijol mejora la rotación y requiere menos fertilizante."
            }
        ]
    }
"""