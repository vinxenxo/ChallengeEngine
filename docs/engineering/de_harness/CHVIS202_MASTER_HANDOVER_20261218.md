# C11E Master Handover — CHVIS201 QImage compatibility — 2026-12-18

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

---

## Historical checkpoint — CHVIS201 / 2026-12-18

CHVIS200 execution materially advanced Smoke18: all 18 Challenge invocations were reused from CHVIS197 (117 pairs, 234 PNG), six Challenge row receipts were finalized, and six Loop rows completed (3,990 frame hashes, 18 review PNG). It stopped on the first Drill frame. Evidence `e6_g4_smoke18_visual_v15.zip` proves the failure is a helper-contract mismatch: `compose_drill_frame()` passes cropped body/footer QImages to `_qimage_rgb_bytes()`, which validates only 720×1280 full frames.

CHVIS201 is a bounded same-scope continuation: validates and reuses the CHVIS200 Challenge/Loop receipts read-only; makes no Challenge or Loop recomposition; installs a new runner and new `v16` output root; adds a memory-only AST adapter for exactly four crop comparisons while retaining the five `.setsize()` compatibility guards; enforces the external Drill source as 720×1280 RGB888, 2160-byte stride, 2,764,800 bytes; and executes only Drill (4,380 frames, 54 review PNG). Same-scope P14 approval is bound to the new final manifest; no expanded authority. If the execute fails, stop and preserve all partial evidence. No same-run retry.

Current scope remains 18 rows / 8,370 compositions / 306 review PNG. Challenge + Loop are complete predecessor evidence; Drill remains pending CHVIS201. E6 acceptance remains 0/18 pending human visual review. G5/audio, FFprobe, mux, encode, dispatch and release remain unauthorized. Protected C11-C and D4.8 V2 pins are unchanged.


---

## Actualización autoritativa — 2026-12-18 — CHVIS202

### Causa de CHVIS201 V2 preflight

La inspección de `compose_drill_frame()` (líneas 628–752 del fichero protegido) mostró seis comparaciones de recortes, no cuatro: PRE_ROLL compara body_before/body_after y footer_before/footer_after (4 llamadas); GAME compara body_before/body_after (2 llamadas). Los nombres body se repiten entre fases. CHVIS201 V2 contó los cuatro nombres únicos como si fueran cuatro llamadas y bloqueó el preflight. El one-shot CHVIS201 no se ejecutó y no consumió marcador.

### CHVIS202 preparado

- Run: `CH202_8F2B51C7E9A64D0FB2C4A7D163E5B908`.
- P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS202`.
- Runner: `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis202_v1.py`.
- Manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v17_control/G4_EXECUTION_MANIFEST_FINAL_V1.json`.
- Output nuevo: `artifacts/tests/c11e/e6_g4_smoke18_visual_v17`.
- D-only V3 SHA pin: `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`.
- AST exacto: dos grupos de condiciones, PRE_ROLL=4 llamadas y GAME=2; se valida que todas y solo esas seis se transformen. Cualquier llamada candidata fuera de esos grupos provoca fallo cerrado.
- Se preservan las cinco protecciones `setsize`, el helper full-frame y las llamadas de fotograma completo. El compositor D-only V3 no se modifica en disco.

### Estado que se hereda

CHVIS200 completó y dejó reutilizables Challenge (18/18, 117 pares, 234 PNG) y Loop (6/6, 3.990 fotogramas, 18 PNG). CHVIS201 V2 materializador pasó en el checkout activo (24/24, Apply 1=24 nuevos, Apply 2=24 idénticos y test previo 10/10), pero el preflight del runner detuvo antes de la ejecución al encontrar la cardinalidad seis. No hay un one-shot CHVIS201 consumido. CHVIS202 reutilizará esas evidencias en solo lectura y solo ejecutará Drill (4.380 composiciones, 54 PNG).

### Próximos pasos

Aplicar el paquete CHVIS202 con ValidateOnly + dos Apply directos al checkout activo; ejecutar su unittest discover; hacer `--preflight-only`; y ejecutar `--execute` una única vez solo tras preflight PASS. No limpiar v15/v16 ni repetir CHVIS200/201. G5/audio, FFprobe, mux, encode, dispatch y release continúan no autorizados. E6 permanece 0/18 hasta revisión humana.
