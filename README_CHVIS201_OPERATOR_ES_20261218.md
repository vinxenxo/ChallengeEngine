# CHVIS201 V2 — corrección de regiones Drill y materializador (2026-12-18)

## Diagnóstico cerrado

El ZIP `e6_g4_smoke18_visual_v15.zip` confirma que CHVIS200 terminó Challenge (18/18 invocaciones, 117 pares, 234 PNG) y Loop (6/6 filas, 3.990 fotogramas, 18 PNG). El primer fotograma Drill se detuvo porque `compose_drill_frame()` llamó al helper `_qimage_rgb_bytes()` sobre cuatro imágenes recortadas (`body_before`, `body_after`, `footer_before`, `footer_after`). Ese helper es deliberadamente full-frame 720×1280 RGB888, por lo que su excepción fue un contrato de helper mal aplicado a crops internos; no prueba que el frame RGB24 de FFmpeg sea inválido.

## Qué cambia CHVIS201

- No modifica el compositor D-only V3 en disco ni sus pins. Aplica en memoria un AST: mantiene las cinco protecciones `.setsize()` CHVIS200 y redirige únicamente las cuatro comparaciones body/footer a un helper de regiones RGB888 que respeta el stride, elimina padding de scanlines y devuelve `(width, height, packed_bytes)`.
- Conserva una comprobación separada y estricta del frame fuente: 720×1280, `RGB888`, stride 2.160 y 2.764.800 bytes.
- Verifica y reutiliza, en modo solo lectura, los 6 recibos Challenge/234 PNG/18 invocaciones de CHVIS200 y los seis recibos Loop/3.990 hashes/18 PNG. No vuelve a ejecutar Challenge ni Loop.
- Crea una raíz nueva `...visual_v16`; ejecuta sólo Drill: 6 filas, 4.380 composiciones y 54 PNG de revisión. STOP_FIRST_FAILURE, sin reintentos.

## Nota V2: precondición D4.8 y test discovery

La primera versión del materializador contenía un digest D4.8 mal copiado de 63 caracteres. El SHA-256 correcto de `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` es `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (64 caracteres). Se verificó contra el snapshot base y coincide con el checkout del operador. El archivo protegido no debe modificarse. El materializador V2 comprueba además la longitud/formato de todos los pins SHA-256 antes de continuar.

El test se ejecuta mediante `unittest discover`; el path dotted `tests.c11e...` no es válido en este checkout porque `tests/c11e` no constituye un paquete importable.

## Apply ADD_ONLY directo en checkout activo

No extraer el ZIP sobre el checkout. Ejecutar dos pasadas de este materializador, siempre sobre `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Zip = 'C:\Users\vinxe\Downloads\SMOKE18_CHVIS201_DRILL_REGION_COMPAT_20261218_V2.zip'
$Apply = 'C:\Users\vinxe\Downloads\APPLY_SMOKE18_CHVIS201_SUCCESSOR_V2.py'
Set-Location $Project
& python $Apply --project-root $Project --archive $Zip --validate-only
if ($LASTEXITCODE -ne 0) { throw 'CHVIS201_VALIDATE_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS201_APPLY_PASS1_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS201_APPLY_PASS2_FAILED' }
& python -m unittest discover -s tests\c11e -p 'test_chvis201_drill_region_compat.py' -v
if ($LASTEXITCODE -ne 0) { throw 'CHVIS201_TESTS_FAILED' }
```

## Preflight y único execute

```powershell
$Runner = Join-Path $Project 'tools\c11d\e6\c11e_smoke18_g4_resume_runner_chvis201_v1.py'
& python $Runner --project-root $Project --preflight-only
if ($LASTEXITCODE -ne 0) { throw 'CHVIS201_PREFLIGHT_FAILED_NO_EXECUTE' }
& python $Runner --project-root $Project --execute
if ($LASTEXITCODE -ne 0) { throw 'CHVIS201_EXECUTION_FAILED_STOP_FIRST_FAILURE_NO_RETRY' }
```

No ejecutar de nuevo CHVIS200 ni limpiar `v15`. Si CHVIS201 falla, conservar `v16` completo y su primer error; se prepara un sucesor distinto.

## Límites

G4 visual TEST_ONLY. No audio, WAV, música, FFprobe, mux, encode, dispatch, BatchId, G5 ni release. E6 seguirá 0/18 hasta la revisión visual humana. C11-C y D4.8 V2 permanecen byte-inmutables.
