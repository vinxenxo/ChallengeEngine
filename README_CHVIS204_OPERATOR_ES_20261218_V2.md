# Smoke18 G4 — CHVIS204 V2: corrección definitiva del pin D4.8

Fecha: 18 de diciembre de 2026.

## Estado heredado y causa raíz

CHVIS203 V2 quedó instalado en el checkout activo: 24/24 payloads, segunda pasada 24 idénticos y 16/16 pruebas. Su preflight falló antes de ejecución por `G4_MANIFEST_ID_OR_SCOPE_INVALID`; CHVIS204 separó correctamente `RUN_ID` y `MANIFEST_ID`.

CHVIS204 V1 no instaló ningún payload. Su `ValidateOnly` y ambos intentos de Apply se detuvieron dentro de `live(root)` con `PROTECTED_ANCHOR_MISMATCH` para D4.8. El valor codificado por el materializador V1 tenía 63 caracteres: omitió una `d` después de `ca28`. El hash real informado por la lectura del checkout tiene 64 caracteres:

`0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`

C11C Freeze coincidió. D4.8 no debe editarse ni sustituirse para acomodar el instalador. Al detenerse la validación de anclas antes de preparar operaciones no se escribió ningún payload; por eso `unittest discover` encontró cero pruebas: el fichero de prueba todavía no estaba instalado. No es un fallo de la suite.

## Corrección CHVIS204 V2

- El materializador usa el SHA-256 D4.8 completo de 64 caracteres y valida formato hexadecimal y longitud antes de leer el checkout.
- También exige que el pin `protected_d48_v2_sha256` del manifiesto coincida exactamente con ese mismo digest.
- El fichero `C11E_MASTER_HANDOVER_20261218_V65.md` corrige una segunda variante documental de 65 caracteres; todos los prompts del paquete usan el hash de 64 caracteres anterior.
- Los documentos se versionan a README V2, Correction V2, Master Handover V2, Continuation V59, First Prompt V51, Master Handover V65 y Next Window Start V291. Ningún destino V1 se reutiliza.
- El runner, el manifiesto de ejecución, P14, run ID, scope y composición Drill permanecen sin cambios con respecto a CHVIS204 V1. La corrección es del materializador y de documentación únicamente.

## Identidad de ejecución conservada

- Run: `CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40`.
- Manifest ID: `SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH`.
- P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS204`.
- Runner: `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis204_v1.py`.
- Runner SHA-256: `bfa38a9a1586ebfd17c6b4b294fc820b4f4265042de429a7664808c49beb22fe`.
- Nueva raíz: `artifacts/tests/c11e/e6_g4_smoke18_visual_v19`.
- Reutilización read-only: Challenge 18/18 y Loop 6/6, 3.990 frames.
- Trabajo nuevo: Drill 6 filas, 4.380 composiciones, 54 PNG.

## Aplicación

Descargar ZIP y materializador en `Downloads`; ejecutar desde Windows PowerShell 5.1:

```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Zip = 'C:\Users\vinxe\Downloads\SMOKE18_CHVIS204_DRILL_REGION_MANIFEST_ID_FIX_20261218_V2.zip'
$Apply = 'C:\Users\vinxe\Downloads\APPLY_SMOKE18_CHVIS204_SUCCESSOR_V2.py'
Set-Location $Project
& python $Apply --project-root $Project --archive $Zip --validate-only
if ($LASTEXITCODE -ne 0) { throw 'CHVIS204_V2_VALIDATE_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS204_V2_APPLY_PASS1_FAILED' }
& python $Apply --project-root $Project --archive $Zip --apply
if ($LASTEXITCODE -ne 0) { throw 'CHVIS204_V2_APPLY_PASS2_FAILED' }
& python -m unittest discover -s tests\c11e -p 'test_chvis204_manifest_identity_and_drill_region_compat.py' -v
if ($LASTEXITCODE -ne 0) { throw 'CHVIS204_V2_TESTS_FAILED' }
```

Then verify the exact runner SHA-256 above and run `--preflight-only`. Do not execute until active-checkout preflight passes. If any gate fails, preserve evidence and stop. No same-run retry after a one-shot marker exists.

## Governance

C11C Freeze, D4.8 R1V V2 and D-only compositor V3 remain protected and unchanged. No Challenge relaunch, Loop recomposition, FFprobe, audio decode/generation, mux, encode, dispatch, G5 or release. `E6_ACCEPTED=0/18_PENDING_HUMAN_VISUAL_REVIEW`; `release_authority=NONE`.
