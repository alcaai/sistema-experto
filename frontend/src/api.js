const API_URL = 'http://localhost:8000';

export async function obtenerSintomas() {
  const response = await fetch(`${API_URL}/sintomas`);
  if (!response.ok) {
    throw new Error('Error al cargar los síntomas.');
  }
  return response.json();
}

export async function consultarRecomendaciones(payload) {
  const response = await fetch(`${API_URL}/consultar`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    const errorResponse = await response.json().catch(() => null);
    const fallback = await response.text().catch(() => 'Error al consultar la API.');
    throw new Error((errorResponse?.detail ?? fallback) || 'Error al consultar la API.');
  }

  return response.json();
}
