from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models import RecomendacionResponse, SintomasRequest
from reglas import cargar_reglas, obtener_sintomas_validos
from motor import Motor

# Inicializa la aplicación FastAPI con metadatos del proyecto.
app = FastAPI(
    title="Sistema Experto de Medicina Natural",
    description="API REST que recomienda plantas medicinales con un motor de inferencia basado en reglas.",
    version="1.0.0",
)

# Agrega CORS para permitir peticiones desde el frontend local.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Carga las reglas del sistema experto y construye el motor de inferencia.
reglas = cargar_reglas()
motor = Motor(reglas)

# Genera el conjunto de síntomas válidos que el backend acepta.
sintomas_validos = obtener_sintomas_validos(reglas)


@app.get("/sintomas", response_model=list[str])
def listar_sintomas():
    """Endpoint que devuelve los síntomas disponibles para la UI."""
    return sorted(sintomas_validos)


@app.post("/consultar", response_model=RecomendacionResponse)
def consultar(request: SintomasRequest):
    """Endpoint que procesa la consulta y devuelve recomendaciones o advertencias."""
    # Valida que el usuario haya enviado al menos un síntoma.
    if not request.sintomas:
        raise HTTPException(status_code=400, detail="Debe ingresar al menos un síntoma.")

    # Valida que todos los síntomas pertenezcan al catálogo definido.
    invalidos = [s for s in request.sintomas if s not in sintomas_validos]
    if invalidos:
        raise HTTPException(
            status_code=400,
            detail=f"Síntomas no válidos: {', '.join(invalidos)}.",
        )

    # Evalúa las reglas del motor y devuelve resultados estructurados.
    recomendaciones, advertencias = motor.evaluar(request.sintomas, request.condiciones)
    return RecomendacionResponse(recomendaciones=recomendaciones, advertencias=advertencias)
