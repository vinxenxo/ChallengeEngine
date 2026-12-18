# CHVIS200 QImage buffer compatibility — operador

CHVIS200 NO vuelve a lanzar Godot para Challenge. Reutiliza las 18 invocaciones y los 234 PNG ya completados por CHVIS197. CHVIS199 importó esas capturas, creó los recibos Challenge y se detuvo en el primer frame Loop por cinco llamadas directas `.setsize()` sobre el buffer devuelto por `QImage.constBits()` del compositor D-only V3.

CHVIS200 conserva el fichero D-only V3 y sus pins. Al importar el módulo en memoria, transforma sus cinco llamadas `ptr.setsize(size)` en una evaluación condicional `hasattr(ptr, "setsize") and ptr.setsize(size)`. En PySide6 6.11.2 el buffer ya es un memoryview dimensionado; se omite `setsize`. En bindings antiguos que exponen `sip.voidptr`, se conserva la llamada. No se escribe ni altera el módulo fuente.

El runner confirma el estado fallido/consumido CHVIS199, vuelve a importar CHVIS197 Challenge desde sus PNG originales, vuelve a generar recibos Challenge para el manifiesto nuevo y continúa con 3.990 composiciones Loop y 4.380 Drill. No relanza Godot.

La prueba local `tests/c11e/test_chvis200_qimage_memoryview_compat.py` valida los cinco guards, buffers memoryview modernos, `sip.voidptr` heredado simulado y ausencia de mutación del fuente. El preflight en el checkout confirma además que el compositor activo contiene exactamente cinco llamadas directas a `setsize()`.

## Reglas
- No ejecutar de nuevo CHVIS197, CHVIS198 ni CHVIS199.
- No modificar `c11e_smoke18_donly_qimage_pixel_compositor_v3.py`; el guard es exclusivamente en memoria.
- No cambiar escenarios, semillas, muestras, configuración, editorial, requests, Loop, Drill ni composiciones.
- Secuencia G4: Challenge (importado), Loop, Drill; concurrencia 1; STOP_FIRST_FAILURE.
- Audio/G5/mux/encode/FFprobe/dispatch/release siguen prohibidos.
- One-shot CHVIS200 se consume una vez; no reintentar tras fallo.

RUN_ID: `CH200_6F3C1A9D82B74E20A6D4F58C1B90E7A3`
P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS200`
Output root: `artifacts/tests/c11e/e6_g4_smoke18_visual_v15`
