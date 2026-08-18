# Arquitectura de CyberSimAI

## Objetivo

CyberSimAI es un laboratorio defensivo. Genera telemetría sintética, aplica detectores
explicables y produce alertas auditables. Esta versión no interactúa con objetivos de
red ni ejecuta cargas ofensivas.

## Capas

- `domain`: entidades inmutables y contratos. No depende de infraestructura.
- `simulator`: adaptadores que generan eventos sintéticos.
- `detection`: implementaciones intercambiables de detección.
- `presentation`: serialización de resultados.
- `infrastructure`: persistencia SQLite intercambiable.
- `web`: adaptador HTTP y dashboard local.
- `security`: autenticación, autorización y control de abuso.
- `application`: casos de uso y coordinación.
- `__main__`: raíz de composición y configuración concreta.

## Aplicación de SOLID

1. **Responsabilidad única:** modelos, generación, detección y presentación viven separados.
2. **Abierto/cerrado:** se agregan escenarios y detectores implementando contratos, sin
   modificar el caso de uso.
3. **Sustitución de Liskov:** cualquier implementación que respete los `Protocol` puede
   sustituir a los adaptadores actuales.
4. **Segregación de interfaces:** cada contrato expone una sola operación cohesionada.
5. **Inversión de dependencias:** `RunSimulation` depende de abstracciones del dominio.

## Identidad

Los roles y permisos pertenecen al dominio. El mecanismo de clave API pertenece a seguridad
y el adaptador HTTP solamente solicita autenticación y autorización. Las ejecuciones
auditadas reciben el actor ya autenticado y conservan su nombre, rol, acción y correlación.

## Límites de seguridad

- Solo datos sintéticos o previamente anonimizados.
- Nunca se reciben credenciales reales.
- No existen funciones de explotación o escaneo de red.
- Todo detector incluye versión, evidencia y explicación.
- Antes de conectar fuentes corporativas se requieren RBAC, cifrado, retención y auditoría.

## Siguiente evolución

Agregar un repositorio de eventos, API autenticada y bitácora inmutable mediante nuevos
puertos. La persistencia local y la API de laboratorio ya están implementadas; antes de
exponerlas en una red corporativa se debe incorporar autenticación y autorización.

## Composición de escenarios y detectores

`ScenarioSuite` combina generadores que cumplen `EventSimulator`. `CompositeDetector`
materializa los eventos una vez y los entrega a cada implementación de `ThreatDetector`.
Agregar una detección nueva no exige modificar las existentes ni el caso de uso.

La suite actual genera actividad normal, fallos de autenticación y conexiones a múltiples
puertos. La actividad normal actúa como control negativo: debe atravesar el sistema sin
producir alerta.
