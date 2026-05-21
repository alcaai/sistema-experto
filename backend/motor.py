from typing import List, Tuple

from models import Recomendacion


class Motor:
    def __init__(self, reglas: List[dict]):
        # Almacenamos el conjunto de reglas que el motor usará para inferir recomendaciones.
        self.reglas = reglas

    def evaluar(self, sintomas: List[str], condiciones: List[str]) -> Tuple[List[Recomendacion], List[str]]:
        """Aplica reglas usando forward chaining para producir recomendaciones y advertencias."""
        # Convertimos síntomas y condiciones en conjuntos para evaluación rápida.
        hechos = set(sintomas)
        condiciones_actuales = set(condiciones)

        recomendaciones: List[Recomendacion] = []
        advertencias: List[str] = []

        # Recorremos cada regla y verificamos si se cumple con los hechos disponibles.
        for regla in self.reglas:
            if self._aplica_regla(regla, hechos):
                recomendacion = self._crear_recomendacion(regla)

                # Si la regla contiene restricciones que coinciden con condiciones actuales,
                # se genera una advertencia en lugar de una recomendación directa.
                if self._tiene_restriccion(regla["restricciones"], condiciones_actuales):
                    advertencias.append(self._armar_advertencia(regla, condiciones_actuales))
                else:
                    recomendaciones.append(recomendacion)

        return recomendaciones, advertencias

    def _aplica_regla(self, regla: dict, hechos: set) -> bool:
        # Una regla se aplica únicamente si todos los síntomas de la regla están presentes.
        return all(sintoma in hechos for sintoma in regla["sintomas"])

    def _tiene_restriccion(self, restricciones: List[str], condiciones: set) -> bool:
        # Devuelve True si existe alguna coincidencia entre las restricciones de la regla
        # y las condiciones médicas actuales del usuario.
        return bool(set(restricciones) & condiciones)

    def _crear_recomendacion(self, regla: dict) -> Recomendacion:
        # Mapea la regla a un modelo de salida para el API.
        return Recomendacion(
            planta=regla["planta"],
            uso=regla["uso"],
            descripcion=regla["descripcion"],
            restricciones=regla.get("restricciones", []),
        )

    def _armar_advertencia(self, regla: dict, condiciones: set) -> str:
        # Construye un mensaje de advertencia a partir de las condiciones vinculadas a la regla.
        restricciones = set(regla["restricciones"]) & condiciones
        return (
            f"La planta {regla['planta']} no es recomendable con {', '.join(sorted(restricciones))}."
        )
