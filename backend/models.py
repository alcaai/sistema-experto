from pydantic import BaseModel, Field
from typing import List


class SintomasRequest(BaseModel):
    """Modelo de solicitud para la API de consulta.

    Contiene los síntomas que reporta el usuario y las condiciones especiales
    que afectan la selección de plantas medicinales.
    """

    sintomas: List[str] = Field(..., description="Lista de síntomas reportados por el usuario.")
    condiciones: List[str] = Field(
        default_factory=list,
        description="Condiciones médicas o restricciones especiales que el usuario debe considerar.",
    )


class Recomendacion(BaseModel):
    """Modelo de recomendación de planta medicinal."""

    planta: str
    uso: str
    descripcion: str
    restricciones: List[str] = Field(
        default_factory=list,
        description="Restricciones médicas asociadas con esta planta.",
    )


class RecomendacionResponse(BaseModel):
    """Respuesta de la API que agrupa recomendaciones y advertencias."""

    recomendaciones: List[Recomendacion]
    advertencias: List[str] = Field(
        default_factory=list,
        description="Mensajes de advertencia cuando una planta no es segura para las condiciones dadas.",
    )
