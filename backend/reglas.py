from typing import List


def cargar_reglas() -> List[dict]:
    """Define y devuelve las reglas que usa el motor de inferencia.

    Cada regla contiene:
    - síntomas: lista de síntomas necesarios para activar la regla.
    - planta: nombre de la planta o preparación sugerida.
    - uso: indicaciones de cómo usar la planta.
    - descripcion: explicación breve del beneficio.
    - restricciones: condiciones médicas para las cuales no es recomendable.
    """
    return [
        {
            "sintomas": ["tos", "dolor de garganta"],
            "planta": "Jengibre con miel",
            "uso": "Infusión caliente, 2 veces al día.",
            "descripcion": "Ayuda a calmar la garganta inflamada y fortalecer las defensas.",
            "restricciones": ["embarazada", "alergias"],
        },
        {
            "sintomas": ["insomnio", "nerviosismo"],
            "planta": "Valeriana",
            "uso": "Infusión suave antes de dormir.",
            "descripcion": "Promueve la relajación y mejora la calidad del sueño.",
            "restricciones": ["embarazada", "hipertension"],
        },
        {
            "sintomas": ["cefalea", "ansiedad"],
            "planta": "Lavanda",
            "uso": "Aromaterapia o baño relajante.",
            "descripcion": "Reduce la tensión y el estrés sin efectos estimulantes.",
            "restricciones": ["embarazada"],
        },
        {
            "sintomas": ["acidez", "indigestión"],
            "planta": "Manzanilla",
            "uso": "Infusión después de las comidas.",
            "descripcion": "Favorece la digestión y disminuye la irritación estomacal.",
            "restricciones": [],
        },
        {
            "sintomas": ["acidez"],
            "planta": "Manzanilla",
            "uso": "Infusión caliente después de comer.",
            "descripcion": "Alivia el malestar estomacal y reduce la acidez.",
            "restricciones": [],
        },
        {
            "sintomas": ["inflamación", "dolor muscular"],
            "planta": "Árnica tópica",
            "uso": "Aplicar directamente sobre la zona afectada.",
            "descripcion": "Calma el dolor local y reduce la inflamación.",
            "restricciones": ["embarazada", "lactancia"],
        },
        {
            "sintomas": ["tos", "flema"],
            "planta": "Eucalipto",
            "uso": "Infusión tibia o inhalación vaporal.",
            "descripcion": "Ayuda a limpiar las vías respiratorias y facilita la expectoración.",
            "restricciones": ["embarazada", "diabetes"],
        },
        {
            "sintomas": ["tos"],
            "planta": "Miel y limón",
            "uso": "Mezclar una cucharada de miel con jugo de limón en agua tibia.",
            "descripcion": "Suaviza la garganta irritada y ayuda a calmar la tos seca.",
            "restricciones": ["alergias"],
        },
        {
            "sintomas": ["indigestión"],
            "planta": "Anís",
            "uso": "Infusión ligera después de las comidas.",
            "descripcion": "Favorece el alivio digestivo y reduce la sensación de pesadez.",
            "restricciones": ["embarazada"],
        },
        {
            "sintomas": ["insomnio"],
            "planta": "Melisa",
            "uso": "Infusión suave antes de dormir.",
            "descripcion": "Ayuda a relajar el sistema nervioso y mejorar el sueño.",
            "restricciones": [],
        },
    ]


def obtener_sintomas_validos(reglas: List[dict]) -> set:
    """Extrae todos los síntomas utilizados en las reglas para validación.

    Se utiliza para construir un conjunto de síntomas válidos que el backend
    puede aceptar en la consulta del frontend.
    """
    sintomas = set()
    for regla in reglas:
        sintomas.update(regla["sintomas"])
    return sintomas
