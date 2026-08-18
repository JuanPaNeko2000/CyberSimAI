# Ruta para entender CyberSimAI

## Objetivo

Comprender el sistema por flujo de negocio, no memorizar archivos. Complete cada etapa
ejecutando el código, leyendo una pieza pequeña y respondiendo las preguntas de control.

## Etapa 1: observar el resultado

```powershell
$env:PYTHONPATH = "src"
python -m cybersimai simulate
```

Observe la alerta JSON. Identifique título, riesgo, evidencia, correlación y versión.

Preguntas:

- ¿Qué afirma la alerta?
- ¿Qué evidencia permite revisarla?
- ¿Por qué la versión del detector es importante?

## Etapa 2: comprender el dominio

Lea `src/cybersimai/domain/models.py`.

- `SecurityEvent` representa un hecho observado.
- `Alert` representa una conclusión del detector con evidencia.
- Las entidades son inmutables para reducir alteraciones accidentales.

Ejecute `tests/test_models.py` y cambie temporalmente una IP por un valor inválido.

## Etapa 3: comprender la generación

Lea `simulator/brute_force.py`. El escenario genera datos sintéticos, inyecta reloj e
identificadores y nunca toca la red. Después lea `tests/test_simulator.py`.

## Etapa 4: comprender la detección

Lea `detection/brute_force.py`. Siga una sola IP:

1. descarta eventos que no son fallos;
2. agrupa por IP y objetivo;
3. elimina eventos antiguos;
4. cuenta los restantes;
5. genera una alerta al alcanzar el umbral.

Cambie el umbral mediante una variable de entorno y observe el resultado.

## Etapa 5: comprender SOLID

Lea `domain/ports.py` y luego `application.py`. El caso de uso conoce contratos, no
SQLite, HTTP ni detalles del detector. Esto permite sustituir implementaciones.

## Etapa 6: persistencia

Lea `infrastructure/sqlite_repository.py`. Verifique que las consultas usan parámetros,
las conexiones se cierran y el dominio no importa SQLite.

## Etapa 7: interfaz y seguridad

Lea `web/server.py`, `security/rate_limiter.py` y `THREAT_MODEL.md`. Identifique qué
controles son de laboratorio y cuáles faltan antes de producción.

## Etapa 8: autenticación y autorización

Lea `domain/identity.py` y `security/authentication.py`.

- Autenticación responde: ¿quién presenta una credencial válida?
- Autorización responde: ¿qué puede hacer ese actor?
- Auditoría responde: ¿quién hizo qué y con qué correlación?

Ejecute `tests/test_authentication.py` y explique por qué un auditor puede consultar pero
no ejecutar una simulación.

## Práctica final

Implemente primero en una rama un escenario `LoginNormalScenario` que no produzca alerta.
Debe agregar pruebas antes de conectarlo al dashboard. No añada capacidades ofensivas.

## Etapa 9: múltiples detectores

Lea `simulator/suite.py` y `detection/composite.py`. Después compare
`detection/brute_force.py` con `detection/port_scan.py`.

Preguntas:

- ¿Por qué se cuentan puertos únicos en lugar de eventos totales?
- ¿Por qué la actividad normal es una prueba de seguridad?
- ¿Cómo se agrega un detector sin modificar los demás?

Ejecute `tests/test_composition.py` y verifique que tres escenarios producen exactamente
dos alertas.
