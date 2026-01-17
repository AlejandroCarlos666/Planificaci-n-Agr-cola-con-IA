from typing import List, Optional
from pydantic import BaseModel

class Cultivo(BaseModel):
    nombre: str
    requerimientos_agua: float  # m³/ha o litros/ha
    requerimientos_fertilizante: float  # kg/ha
    mano_obra_necesaria: int  # jornales/ha
    temporada_siembra: str  # primavera, verano, otoño, invierno
    rendimiento_estimado: Optional[float] = None  # toneladas/ha

class Restriccion(BaseModel):
    tipo: str  # rotación, recursos, suelo, etc.
    descripcion: str

class DatosGenerales(BaseModel):
    area_total: float  # hectáreas
    agua_disponible: float  # volumen total disponible (m³)
    fertilizante_disponible: float  # cantidad total disponible (kg)
    fertilizante_tipo: str 
    mano_obra_disponible: int  # número de jornales disponibles
    tipo_suelo: str  # arcilloso, arenoso, franco, etc.
    temporada: str  # estación actual
    objetivo: str  # maximizar rendimiento, maximizar ganancia, mantener salud del suelo

class PlanificacionRequest(BaseModel):
    datos: DatosGenerales
    cultivos_disponibles: List[Cultivo]
    restricciones: Optional[List[Restriccion]] = []
