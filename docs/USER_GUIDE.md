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

El centro de operaciones presenta cuatro indicadores: eventos analizados, alertas activas,
riesgo promedio y estado del motor. La gráfica de severidad facilita la priorización inicial.
Use el buscador o el filtro de severidad para reducir la bandeja de investigación y pulse
**Investigar** para consultar la explicación, versión del detector e identificadores de la
evidencia. Estos datos ayudan al análisis, pero no sustituyen la validación humana.

Los estilos y el código del dashboard se sirven desde el mismo proceso. No se descargan
fuentes, bibliotecas ni scripts de terceros. Los valores recibidos por la API se insertan como
texto, y la política de seguridad de contenido bloquea scripts o estilos no autorizados.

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
