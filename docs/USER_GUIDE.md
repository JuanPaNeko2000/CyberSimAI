# Manual de usuario

## Demostración local

Configure opcionalmente:

```powershell
$env:CYBERSIMAI_FAILED_ATTEMPT_THRESHOLD = "5"
$env:CYBERSIMAI_WINDOW_SECONDS = "60"
$env:CYBERSIMAI_PORT_SCAN_THRESHOLD = "8"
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

Al iniciar, la terminal muestra una clave administrativa temporal. Cópiela en el campo
**Clave de acceso temporal** y pulse **Conectar**. La clave no se guarda en el navegador.

Endpoints disponibles para laboratorio:

- `GET /health`
- `GET /api/summary`
- `GET /api/alerts`
- `GET /api/events`
- `GET /api/audit`
- `POST /api/simulations`

La API tiene autenticación de laboratorio y RBAC, pero todavía debe enlazarse únicamente
a `127.0.0.1` porque no cuenta con TLS, MFA ni proveedor corporativo de identidad.

## Docker

```powershell
docker compose up --build
```

## Interpretación

Una alerta indica que el número configurado de fallos de autenticación procedentes de la
misma IP y dirigidos al mismo servicio ocurrió dentro de la ventana establecida. Es una
señal para investigación, no una confirmación automática de incidente.

La demostración también genera conexiones sintéticas hacia puertos diferentes. El detector
alerta cuando la misma IP alcanza el umbral de puertos únicos dentro de la ventana. Repetir
un solo puerto no incrementa ese conteo. Un inicio de sesión normal se incluye para comprobar
que los detectores no alertan por cualquier actividad.
