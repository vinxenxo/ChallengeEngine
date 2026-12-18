# CHVIS198 Capture Resume — operador

Este paquete NO vuelve a lanzar Godot para Challenge. Reutiliza 18 invocaciones ya completadas por CHVIS197 (117 pares / 234 PNG), validadas contra el manifiesto, P13, autorizaciones, logs y hashes de salida. Corrige el acceso a buffer QImage en los dos puntos del runner (`image_rgba_hash` y `qimage_format_raw`): PySide6 6.11 devuelve memoryview y no admite `setsize()`.

Tras instalar en dos pasadas y comprobar `--preflight-only`, `--execute` consume el one-shot CHVIS198, importa Challenge y continúa Loop+Drill. No repitas CHVIS197. No se toca audio/G5/release.
