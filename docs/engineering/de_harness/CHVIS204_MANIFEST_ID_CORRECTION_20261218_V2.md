# CHVIS204 — registro de correcciones CHVIS201–CHVIS204 V2

Fecha: 2026-12-18

## Causa raíz

El materializador CHVIS201 V1 codificó el pin SHA-256 de D4.8 R1V V2 con 63 caracteres: omitió una `d` después de `ca28`. El checkout del operador y el snapshot base del 2026-12-14 contienen los mismos 12.996 bytes y el hash íntegro de 64 caracteres:

`0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`

El pin C11C Freeze coincidía. El bloqueo sucedió en ValidateOnly/Apply antes de crear archivos; no se modificaron anclas ni payloads en el checkout. No se debe cambiar D4.8 para acomodar el error del instalador.

## Corrección V2

- Se corrige únicamente el digest hardcodeado del ancla D4.8.
- Se añade comprobación de formato SHA-256 (exactamente 64 caracteres hexadecimales) para todos los pins antes de validarlos contra el checkout.
- Se corrige en el README el comando de pruebas a `python -m unittest discover -s tests\c11e -p test_chvis201_drill_region_compat.py -v`.
- Se mantiene el ZIP funcional CHVIS201, mismo runner, mismo manifest de ejecución, mismo P14, mismo run `CH201_8E3A29C7F1044BD08C2F61A9B7D5E403`, mismo scope y mismas aprobaciones. No se regeneran escenarios, semillas, argumentos, capturas, editorial ni composición.
- Modo ADD_ONLY, dos pasadas directas sobre checkout activo, runtime no iniciado por el materializador.

## Restricciones

C11C Freeze y D4.8 R1V V2 siguen protegidos e inmutables. No reejecutar CHVIS200, Challenge ni Loop. No borrar `v15`; `v16` se crea solo por la ejecución CHVIS201. No G5, audio, FFprobe, mux, encode, dispatch ni release.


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
