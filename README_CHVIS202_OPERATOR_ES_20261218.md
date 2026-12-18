# CHVIS202 — Corrección AST de comparaciones de regiones Drill — 2026-12-18

## Resultado del diagnóstico

La inspección de `compose_drill_frame()` del compositor D-only V3 (SHA-256 `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`) confirma seis llamadas `_qimage_rgb_bytes()` sobre QImages recortadas:

- `PRE_ROLL`: `body_before`, `body_after`, `footer_before`, `footer_after` (4 llamadas dentro de una comparación `if`)
- `GAME`: `body_before`, `body_after` (2 llamadas dentro de otra comparación `if`)

Las dos llamadas GAME reutilizan los mismos nombres body que PRE_ROLL. CHVIS201 V2 esperaba cuatro nombres/llamadas en total y por eso su preflight rechazó correctamente la estructura real. CHVIS201 V2 no llegó a `--execute`; no creó marcador ni consumió el one-shot.

## Qué hace CHVIS202

- Nuevo runner `c11e_smoke18_g4_resume_runner_chvis202_v1.py`, run `CH202_8F2B51C7E9A64D0FB2C4A7D163E5B908`, P14 `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS202`.
- Nuevo output root `artifacts/tests/c11e/e6_g4_smoke18_visual_v17` y control `...visual_v17_control`.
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
$Zip = 'C:\Users\vinxe\Downloads\SMOKE18_CHVIS202_DRILL_REGION_AST_FIX_20261218_V1.zip'
$Apply = 'C:\Users\vinxe\Downloads\APPLY_SMOKE18_CHVIS202_SUCCESSOR_V1.py'
Set-Location $Project
& python $Apply --project-root $Project --archive $Zip --validate-only
if ($LASTEXITCODE -ne 0) { throw 'CHVIS202_VALIDATE_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS202_APPLY_PASS1_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS202_APPLY_PASS2_FAILED' }
& python -m unittest discover -s tests\c11e -p 'test_chvis202_drill_region_compat.py' -v
if ($LASTEXITCODE -ne 0) { throw 'CHVIS202_TESTS_FAILED' }
```

## Preflight y único one-shot

```powershell
$Runner = Join-Path $Project 'tools\c11d\e6\c11e_smoke18_g4_resume_runner_chvis202_v1.py'
$ExpectedSHA = '8d92a00ac30c8597f2cf6d78ffab58e545f677b505d944854b69f8d4bf5e503e'
$ActualSHA = (Get-FileHash -LiteralPath $Runner -Algorithm SHA256).Hash.ToLowerInvariant()
if ($ActualSHA -ne $ExpectedSHA) { throw "CHVIS202_RUNNER_SHA_MISMATCH: $ActualSHA" }
& python $Runner --project-root $Project --preflight-only
if ($LASTEXITCODE -ne 0) { throw 'CHVIS202_PREFLIGHT_FAILED_NO_EXECUTE' }
```

Solo con `G4_PREFLIGHT=PASS; P13=18/18; P14=BOUND; DONLY=12/12; TOOLCHAIN=PINS_MATCH`, ejecutar una vez:

```powershell
& python $Runner --project-root $Project --execute
if ($LASTEXITCODE -ne 0) { throw 'CHVIS202_FAILED_STOP_FIRST_FAILURE_NO_RETRY' }
```

CHVIS202 es un run nuevo. No ejecutar CHVIS200/CHVIS201 ni limpiar `v15`, `v16` o los outputs parciales. Si falla después de crear su marcador, preservar `v17` y preparar otro sucesor con nuevo run/P14.

## Restricciones

G4 visual-only. Sin Challenge relaunch; sin Loop recomposition; sin audio/WAV, FFprobe, mux, encode, D3, dispatch, G5 ni release. C11C Freeze y D4.8 V2 permanecen anclas SHA protegidas. `E6_ACCEPTED=0/18` hasta completar revisión humana de los 306 PNG.
