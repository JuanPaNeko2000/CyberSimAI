# Manual de pruebas

## Ejecutar todas las pruebas

Desde la raíz, en PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

## Estrategia

- Dominio: invariantes y validaciones.
- Simuladores: datos deterministas y seguros.
- Detectores: casos positivos, negativos y límites de ventana.
- Aplicación: colaboración entre interfaces mediante dobles de prueba.

Cada defecto corregido debe incorporar primero una prueba de regresión. Las integraciones
futuras con bases de datos o colas deben probarse aparte de las pruebas unitarias.
