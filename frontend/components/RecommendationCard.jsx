function RecommendationCard({ recomendacion }) {
  return (
    <article className="recomendacion-card">
      <h3>{recomendacion.planta}</h3>
      <p>{recomendacion.descripcion}</p>
      <p><strong>Uso:</strong> {recomendacion.uso}</p>
      {recomendacion.restricciones.length > 0 && (
        <p className="restricciones"><strong>Restricciones:</strong> {recomendacion.restricciones.join(', ')}</p>
      )}
    </article>
  );
}

export default RecommendationCard;
