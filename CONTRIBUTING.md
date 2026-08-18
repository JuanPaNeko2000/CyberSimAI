# Contribuir a CyberSimAI

## Flujo

1. Cree una rama por cambio desde `main`.
2. Use un nombre corto como `codex/descripcion` o `feature/descripcion`.
3. Mantenga un único alcance por Pull Request.
4. Agregue o actualice pruebas.
5. Actualice los manuales y el modelo de amenazas cuando aplique.
6. Abra un PR en borrador y complételo con evidencia.

## Validación local

```powershell
$env:PYTHONPATH = "src"
python -m compileall -q src tests
python -m unittest discover -s tests -v
docker compose config --quiet
```

## Seguridad

- Use exclusivamente eventos sintéticos o autorizados y sanitizados.
- No confirme bases de datos, logs, secretos, tokens ni credenciales.
- No agregue capacidades ofensivas contra objetivos reales.
- Utilice consultas parametrizadas y renderizado seguro de datos.
- Una dependencia nueva requiere justificación y versión controlada.

## Commits y revisión

Escriba mensajes breves en modo imperativo. Resuelva las conversaciones del PR y espere
que CI y CodeQL finalicen correctamente antes de solicitar la fusión.
