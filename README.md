# CyberSimAI

Laboratorio defensivo para generar eventos sintéticos de ciberseguridad, detectar
comportamientos sospechosos y producir alertas explicables.

## Estado

El primer corte vertical incluye:

- escenario sintético de fuerza bruta;
- escenario sintético de conexiones a múltiples puertos;
- actividad normal para verificar falsos positivos;
- detector configurable por umbral y ventana temporal;
- composición de detectores independientes;
- eventos y alertas inmutables;
- salida JSON auditable;
- persistencia local en SQLite;
- API HTTP y dashboard web;
- autenticación por clave temporal, roles y auditoría del actor;
- arquitectura SOLID y pruebas unitarias;
- ejecución local y mediante Docker.

No ejecuta ataques, escaneos ni conexiones contra sistemas reales.

## Inicio rápido

```powershell
$env:PYTHONPATH = "src"
python -m cybersimai
python -m unittest discover -s tests -v
```

Dashboard:

```powershell
$env:PYTHONPATH = "src"
python -m cybersimai serve
```

Abra `http://127.0.0.1:8080`.

## Documentación

- [Arquitectura](docs/ARCHITECTURE.md)
- [Manual de desarrollo](docs/DEVELOPMENT.md)
- [Manual de pruebas](docs/TESTING.md)
- [Manual de usuario](docs/USER_GUIDE.md)
- [Modelo de amenazas](docs/THREAT_MODEL.md)
- [Matriz de controles](docs/SECURITY_CONTROLS.md)
- [Desarrollo seguro](docs/SECURE_DEVELOPMENT.md)
- [Ruta para entender la aplicación](docs/LEARNING_PATH.md)
- [Plan de independencia](docs/INDEPENDENCE_PLAN.md)
- [Identidad y control de acceso](docs/ACCESS_CONTROL.md)

## Próximos pasos

API autenticada, persistencia auditable, nuevos escenarios sintéticos, métricas y
posteriormente una línea base de ML comparable con las reglas existentes.
