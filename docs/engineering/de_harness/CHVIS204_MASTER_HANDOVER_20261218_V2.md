# C11E Master Handover — Smoke18 G4 CHVIS204 — 2026-12-18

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

## Actualización autoritativa — 2026-12-18 — CHVIS203

### Causa del preflight CHVIS202 V1

La inspección de `compose_drill_frame()` (líneas 628–752 del fichero protegido) mostró seis comparaciones de recortes, no cuatro: PRE_ROLL compara body_before/body_after y footer_before/footer_after (4 llamadas); GAME compara body_before/body_after (2 llamadas). Los nombres body se repiten entre fases. CHVIS202 V1 pasó la validación AST de seis llamadas, pero falló al validar la primera imagen Challenge porque su helper aceptaba solo paths absolutos; el recibo almacena un path relativo. `--preflight-only` terminó antes de crear marcador; el one-shot CHVIS202 no se consumió.

### CHVIS203 preparado

- Run: `CH203_4D7B89A2C15E4F06B3D8C9A715E2F640`.
- P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS203`.
- Runner: `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis203_v1.py`.
- Manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v18_control/G4_EXECUTION_MANIFEST_FINAL_V1.json`.
- Output nuevo: `artifacts/tests/c11e/e6_g4_smoke18_visual_v18`.
- D-only V3 SHA pin: `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`.
- AST exacto: dos grupos de condiciones, PRE_ROLL=4 llamadas y GAME=2; se valida que todas y solo esas seis se transformen. Cualquier llamada candidata fuera de esos grupos provoca fallo cerrado.
- Se preservan las cinco protecciones `setsize`, el helper full-frame y las llamadas de fotograma completo. El compositor D-only V3 no se modifica en disco.

### Estado que se hereda

CHVIS200 completó y dejó reutilizables Challenge (18/18, 117 pares, 234 PNG) y Loop (6/6, 3.990 fotogramas, 18 PNG). CHVIS202 V1 materializador pasó en el checkout activo (24/24, Apply 1=24 nuevos, Apply 2=24 idénticos y 11/11 tests); el runner pasó la adaptación AST pero su preflight se detuvo por rutas relativas de Challenge tratadas erróneamente como externas. No se consumió el one-shot CHVIS202 ni se creó su raíz `visual_v17`. CHVIS203 corrige únicamente el resolvedor de recursos; reutilizará las evidencias en solo lectura y solo ejecutará Drill (4.380 composiciones, 54 PNG).

### Corrección CHVIS203 — rutas de recursos de recibos (2026-12-18)

El preflight CHVIS202 detectó que los recibos Challenge guardan rutas PNG relativas al checkout (`artifacts/tests/...`), mientras Loop conserva rutas absolutas dentro del checkout. El helper CHVIS202 exigía rutas absolutas para ambos. CHVIS203 acepta rutas relativas seguras mediante `safe_rel`, y acepta rutas absolutas solo si empiezan por la raíz activa del checkout. `safe_rel` sigue rechazando `..` y comprueba la contención tras resolver rutas. Añadidas pruebas positivas para ambos formatos y negativas para rutas externas, traversal y rutas drive-relative. CHVIS202 no consumió el one-shot; no se borró ni reutilizó su raíz `visual_v17`. Nuevo runner CHVIS203, P14 y raíz nueva `visual_v18`.

### Próximos pasos

Aplicar el paquete CHVIS203 con ValidateOnly + dos Apply directos al checkout activo; ejecutar su unittest discover; hacer `--preflight-only`; y ejecutar `--execute` una única vez solo tras preflight PASS. No limpiar v15/v16/v17 ni repetir CHVIS200/202. G5/audio, FFprobe, mux, encode, dispatch y release continúan no autorizados. E6 permanece 0/18 hasta revisión humana.


---

## Actualización autoritativa — 2026-12-18 — CHVIS203 V2 (corrección ADD_ONLY documental)

CHVIS203 V1 no instaló ningún payload: `--validate-only` y ambos intentos `--apply` se detuvieron durante el preflight de colisiones en `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261218_V56.md`. El archivo ya existía en el checkout con bytes distintos. No se sobrescribió, eliminó ni modificó. Como el materializador valida todos los destinos antes de escribir, no hubo instalaciones parciales. El `unittest discover` posterior encontró cero pruebas porque el test CHVIS203 no llegó a instalarse; no representa un fallo de la suite ni una ejecución de pruebas con resultado cero.

CHVIS203 V2 conserva exactamente el mismo runner, D-only SHA pin, manifest de ejecución, P14, run ID, alcance y raíz `artifacts/tests/c11e/e6_g4_smoke18_visual_v18`. La corrección es exclusivamente documental y ADD_ONLY: crea nombres de versión nuevos para README, handover/AST correction y los cuatro prompts (`Continuation V57`, `First Prompt V49`, `Master Handover V63`, `Next Window Start V289`). No reutiliza el destino V56 ni los otros cuatro destinos de prompt versionados de V1. Los documentos previos permanecen inmutables.

Identidad runtime sin cambios: run `CH203_4D7B89A2C15E4F06B3D8C9A715E2F640`; P14 `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS203`; runner `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis203_v1.py`; nueva salida `visual_v18`. El preflight CHVIS203 aún no ha pasado y el one-shot sigue sin consumirse. No ejecutar `--execute` hasta que el materializador V2 valide/aplique, su suite descubra y pase las pruebas y el runner `--preflight-only` termine en PASS.

Estado heredado: Challenge 18/18 invocaciones, 117 pares y 234 PNG; Loop 6/6 filas, 3.990 fotogramas y 18 PNG; únicamente quedan Drill (6 filas, 4.380 composiciones y 54 PNG de revisión). No relanzar Challenge ni recomponer Loop. Mantener STOP_FIRST_FAILURE, sin reintentos. C11C Freeze, D4.8 V2 y D-only V3 siguen protegidos. Sin audio/WAV, FFprobe, mux, encode, dispatch, G5 ni release. `E6_ACCEPTED=0/18` hasta revisión humana de los 306 PNG.


## CHVIS204 current-state addendum — 18 December 2026

CHVIS203 V2 installed successfully (24/24 payloads; second pass 24 identical) and its 16 focused tests passed. The live preflight then failed closed at `G4_MANIFEST_ID_OR_SCOPE_INVALID`: the runner was comparing `manifest_id` with the execution `RUN_ID`, although those are distinct identifiers. CHVIS204 separates `RUN_ID` (`CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40`) from `MANIFEST_ID` (`SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH`), and adds a regression test for exact identity and scope validation. No one-shot marker was written and no runtime was launched by CHVIS203. The fresh CHVIS204 output root is `artifacts/tests/c11e/e6_g4_smoke18_visual_v19`; CHVIS200 Challenge/Loop evidence remains read-only. Drill-only scope remains 6 rows, 4,380 compositions, 54 review PNG; G5/audio/mux/encode/dispatch/release remain prohibited. The next gate is the active-checkout CHVIS204 preflight; do not execute until it passes.


## CHVIS204 current correction — 18 December 2026

CHVIS203 V2 active-checkout ValidateOnly, both Apply passes and 16 tests passed. Its preflight then failed closed at `G4_MANIFEST_ID_OR_SCOPE_INVALID`. Root cause: the runner compared `manifest_id` against its execution `RUN_ID`; the manifest identifier and execution identifier were different. CHVIS204 separates `RUN_ID=CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40` from `MANIFEST_ID=SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH` and tests both the positive binding and mismatch rejection. Fresh P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS204`. Fresh output root: `artifacts/tests/c11e/e6_g4_smoke18_visual_v19`. Challenge/Loop predecessor evidence remains CHVIS200 read-only; only six Drill rows will be executed. No one-shot marker or runtime output was created by CHVIS203. Do not execute CHVIS204 until its live preflight passes. G5/audio/mux/encode/dispatch/release remain prohibited.


## Actualización autoritativa — CHVIS204 V2: pin D4.8 corregido (2026-12-18)

CHVIS204 V1 no instaló payloads: su materializador detuvo ValidateOnly/Apply antes de operaciones porque el pin D4.8 estaba truncado a 63 caracteres. SHA-256 correcto, verificado por el operador en el checkout activo: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. No modificar el archivo protegido. El resultado `unittest discover: NO TESTS RAN` era consecuencia de que el archivo de prueba no se instaló, no una suite fallida.

CHVIS204 V2 cambia el materializador a `APPLY_SMOKE18_CHVIS204_SUCCESSOR_V2.py`, renueva el ZIP a `SMOKE18_CHVIS204_DRILL_REGION_MANIFEST_ID_FIX_20261218_V2.zip`, corrige el pin a 64 caracteres y valida que el pin D4.8 del manifiesto coincide. También corrige la errata de 65 caracteres en Master Handover V65. Run, Manifest ID, P14, runner y raíz `visual_v19` permanecen sin cambios. Primero ejecutar ValidateOnly, Apply 1, Apply 2 y tests; luego `--preflight-only`; nunca ejecutar antes de preflight PASS.

El trabajo técnico pendiente sigue siendo solo Drill: seis filas, 4.380 composiciones y 54 PNG. Challenge (18/18, 234 PNG) y Loop (6/6, 3.990 frames, 18 PNG) se reutilizan sin recomposición. Mantener STOP_FIRST_FAILURE, sin retry. C11C Freeze, D4.8 y D-only V3 intactos; no audio/G5, FFprobe, mux, encode, dispatch ni release.
