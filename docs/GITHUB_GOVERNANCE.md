# Gobierno del repositorio GitHub

## Flujo obligatorio

Cada cambio utiliza una rama nueva desde `main`, un alcance breve, pruebas, commit, push y
Pull Request. No se realizan cambios directos sobre `main`.

## Controles automáticos

- CI ejecuta pruebas en Python 3.11, 3.13 y 3.14.
- CI compila el código y construye la imagen Docker.
- CodeQL analiza Python en PR, `main` y semanalmente.
- Dependabot revisa paquetes Python, Actions y Docker semanalmente.
- Las acciones externas están fijadas por SHA para reducir riesgo de cadena de suministro.

## Protección recomendada para `main`

Configure un ruleset que exija:

- Pull Request antes de fusionar;
- al menos una aprobación;
- resolución de conversaciones;
- checks `Python 3.11`, `Python 3.13`, `Python 3.14`, `Container build` y `Analyze Python`;
- bloqueo de force push y eliminación;
- rama actualizada antes de fusionar;
- Code Owners cuando el plan de GitHub lo permita.

## Datos prohibidos

No se versionan bases SQLite, logs, secretos, datasets de clientes, modelos entrenados con
datos restringidos ni evidencia operativa. Los ejemplos deben ser sintéticos.

## Versionado

El proyecto aún no publica releases. Cuando el API alcance estabilidad, use SemVer y tags
firmados. Cada release debe incluir cambios, migraciones, riesgos y evidencia de pruebas.
