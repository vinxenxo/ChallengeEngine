# Runbook operador — H1 V2 R4.1 CH004

## Instalación ADD_ONLY

Extrae el bundle en una carpeta nueva de Downloads, comprueba el SHA-256 contra el sidecar y ejecuta `RUN_C11DE_H1_V2_R4_1_INSTALL_AND_VERIFY_20261220.ps1`. El orquestador analiza los tres scripts PS1 del instalador en PowerShell 5.1, comprueba los 10 pins, valida los paquetes, aplica 9 documentos y 5 archivos nuevos de código, repite en modo idempotente y verifica recibos. No reemplaza ningún archivo R4, R3 ni el launcher C. Runtime NOT_INVOKED.

## Pruebas y preparación desde el checkout

Usar rutas exactas y detenerse ante cualquier exit code distinto de cero:

```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
Set-Location -LiteralPath $Project
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$Request = 'tools\c11d\e6\fixtures\h1_v2_r4_1\C11DE_H1_V2_R4_1_CH004_REVIEW_REQUEST_V1.json'
$RequestId = 'C11DE-H1-V2-R4-1-CH004-REVIEW'

& $Python -B tests\c11de\test_c11de_challenge_c_factory_h1_v2_r4_1.py -v
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_1_TESTS_FAILED' }

& $Python -B tools\c11d\e6\c11de_challenge_c_factory_h1_v2_r4_1.py --project-root $Project --request $Request --origin TEST --mode ValidateOnly
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_1_VALIDATE_ONLY_FAILED' }

& $Python -B tools\c11d\e6\c11de_challenge_c_factory_h1_v2_r4_1.py --project-root $Project --request $Request --origin TEST --mode PrepareOnly
if ($LASTEXITCODE -ne 0) { throw 'H1_R4_1_PREPARE_ONLY_FAILED' }

$Prepared = Join-Path $Project ('artifacts\tests\c11e\c11de_challenge_factory_h1_v2_r4_1\' + $RequestId)
$Scripts = @(
    (Join-Path $Project 'tools\c11d\e6\CREATE_C11DE_H1_V2_R4_1_CH004_RUNTIME_AUTHORIZATION.ps1'),
    (Join-Path $Project 'tools\c11d\e6\RUN_C11DE_H1_V2_R4_1_CH004_CANARY.ps1'),
    (Join-Path $Prepared 'C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_1.ps1')
)
foreach ($Script in $Scripts) {
    if (-not (Test-Path -LiteralPath $Script -PathType Leaf)) { throw "H1_R4_1_PS_SCRIPT_MISSING:$Script" }
    $Tokens = $null; $Errors = $null
    [void][System.Management.Automation.Language.Parser]::ParseFile($Script, [ref]$Tokens, [ref]$Errors)
    if ($Errors.Count -gt 0) { $Errors | Format-List; throw "H1_R4_1_PS51_AST_FAILED:$Script" }
    Write-Host "H1_R4_1_PS51_AST=PASS $Script"
}

$Authorization = Join-Path $Project ('artifacts\authorizations\c11de_challenge_h1_v2_r4_1\' + $RequestId + '.json')
if (Test-Path -LiteralPath $Authorization) { throw 'H1_R4_1_UNEXPECTED_AUTHORIZATION_FILE' }
$Template = Get-Content -LiteralPath (Join-Path $Prepared 'RUNTIME_AUTHORIZATION_TEMPLATE_V2.json') -Raw | ConvertFrom-Json
Write-Host 'H1_R4_1_REQUIRED_APPROVAL_TEXT_BEGIN'
Write-Output $Template.required_approval_text
Write-Host 'H1_R4_1_REQUIRED_APPROVAL_TEXT_END'
Write-Host 'RUNTIME=HELD;MEDIA_OUTPUTS=0;AUTHORIZATION=NOT_CREATED'
```

**Importante sobre las rutas AST:** se construyen como rutas absolutas con `Join-Path $Project`. No pasar rutas relativas a `ParseFile()`: el directorio de trabajo .NET puede no coincidir con la ubicación aparente del prompt de PowerShell.

## Verificación independiente del toolchain

Sólo después de que `PrepareOnly` haya terminado correctamente, ejecutar el bloque de verificación de SHA de Godot, FFmpeg y FFprobe incluido más abajo. El bloque sólo lee archivos. No actualizar pins automáticamente ni ejecutar herramientas como parte de esta comprobación.

```powershell
foreach ($Name in @('godot','ffmpeg','ffprobe')) {
    $Tool = $Template.toolchain.$Name
    if (-not (Test-Path -LiteralPath $Tool.path -PathType Leaf)) { throw ("H1_R4_1_TOOL_MISSING:{0}" -f $Name) }
    $Actual = (Get-FileHash -LiteralPath $Tool.path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($Actual -ne $Tool.sha256.ToLowerInvariant()) { throw ("H1_R4_1_TOOL_SHA_MISMATCH:{0}" -f $Name) }
    Write-Host ("H1_R4_1_TOOLCHAIN=PASS {0}" -f $Name)
}
```

## Puerta de autorización

No ejecutar `CREATE_C11DE_H1_V2_R4_1_CH004_RUNTIME_AUTHORIZATION.ps1`, no generar JSON de autorización, no ejecutar el wrapper y no pasar `-ExecuteCanary` en esta fase. La frase exacta debe revisarse primero con las pruebas, el AST, las identidades E1 y los SHA de toolchain confirmados en Windows. La aprobación futura será específica para un intento y para el conjunto completo de hashes y límites.

## Alcance físico previsto si se autoriza más adelante

Una sola captura CH004 REVIEW_720: Godot 1, FFmpeg 1, FFprobe 2, timeouts 900/900/120 s; 900 frames de fuente a 60 fps y 450 frames de entrega a 30 fps; MP4 720×1280, H.264 High, `yuv420p/tv`, un vídeo/cero audio. Audio, D3, mux, dispatch, producción y release quedan excluidos. No reintentar un output parcial.
