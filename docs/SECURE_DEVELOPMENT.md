# Manual de desarrollo seguro

## Reglas obligatorias

1. Ningún escenario puede tocar una IP, dominio o credencial real.
2. Todo dato externo se valida al cruzar el límite de confianza.
3. Las consultas utilizan parámetros; nunca concatenación SQL.
4. Los secretos no se guardan en Git, imágenes ni archivos de ejemplo.
5. Cada cambio de seguridad incluye pruebas positivas, negativas y de abuso.
6. Las alertas deben ser explicables y conservar evidencia y versión.
7. Una dependencia nueva requiere justificación, versión fijada y análisis de vulnerabilidad.
8. Los fallos no deben revelar rutas, secretos, consultas o trazas al cliente.
9. Los datos de API se insertan en la interfaz mediante `textContent`, no `innerHTML`.
10. Una excepción a la CSP requiere modelo de amenaza, justificación y prueba.

## Revisión antes de integrar

- ¿Cambió el modelo de amenazas?
- ¿Se incorporaron datos personales o sensibles?
- ¿Cambió la superficie de red?
- ¿Hay autorización explícita para la simulación?
- ¿Existen pruebas de límites y casos negativos?
- ¿Se actualizó la matriz de controles?
- ¿Existe estrategia de reversión y migración?

## Clasificación provisional

- Eventos sintéticos: uso interno.
- Configuración: confidencial si contiene topología o identificadores.
- Alertas y evidencia corporativa futura: confidencial/restringida.
- Credenciales y claves: secretas; únicamente en un gestor de secretos.
