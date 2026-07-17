# Manual de desarrollo

## Requisitos

- Python 3.11 o superior.
- No se requieren paquetes externos para el núcleo.

## Preparación

En PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m cybersimai
```

También puede instalarse en modo editable:

```powershell
python -m pip install -e .
python -m cybersimai
```

## Añadir un escenario

1. Crear una clase dentro de `simulator`.
2. Implementar `generate()` y devolver `SecurityEvent`.
3. Mantener la generación aislada y sintética.
4. Agregar pruebas deterministas inyectando reloj y generador de identificadores.

## Añadir un detector

1. Crear una clase dentro de `detection`.
2. Implementar `detect(events)`.
3. Incluir evidencia, explicación y versión en cada alerta.
4. Probar umbral, límite temporal, falsos positivos y entradas desordenadas.

La raíz de composición es el único lugar que debe seleccionar implementaciones concretas.

## Persistencia y web

`SqliteAuditRepository` implementa el puerto de auditoría sin introducir SQLite en el
dominio. `CyberSimServer` adapta los casos de uso a HTTP. Para producción, ambos pueden
reemplazarse por PostgreSQL y un framework web sin modificar detectores o simuladores.
