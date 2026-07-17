# Manual de usuario

## Demostración local

Configure opcionalmente:

```powershell
$env:CYBERSIMAI_FAILED_ATTEMPT_THRESHOLD = "5"
$env:CYBERSIMAI_WINDOW_SECONDS = "60"
```

Ejecute:

```powershell
$env:PYTHONPATH = "src"
python -m cybersimai
```

El resultado es un arreglo JSON. Cada alerta contiene severidad, puntuación de riesgo,
explicación, versión del detector e identificadores de los eventos usados como evidencia.

## Dashboard local

```powershell
$env:PYTHONPATH = "src"
python -m cybersimai serve
```

Abra `http://127.0.0.1:8080` y pulse **Ejecutar simulación segura**. Los eventos y
alertas quedan almacenados en `data/cybersimai.db`.

Endpoints disponibles para laboratorio:

- `GET /health`
- `GET /api/summary`
- `GET /api/alerts`
- `GET /api/events`
- `POST /api/simulations`

La API todavía no tiene autenticación y solo debe enlazarse a `127.0.0.1`.

## Docker

```powershell
docker compose up --build
```

## Interpretación

Una alerta indica que el número configurado de fallos de autenticación procedentes de la
misma IP y dirigidos al mismo servicio ocurrió dentro de la ventana establecida. Es una
señal para investigación, no una confirmación automática de incidente.
