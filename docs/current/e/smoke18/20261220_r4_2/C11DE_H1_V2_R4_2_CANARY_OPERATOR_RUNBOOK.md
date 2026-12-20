# Runbook operador — H1 V2 R4.2 CH004

## Instalación ADD_ONLY

Extrae el bundle en una carpeta nueva de Downloads, verifica el SHA-256 con el sidecar y ejecuta `RUN_C11DE_H1_V2_R4_2_INSTALL_AND_VERIFY_20261220.ps1`. El orquestador analiza los tres scripts PS1 del instalador en Windows PowerShell 5.1, comprueba los 10 pins, valida los paquetes, aplica 9 documentos y 5 archivos nuevos de código, repite en modo idempotente y verifica recibos. No reemplaza R4.1, R3 ni el launcher C. Runtime NOT_INVOKED.

## Tests y preparación en el checkout

```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
Set-Location -LiteralPath $Project
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$Request = 'tools\c11d\e6\fixtures\h1_v2_r4_2\C11DE_H1_V2_R4_2_CH004_REVIEW_REQUEST_V1.json'
$RequestId = 'C11DE-H1-V2-R4-2-CH004-REVIEW'

& $Python -B tests\c11de\test_c11de_challenge_c_factory_h1_v2_r4_2.py -v
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_2_TESTS_FAILED' }

& $Python -B tools\c11d\e6\c11de_challenge_c_factory_h1_v2_r4_2.py --project-root $Project --request $Request --origin TEST --mode ValidateOnly
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_2_VALIDATE_ONLY_FAILED' }

& $Python -B tools\c11d\e6\c11de_challenge_c_factory_h1_v2_r4_2.py --project-root $Project --request $Request --origin TEST --mode PrepareOnly
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_2_PREPARE_ONLY_FAILED' }

$Prepared = Join-Path $Project ('artifacts\tests\c11e\c11de_challenge_factory_h1_v2_r4_2\' + $RequestId)
$Scripts = @(
    (Join-Path $Project 'tools\c11d\e6\CREATE_C11DE_H1_V2_R4_2_CH004_RUNTIME_AUTHORIZATION.ps1'),
    (Join-Path $Project 'tools\c11d\e6\RUN_C11DE_H1_V2_R4_2_CH004_CANARY.ps1'),
    (Join-Path $Prepared 'C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_2.ps1')
)
foreach ($Script in $Scripts) {
    if (-not (Test-Path -LiteralPath $Script -PathType Leaf)) { throw "H1_R4_2_PS_SCRIPT_MISSING:$Script" }
    $Tokens = $null; $Errors = $null
    [void][System.Management.Automation.Language.Parser]::ParseFile($Script, [ref]$Tokens, [ref]$Errors)
    if ($Errors.Count -gt 0) { $Errors | Format-List; throw "H1_R4_2_PS51_AST_FAILED:$Script" }
    Write-Host "H1_R4_2_PS51_AST=PASS $Script"
}

$ManifestText = Get-Content -LiteralPath (Join-Path $Prepared 'C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_2.ps1') -Raw
if ([regex]::Matches($ManifestText, "(?m)^\s*color_range='tv'\s*$").Count -ne 1) { throw 'H1_R4_2_COLOR_RANGE_KEY_CARDINALITY_INVALID' }
if ([regex]::Matches($ManifestText, "(?m)^\s*video_profile='high'\s*$").Count -ne 1) { throw 'H1_R4_2_VIDEO_PROFILE_KEY_CARDINALITY_INVALID' }

$Authorization = Join-Path $Project ('artifacts\authorizations\c11de_challenge_h1_v2_r4_2\' + $RequestId + '.json')
if (Test-Path -LiteralPath $Authorization) { throw 'H1_R4_2_UNEXPECTED_AUTHORIZATION_FILE' }
$Template = Get-Content -LiteralPath (Join-Path $Prepared 'RUNTIME_AUTHORIZATION_TEMPLATE_V2.json') -Raw | ConvertFrom-Json
Write-Host 'H1_R4_2_REQUIRED_APPROVAL_TEXT_BEGIN'
Write-Output $Template.required_approval_text
Write-Host 'H1_R4_2_REQUIRED_APPROVAL_TEXT_END'
Write-Host 'RUNTIME=HELD;MEDIA_OUTPUTS=0;AUTHORIZATION=NOT_CREATED'
```

## Toolchain SHA, sólo lectura

Ejecutar después de `PrepareOnly`; esta sección no inicia procesos:

```powershell
foreach ($Name in @('godot','ffmpeg','ffprobe')) {
    $Tool = $Template.toolchain.$Name
    if (-not (Test-Path -LiteralPath $Tool.path -PathType Leaf)) { throw ("H1_R4_2_TOOL_MISSING:{0}" -f $Name) }
    $Actual = (Get-FileHash -LiteralPath $Tool.path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($Actual -ne $Tool.sha256.ToLowerInvariant()) { throw ("H1_R4_2_TOOL_SHA_MISMATCH:{0}" -f $Name) }
    Write-Host ("H1_R4_2_TOOLCHAIN=PASS {0}" -f $Name)
}
```

## Prohibiciones de esta fase

No ejecutar `CREATE_C11DE_H1_V2_R4_2_CH004_RUNTIME_AUTHORIZATION.ps1`, no crear autorización, no ejecutar el wrapper y no pasar `-ExecuteCanary` hasta que los resultados de Windows y la frase SHA-bound R4.2 se revisen. No usar la frase R4.1. El canario H1 es silencioso; D3/audio/mux/G5 requieren su propia autorización. No reintentar un output parcial.
