# Sistema Experto de Medicina Natural

Este proyecto es un sistema experto que recomienda plantas medicinales usando un motor de inferencia basado en reglas.

## Arquitectura del proyecto

```
sistema-experto/
│
├── backend/
│   ├── main.py
│   ├── modelos.py
│   ├── motor.py
│   ├── reglas.py
│   └── requirements.txt
│
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── api.js
│   └── components/
│       └── RecommendationCard.jsx
│
└── README.md
```

## Backend
- `backend/main.py`: aplicación FastAPI y endpoints REST.
- `backend/reglas.py`: colección de reglas de medicina natural.
- `backend/motor.py`: motor de inferencia con forward chaining.
- `backend/modelos.py`: modelos Pydantic para entrada y salida.
- `backend/requirements.txt`: dependencias del backend.

## Frontend
- `frontend/src/main.jsx`: punto de entrada de React.
- `frontend/src/App.jsx`: interfaz principal.
- `frontend/components/RecommendationCard.jsx`: componente de visualización de resultados.
- `frontend/src/api.js`: funciones de comunicación con la API.

## Ejecución

### Backend

1. Abrir terminal en `backend/`.
2. Crear un entorno virtual opcional:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar la API:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

El backend quedará disponible en `http://localhost:8000`.

### Frontend

1. Abrir terminal en `frontend/`.
2. Instalar dependencias:
   ```bash
   npm install
   ```
3. Ejecutar la aplicación React:
   ```bash
   npm run dev
   ```

El frontend quedará disponible en la URL que muestre Vite, por ejemplo `http://localhost:5173`.

## Flujo del sistema

1. El usuario selecciona síntomas y condiciones especiales en la interfaz.
2. El frontend envía la consulta al endpoint `/consultar`.
3. El backend valida los síntomas, procesa las reglas con forward chaining y devuelve recomendaciones y advertencias.
4. El frontend muestra resultados claros y advertencias médicas cuando corresponde.
