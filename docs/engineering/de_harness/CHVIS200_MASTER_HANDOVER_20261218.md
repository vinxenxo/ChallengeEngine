# C11E Master Handover — CHVIS200 QImage compatibility — 2026-12-18

## Estado de Smoke18

G4 está autorizado en el alcance visual-only de Matrix V5: 18 filas (6 Challenge, 6 Loop, 6 Drill), 8.370 composiciones y 306 PNG de revisión, secuencia Challenge → Loop → Drill, concurrencia 1, STOP_FIRST_FAILURE. G5/audio/release no están autorizados.

### Capturas Challenge conservadas
CHVIS197 completó 18/18 invocaciones Godot, 117 pares y 234 PNG. CHVIS198 falló en el texto de progreso con una clave inexistente; CHVIS199 corrigió esa referencia, importó 18/18 capturas, generó recibos Challenge y se detuvo en el primer frame Loop. No relanzar Godot.

### Causa CHVIS199
`c11e_smoke18_donly_qimage_pixel_compositor_v3.py::_alpha_is_opaque()` tenía `ptr.setsize(int(rgba.sizeInBytes()))`. PySide6 6.11.2 devuelve `memoryview`, sin método `setsize`. La búsqueda del checkout identificó cinco llamadas directas en el compositor V3: RGB24, RGBA8888, alpha-opaque y origen/destino de bandas.

### Solución CHVIS200
El nuevo runner carga el compositor D-only V3 original, confirma que contiene exactamente cinco llamadas directas y aplica una transformación AST **en memoria**: `hasattr(ptr, "setsize") and ptr.setsize(size)`. El archivo de disco no cambia; se preserva el SHA pin D9.10. PySide6 6.11 usa la longitud del memoryview ya dimensionado; SIP antiguo sigue ejecutando `setsize`. El preflight emite `CHVIS200_QIMAGE_MEMORYVIEW_COMPAT=PASS; GUARDED_SETSIZE_CALLS=5; SOURCE_PRESERVED=TRUE`.

### Identidad del nuevo one-shot
- RUN_ID: `CH200_6F3C1A9D82B74E20A6D4F58C1B90E7A3`
- P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS200`
- Runner: `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis200_v1.py`
- Manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v15_control/G4_EXECUTION_MANIFEST_FINAL_V1.json`
- Output: `artifacts/tests/c11e/e6_g4_smoke18_visual_v15`
- Captura fuente: CHVIS197, 18/18, 234 PNG.
- Predecesor: CHVIS199 fallido/consumido por `memoryview.setsize`; no reintentar.

### Alcance inmutable
No modificar Matrix V5, escenarios, semillas, sample frames/assertions, configs, envelopes editoriales, P08 mapping, D-only requests, composición, Loop LSEQ directo ni Drill Godot+FFmpeg. No tocar WAV. No ejecutar FFprobe/audio/mux/encode/G5/dispatch/release.

### Próximo paso
Instalar overlay CHVIS200 con ValidateOnly + Apply dos pasadas, ejecutar `--preflight-only`. El preflight debe demostrar 5 llamadas protegidas, source preserved, 18 capturas reutilizables, P13 18/18, P14 bound, D-only 12/12 y toolchain pins. Después ejecutar una vez `--execute`; no repetir one-shot.
