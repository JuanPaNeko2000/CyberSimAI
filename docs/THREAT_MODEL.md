# Modelo de amenazas

## Alcance

Este modelo cubre el dashboard local, la API HTTP, el motor de simulación, el detector y
la base SQLite. Se revisará cada vez que cambien límites de confianza o fuentes de datos.

## Activos

- Integridad de eventos, alertas y evidencia.
- Disponibilidad del servicio de simulación.
- Configuración del detector.
- Trazabilidad de ejecuciones.
- Código y cadena de suministro.

## Límites de confianza

1. Navegador local → API HTTP.
2. API → caso de uso.
3. Caso de uso → repositorio SQLite.
4. Configuración del proceso → aplicación.

## Amenazas y tratamiento

| Amenaza | Riesgo | Control actual | Pendiente antes de producción |
|---|---|---|---|
| Ejecución abusiva | Agotamiento de recursos | Límite por IP | Cuotas por usuario y cola |
| Solicitud desde sitio malicioso | Simulación no intencionada | Validación de `Origin` | CSRF token y sesión |
| Lectura o alteración de SQLite | Pérdida de integridad | Enlace solo local y permisos del SO | PostgreSQL, cifrado y RBAC |
| Clickjacking | Acciones engañosas | `X-Frame-Options` y CSP | Pruebas DAST |
| XSS almacenado | Ejecución en el navegador por datos manipulados | `textContent` y CSP sin inline | SAST/DAST continuo |
| Inyección SQL | Corrupción o extracción | Consultas parametrizadas | SAST continuo |
| Manipulación de configuración | Detector debilitado | Validación al iniciar | Secret manager y control de cambios |
| Condición de carrera en cuotas | Evasión del límite bajo concurrencia | Bloqueo del contador y prueba paralela | Límite distribuido al escalar |
| Dependencia comprometida | Ejecución de código | Núcleo sin dependencias externas | SBOM, firmas y escaneo de imágenes |
| Repudio de ejecución | Falta de atribución | Actor, rol, acción y correlación | Identidad corporativa y log inmutable |
| Robo de clave API | Acceso no autorizado | Clave solo en memoria y hash | Secret manager, OIDC, MFA y TLS |

## Decisión de exposición

**Estado actual: solo laboratorio local.** Ya existen autenticación básica, RBAC y registro
del actor, pero no debe enlazarse a `0.0.0.0` fuera de un contenedor aislado hasta implementar
OIDC/MFA, TLS, gestión de secretos, log inmutable, respaldos, retención y monitoreo.

## Uso seguro

Solo se permiten eventos sintéticos o datos autorizados y anonimizados. Un nuevo escenario
debe pasar revisión para confirmar que no contiene capacidades de explotación, persistencia,
evasión o movimiento lateral contra activos reales.
