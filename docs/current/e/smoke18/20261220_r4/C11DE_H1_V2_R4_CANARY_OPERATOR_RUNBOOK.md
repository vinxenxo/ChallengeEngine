# Runbook operador — H1 V2 R4 CH004

## Instalación

El overlay R4 es ADD_ONLY. Comprueba el pin del módulo H1 V2 R3 que reutiliza, las fuentes C protegidas, los miembros del paquete, sidecars, ruta máxima y AST PowerShell 5.1 del instalador y de los dos helpers. No reemplaza el launcher C ni el código R3.

## Preparación

Ejecutar desde el checkout:

```powershell
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$Request = 'tools\c11d\e6\fixtures\h1_v2_r4\C11DE_H1_V2_R4_CH004_REVIEW_REQUEST_V1.json'

& $Python tools\c11d\e6\c11de_challenge_c_factory_h1_v2_r4.py --project-root $Project --request $Request --origin TEST --mode ValidateOnly
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_VALIDATE_ONLY_FAILED' }

& $Python tools\c11d\e6\c11de_challenge_c_factory_h1_v2_r4.py --project-root $Project --request $Request --origin TEST --mode PrepareOnly
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_PREPARE_ONLY_FAILED' }
```

Resultado: 14 ficheros de metadata, cero medios, cero invocaciones. No se crea autorización aprobada.

## Verificación PowerShell 5.1

Parsear con `[System.Management.Automation.Language.Parser]::ParseFile()`:

- `tools\c11d\e6\CREATE_C11DE_H1_V2_R4_CH004_RUNTIME_AUTHORIZATION.ps1`
- `tools\c11d\e6\RUN_C11DE_H1_V2_R4_CH004_CANARY.ps1`
- `artifacts\tests\c11e\c11de_challenge_factory_h1_v2_r4\C11DE-H1-V2-R4-CH004-REVIEW\C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4.ps1`

Comprobar el SHA real de Godot, FFmpeg y FFprobe contra `RUNTIME_AUTHORIZATION_TEMPLATE_V2.json`. Este bloque sólo lee archivos y no crea autorización:

```powershell
$Template = Get-Content -LiteralPath (Join-Path $Prepared 'RUNTIME_AUTHORIZATION_TEMPLATE_V2.json') -Raw | ConvertFrom-Json
foreach ($Name in @('godot','ffmpeg','ffprobe')) {
    $Tool = $Template.toolchain.$Name
    if (-not (Test-Path -LiteralPath $Tool.path -PathType Leaf)) { throw ("H1_R4_TOOL_MISSING:{0}" -f $Name) }
    $Actual = (Get-FileHash -LiteralPath $Tool.path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($Actual -ne $Tool.sha256.ToLowerInvariant()) { throw ("H1_R4_TOOL_SHA_MISMATCH:{0}" -f $Name) }
    Write-Host ("H1_R4_TOOLCHAIN=PASS {0}" -f $Name)
}
```

No cambiar un pin para hacer pasar la prueba. Si un binario difiere, detenerse y reconciliar la instalación del toolchain antes de continuar.

## Autorización

La plantilla contiene `approval_status=NOT_APPROVED`, `runtime_authorized=false`, `approval_text` vacío y `required_approval_text` exacto. Los hashes semántico y de archivo de E1 se verifican por separado. No copiar una frase de staging: utilizar la que el checkout haya generado. La herramienta de autorización exige esa frase completa y sólo escribe el registro JSON y su sidecar; no lanza ningún proceso.

## Ejecución física

Sólo después de que el operador apruebe esa frase exacta se ejecutará:

```powershell
& tools\c11d\e6\RUN_C11DE_H1_V2_R4_CH004_CANARY.ps1 -ProjectRoot $Project -RequestId 'C11DE-H1-V2-R4-CH004-REVIEW' -ExecuteCanary
if (-not $?) { throw 'H1_R4_CH004_CANARY_FAILED' }
```

No ejecutar dos veces. El runner rechaza un output root existente y no sobrescribe resultados. No añadir `-Force`, `-KeepAvi`, `-ExportGif`, audio ni mux.

## Resultado esperado

Un único MP4 CH004 720×1280, 30 fps, 450 frames, 15 s, H.264 High, `yuv420p`, rango TV y cero audio; un manifiesto y recibo con hashes. Human visual review queda pendiente.
