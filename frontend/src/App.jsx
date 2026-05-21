import { useEffect, useState } from 'react';
import RecommendationCard from '../components/RecommendationCard.jsx';
import { consultarRecomendaciones, obtenerSintomas } from './api.js';
import './App.css';

const condicionesDisponibles = [
  { value: 'embarazada', label: 'Embarazada' },
  { value: 'hipertension', label: 'Hipertensión' },
  { value: 'diabetes', label: 'Diabetes' },
  { value: 'alergias', label: 'Alergias' },
];

function App() {
  const [sintomas, setSintomas] = useState([]);
  const [sintomasSeleccionados, setSintomasSeleccionados] = useState([]);
  const [condiciones, setCondiciones] = useState([]);
  const [recomendaciones, setRecomendaciones] = useState([]);
  const [advertencias, setAdvertencias] = useState([]);
  const [error, setError] = useState('');
  const [cargando, setCargando] = useState(false);
  const [consultado, setConsultado] = useState(false);

  useEffect(() => {
    obtenerSintomas()
      .then(setSintomas)
      .catch(() => {
        setError('No se pudo cargar los síntomas. Verifique que el backend esté en ejecución.');
      });
  }, []);

  const onSintomasChange = (event) => {
    const value = event.target.value;
    setSintomasSeleccionados((prev) =>
      prev.includes(value) ? prev.filter((item) => item !== value) : [...prev, value],
    );
  };

  const onCondicionesChange = (event) => {
    const value = event.target.value;
    setCondiciones((prev) =>
      prev.includes(value) ? prev.filter((item) => item !== value) : [...prev, value],
    );
  };

  const handleConsultar = async () => {
    setError('');
    setAdvertencias([]);
    setRecomendaciones([]);
    setConsultado(false);

    if (sintomasSeleccionados.length === 0) {
      setError('Selecciona al menos un síntoma para consultar.');
      return;
    }

    setCargando(true);
    try {
      const result = await consultarRecomendaciones({
        sintomas: sintomasSeleccionados,
        condiciones,
      });
      setRecomendaciones(result.recomendaciones);
      setAdvertencias(result.advertencias);
      setConsultado(true);
    } catch (err) {
      setError(err.message ?? 'Error al consultar el backend.');
    } finally {
      setCargando(false);
    }
  };

  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <p className="eyebrow">Sistema Experto</p>
          <h1>Medicina Natural</h1>
          <p className="subtitle">
            Selecciona síntomas y condiciones para recibir recomendaciones de plantas medicinales.
          </p>
        </div>
      </header>

      <main className="app-main">
        <section className="panel formulario-panel">
          <h2>Diagnóstico</h2>

          <div className="label">Síntomas</div>
          <div className="sintomas-grid">
            {sintomas.map((sintoma) => (
              <label className="sintoma-label" key={sintoma}>
                <input
                  type="checkbox"
                  value={sintoma}
                  checked={sintomasSeleccionados.includes(sintoma)}
                  onChange={onSintomasChange}
                />
                {sintoma}
              </label>
            ))}
          </div>

          <div className="condiciones-grid">
            {condicionesDisponibles.map((condicion) => (
              <label className="checkbox-label" key={condicion.value}>
                <input
                  type="checkbox"
                  value={condicion.value}
                  checked={condiciones.includes(condicion.value)}
                  onChange={onCondicionesChange}
                />
                {condicion.label}
              </label>
            ))}
          </div>

          <button className="boton" onClick={handleConsultar} disabled={cargando}>
            {cargando ? 'Consultando...' : 'Obtener recomendación'}
          </button>

          {error && <p className="mensaje error">{error}</p>}
        </section>

        <section className="panel resultados-panel">
          <h2>Resultados</h2>

          {advertencias.length > 0 && (
            <div className="mensaje advertencia">
              <strong>Advertencias médicas:</strong>
              <ul>
                {advertencias.map((texto) => (
                  <li key={texto}>{texto}</li>
                ))}
              </ul>
            </div>
          )}

          {!consultado && !error && (
            <p className="mensaje neutro">Selecciona síntomas y consulta para ver recomendaciones.</p>
          )}

          {consultado && recomendaciones.length === 0 && advertencias.length === 0 && !error && (
            <p className="mensaje neutro">No se encontraron recomendaciones para los síntomas seleccionados.</p>
          )}

          {consultado && recomendaciones.length > 0 && (
            <div className="recomendaciones-hero">
              <div className="plant-character" aria-hidden="true">
                <div className="speech-bubble">
                  <p>Hola, soy tu planta guía 🌿<br />Te cuento las mejores recomendaciones.</p>
                </div>
                <img
                  className="plant-image"
                  src="/images/plant-happy.svg"
                  alt="Planta feliz"
                  loading="lazy"
                />
              </div>
              <div>
                <p className="recomendaciones-title">Recomendaciones</p>
                <p className="recomendaciones-subtitle">Estas plantas pueden ayudarte según los síntomas seleccionados.</p>
              </div>
            </div>
          )}

          <div className="recomendaciones-lista">
            {recomendaciones.map((recomendacion) => (
              <RecommendationCard key={recomendacion.planta} recomendacion={recomendacion} />
            ))}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
