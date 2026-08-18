# Matriz inicial de controles de seguridad

Esta matriz registra intención, implementación y evidencia. Es una ayuda para auditoría,
no una declaración de certificación. La aplicabilidad final depende del contexto, riesgos,
legislación y alcance del SGSI de la organización.

| Práctica | Referencia orientativa | Implementación | Evidencia | Estado |
|---|---|---|---|---|
| Gestión de riesgos | ISO/IEC 27001:2022; NIST CSF 2.0 Govern | Modelo de amenazas y límites de confianza | `THREAT_MODEL.md` | Parcial |
| Desarrollo seguro | ISO 27001 Anexo A 8.25; NIST SSDF; CIS 16 | SOLID, validación, pruebas y revisión incremental | `src/`, `tests/` | En curso |
| Registro de eventos | ISO 27001 A.8.15; CIS 8 | Eventos, alertas, correlación y versión | SQLite y repositorio | Parcial |
| Seguridad de red | ISO 27001 A.8.20; CIS 12/13 | Servicio enlazado a loopback | configuración `host` | Laboratorio |
| Prevención de abuso | OWASP API Security | Límite de simulaciones por IP | `rate_limiter.py` | Implementado |
| Seguridad del navegador | OWASP ASVS | CSP, anti-frame, no-sniff, no-referrer | respuestas HTTP | Implementado |
| Prevención de XSS | OWASP ASVS | CSP sin código inline y renderizado con `textContent` | dashboard y prueba | Implementado |
| Divulgación de plataforma | OWASP ASVS | Cabecera Server sin versión de Python | servidor HTTP | Implementado |
| Concurrencia del límite | CIS 16; OWASP API Security | Exclusión mutua al contar solicitudes | prueba concurrente | Implementado |
| Mínimo privilegio | ISO 27001 A.8.2; CIS 6 | Contenedor sin usuario root | `Dockerfile` | Parcial |
| Gestión de configuración | ISO 27001 A.8.9; CIS 4 | Variables validadas y ejemplo sin secretos | `config.py`, `.env.example` | Parcial |
| Continuidad y recuperación | ISO 27001 A.8.13/8.14; CIS 11 | Aún no implementado | — | Pendiente |
| Identidad y acceso | ISO 27001 A.5.15–5.18; CIS 5/6 | Claves opacas, roles y autorización | código y pruebas RBAC | Parcial |
| Responsabilidad de acciones | ISO 27001 A.8.15; CIS 8 | Actor, rol, acción y correlación | `audit_actions` | Parcial |
| Vulnerabilidades | ISO 27001 A.8.8; CIS 7 | Pruebas actuales; falta SCA/SAST/DAST | pruebas | Parcial |
| Respuesta a incidentes | ISO 27001 A.5.24–5.28; CIS 17 | Aún no implementado | — | Pendiente |

## Criterio de avance

Un control solo cambia a “implementado” cuando tiene propietario, prueba repetible,
evidencia conservada y procedimiento de revisión. La certificación ISO/IEC 27001 requiere
un SGSI organizacional y evaluación formal; el repositorio por sí solo no la concede.
