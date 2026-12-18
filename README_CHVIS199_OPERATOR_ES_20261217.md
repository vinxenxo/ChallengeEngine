# CHVIS199 Capture Resume — operador

Este paquete NO vuelve a lanzar Godot para Challenge. Reutiliza 18 invocaciones ya completadas por CHVIS197 (117 pares / 234 PNG), validadas contra el manifiesto, P13, autorizaciones, logs y hashes de salida. Corrige el acceso a buffer QImage en los dos puntos del runner (`image_rgba_hash` y `qimage_format_raw`): PySide6 6.11 devuelve memoryview y no admite `setsize()`.

Tras instalar en dos pasadas y comprobar `--preflight-only`, `--execute` consume el one-shot CHVIS199, importa Challenge y continúa Loop+Drill. No repitas CHVIS197. No se toca audio/G5/release.


## CHVIS199 recovery note — 2026-12-17

CHVIS198 is preserved as a failed, consumed continuation. Its progress display indexed `data["invocation"]["path"]`, but the descriptor JSON does not contain `path`; the correct source is `data["candidate"]["invocation_descriptor_path"]`. The CHVIS198 apply materializer also had a `str`/`bytes` sidecar write mismatch. CHVIS199 fixes both without re-running CHVIS197 Godot captures. All 18 Challenge invocations and 234 PNGs remain the immutable source; CHVIS199 imports them and continues with Challenge receipts, Loop and Drill. The CHVIS198 partial apply control state and failed one-shot are preserved; CHVIS199 uses a distinct output root and apply-control directory.
