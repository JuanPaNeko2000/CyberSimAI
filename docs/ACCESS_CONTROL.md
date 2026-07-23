# Manual de identidad y control de acceso

## Alcance actual

CyberSimAI utiliza claves opacas para autenticar llamadas al laboratorio. La aplicación
almacena solamente el hash SHA-256 de cada clave en memoria y compara valores en tiempo
constante. Las claves no se escriben en SQLite ni en logs.

Esta implementación es adecuada para aprendizaje y laboratorio local. No sustituye un
proveedor empresarial de identidad, MFA, OIDC o gestión centralizada de secretos.

## Roles

| Rol | Ver eventos y alertas | Ejecutar simulaciones | Administración futura |
|---|---:|---:|---:|
| Administrador | Sí | Sí | Sí |
| Analista | Sí | Sí | No |
| Auditor | Sí | No | No |

La autorización se evalúa en `security/authentication.py`, separada del servidor HTTP.

## Arranque local

Si no se configura una clave, CyberSimAI genera una clave administrativa aleatoria y la
muestra una sola vez en la terminal:

```powershell
$env:PYTHONPATH = "src"
python -m cybersimai serve
```

Copie la clave temporal en el campo del dashboard. La página la conserva únicamente en
memoria; recargarla obliga a ingresarla nuevamente.

## Clave administrada

Genere una clave aleatoria fuera del repositorio y expórtela en el proceso:

```powershell
$env:CYBERSIMAI_ADMIN_API_KEY = "<clave-aleatoria-de-al-menos-24-caracteres>"
$env:PYTHONPATH = "src"
python -m cybersimai serve
```

No coloque la clave en `.env.example`, Git, capturas, tickets o documentación.

## API

Las rutas `/api/*` requieren:

```text
Authorization: Bearer <clave>
```

`GET /health` permanece público y solo devuelve estado básico.

## Rotación

1. Genere una clave nueva.
2. Detenga el servicio de forma controlada.
3. Actualice el secreto en el entorno.
4. Inicie y valide salud y permisos.
5. Invalide y elimine la clave anterior.
6. Registre el cambio sin registrar el valor.

## Producción

Antes de producción se debe reemplazar esta autenticación por:

- proveedor OIDC corporativo;
- MFA;
- sesiones de corta duración;
- gestión centralizada de secretos;
- altas, bajas y revisiones de acceso;
- segregación de funciones;
- TLS;
- registro de eventos de autenticación;
- protección de cuentas de emergencia.
