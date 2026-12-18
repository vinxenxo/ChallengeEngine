# CHVIS203 V2 — Corrección AST Drill y empaquetado ADD_ONLY — 2026-12-18

## Resultado del diagnóstico

La inspección de `compose_drill_frame()` del compositor D-only V3 (SHA-256 `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`) confirma seis llamadas `_qimage_rgb_bytes()` sobre QImages recortadas:

- `PRE_ROLL`: `body_before`, `body_after`, `footer_before`, `footer_after` (4 llamadas dentro de una comparación `if`)
- `GAME`: `body_before`, `body_after` (2 llamadas dentro de otra comparación `if`)

Las dos llamadas GAME reutilizan los mismos nombres body que PRE_ROLL. CHVIS202 V1 ya adaptaba las seis llamadas AST, pero su helper de rutas exigía valores absolutos. El preflight de CHVIS202 llegó a la primera muestra Challenge, cuyo recibo contiene una ruta relativa al checkout (`artifacts/tests/...`), y se detuvo con `CHVIS202_RECEIPT_ASSET_ESCAPES_CHECKOUT`. CHVIS202 solo ejecutó `--preflight-only`: no creó marcador ni consumió su one-shot; `visual_v17` permanece intacto.

## Qué hace CHVIS203

## Corrección de rutas de recibos (causa del preflight CHVIS202)

Los recibos Challenge conservan rutas relativas al checkout (`artifacts/tests/...`); los recibos Loop contienen rutas absolutas bajo el checkout. `resolve_checkout_asset_path()` acepta ambos formatos. Las rutas absolutas deben estar dentro de la raíz activa y las relativas se resuelven mediante `safe_rel()`, que rechaza `..` y comprueba la contención final. También se rechazan rutas drive-relative (`C:...`) y rutas absolutas externas. La suite contiene pruebas positivas y negativas para estos casos.

- Nuevo runner `c11e_smoke18_g4_resume_runner_chvis203_v1.py`, run `CH203_4D7B89A2C15E4F06B3D8C9A715E2F640`, P14 `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS203`.
- Nuevo output root `artifacts/tests/c11e/e6_g4_smoke18_visual_v18` y control `...visual_v18_control`.
- Conserva las cinco protecciones `.setsize()` CHVIS200.
- Parche AST, exclusivamente en memoria, transforma exactamente seis llamadas en dos grupos `If.test`: PRE_ROLL=4 y GAME=2. Exige cardinalidad, nombres y contexto exactos; llamadas adicionales fuera de los dos grupos provocan fallo cerrado.
- Preserva las llamadas full-frame sobre `source_rgb`/`source_frame`, el helper `_qimage_rgb_bytes()` y el compositor D-only en disco.
- Fija el compositor D-only V3 al SHA-256 exacto indicado arriba y vuelve a comprobar que el fichero no cambia después de compilar el AST.
- El contrato de entrada de FFmpeg continúa siendo 720x1280 RGB888, stride 2160 y 2.764.800 bytes.
- Reutiliza en solo lectura las evidencias CHVIS200: Challenge 18/18 invocaciones, 117 pares, 234 PNG; Loop 6/6 filas, 3.990 fotogramas, 18 PNG. Solo ejecutará Drill (6 filas, 4.380 composiciones, 54 PNG).

## Aplicar sobre el checkout activo (PowerShell 5.1)

Descargar ZIP y materializador en `C:\Users\vinxe\Downloads`. No extraer el ZIP manualmente.

```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Zip = 'C:\Users\vinxe\Downloads\SMOKE18_CHVIS203_DRILL_REGION_AST_FIX_20261218_V2.zip'
$Apply = 'C:\Users\vinxe\Downloads\APPLY_SMOKE18_CHVIS203_SUCCESSOR_V2.py'
Set-Location $Project
& python $Apply --project-root $Project --archive $Zip --validate-only
if ($LASTEXITCODE -ne 0) { throw 'CHVIS203_VALIDATE_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS203_APPLY_PASS1_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS203_APPLY_PASS2_FAILED' }
& python -m unittest discover -s tests\c11e -p 'test_chvis203_drill_region_compat.py' -v
if ($LASTEXITCODE -ne 0) { throw 'CHVIS203_TESTS_FAILED' }
```

## Preflight y único one-shot

```powershell
$Runner = Join-Path $Project 'tools\c11d\e6\c11e_smoke18_g4_resume_runner_chvis203_v1.py'
$ExpectedSHA = '3c1b827cf7e6ef504b325ee6243a9913be720a848e21705870bd181ccb420816'
$ActualSHA = (Get-FileHash -LiteralPath $Runner -Algorithm SHA256).Hash.ToLowerInvariant()
if ($ActualSHA -ne $ExpectedSHA) { throw "CHVIS203_RUNNER_SHA_MISMATCH: $ActualSHA" }
& python $Runner --project-root $Project --preflight-only
if ($LASTEXITCODE -ne 0) { throw 'CHVIS203_PREFLIGHT_FAILED_NO_EXECUTE' }
```

Solo con `G4_PREFLIGHT=PASS; P13=18/18; P14=BOUND; DONLY=12/12; TOOLCHAIN=PINS_MATCH`, ejecutar una vez:

```powershell
& python $Runner --project-root $Project --execute
if ($LASTEXITCODE -ne 0) { throw 'CHVIS203_FAILED_STOP_FIRST_FAILURE_NO_RETRY' }
```

CHVIS203 es un run nuevo. No ejecutar CHVIS200/CHVIS202 ni limpiar `v15`, `v16` o `v17`. Si falla después de crear su marcador, preservar `v18` y preparar otro sucesor con nuevo run/P14.

## Restricciones

G4 visual-only. Sin Challenge relaunch; sin Loop recomposition; sin audio/WAV, FFprobe, mux, encode, D3, dispatch, G5 ni release. C11C Freeze y D4.8 V2 permanecen anclas SHA protegidas. `E6_ACCEPTED=0/18` hasta completar revisión humana de los 306 PNG.


---

## Actualización autoritativa — 2026-12-18 — CHVIS203 V2 (corrección ADD_ONLY documental)

CHVIS203 V1 no instaló ningún payload: `--validate-only` y ambos intentos `--apply` se detuvieron durante el preflight de colisiones en `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261218_V56.md`. El archivo ya existía en el checkout con bytes distintos. No se sobrescribió, eliminó ni modificó. Como el materializador valida todos los destinos antes de escribir, no hubo instalaciones parciales. El `unittest discover` posterior encontró cero pruebas porque el test CHVIS203 no llegó a instalarse; no representa un fallo de la suite ni una ejecución de pruebas con resultado cero.

CHVIS203 V2 conserva exactamente el mismo runner, D-only SHA pin, manifest de ejecución, P14, run ID, alcance y raíz `artifacts/tests/c11e/e6_g4_smoke18_visual_v18`. La corrección es exclusivamente documental y ADD_ONLY: crea nombres de versión nuevos para README, handover/AST correction y los cuatro prompts (`Continuation V57`, `First Prompt V49`, `Master Handover V63`, `Next Window Start V289`). No reutiliza el destino V56 ni los otros cuatro destinos de prompt versionados de V1. Los documentos previos permanecen inmutables.

Identidad runtime sin cambios: run `CH203_4D7B89A2C15E4F06B3D8C9A715E2F640`; P14 `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS203`; runner `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis203_v1.py`; nueva salida `visual_v18`. El preflight CHVIS203 aún no ha pasado y el one-shot sigue sin consumirse. No ejecutar `--execute` hasta que el materializador V2 valide/aplique, su suite descubra y pase las pruebas y el runner `--preflight-only` termine en PASS.

Estado heredado: Challenge 18/18 invocaciones, 117 pares y 234 PNG; Loop 6/6 filas, 3.990 fotogramas y 18 PNG; únicamente quedan Drill (6 filas, 4.380 composiciones y 54 PNG de revisión). No relanzar Challenge ni recomponer Loop. Mantener STOP_FIRST_FAILURE, sin reintentos. C11C Freeze, D4.8 V2 y D-only V3 siguen protegidos. Sin audio/WAV, FFprobe, mux, encode, dispatch, G5 ni release. `E6_ACCEPTED=0/18` hasta revisión humana de los 306 PNG.
