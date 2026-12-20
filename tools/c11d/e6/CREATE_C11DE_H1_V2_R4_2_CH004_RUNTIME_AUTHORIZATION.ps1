#requires -Version 5.1
[CmdletBinding()]
param(
    [string]$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS',
    [string]$RequestId = 'C11DE-H1-V2-R4-2-CH004-REVIEW',
    [Parameter(Mandatory=$true)][string]$ApprovalText
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2.0

$Tokens = $null
$ParseErrors = $null
[void][System.Management.Automation.Language.Parser]::ParseFile($PSCommandPath, [ref]$Tokens, [ref]$ParseErrors)
if ($ParseErrors.Count -gt 0) { throw 'C11DE_H1_R4_2_AUTH_HELPER_PS51_AST_FAILED' }
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'C11DE_H1_R4_2_REQUIRES_WINDOWS_POWERSHELL_51' }

$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { throw 'C11DE_H1_R4_2_PROJECT_ROOT_MISSING' }
if ($RequestId -ne 'C11DE-H1-V2-R4-2-CH004-REVIEW') { throw 'C11DE_H1_R4_2_REQUEST_ID_NOT_ALLOWED' }

$RelativePrepared = ('artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4_2/' + $RequestId).Replace('/', '\')
$Prepared = Join-Path $ProjectRoot $RelativePrepared
$TemplatePath = Join-Path $Prepared 'RUNTIME_AUTHORIZATION_TEMPLATE_V2.json'
$IntentPath = Join-Path $Prepared 'E1_INTENT_V1.json'
$EnvelopePath = Join-Path $Prepared 'D_EDITORIAL_ENVELOPE_V1.json'
$EnvelopeSidecarPath = $EnvelopePath + '.sha256'
$DerivedPath = Join-Path $Prepared 'C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_2.ps1'
$LaunchSpecPath = Join-Path $Prepared 'C_FACTORY_LAUNCH_SPEC_V2_R4_2.json'
$AuthorizationRelative = ('artifacts/authorizations/c11de_challenge_h1_v2_r4_2/' + $RequestId + '.json').Replace('/', '\')
$AuthorizationPath = Join-Path $ProjectRoot $AuthorizationRelative
$AuthorizationSidecarPath = $AuthorizationPath + '.sha256'

function Get-Sha([string]$Path) {
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Assert-File([string]$Path, [string]$Label) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { throw ('C11DE_H1_R4_2_FILE_MISSING:{0}:{1}' -f $Label, $Path) }
}
function Assert-Sidecar([string]$Path) {
    Assert-File $Path 'SIDECAR_TARGET'
    Assert-File ($Path + '.sha256') 'SIDECAR_FILE'
    $actual = Get-Sha $Path
    $sidecar = (Get-Content -LiteralPath ($Path + '.sha256') -Raw).Trim()
    $expected = ('{0}  {1}' -f $actual, [IO.Path]::GetFileName($Path))
    if ($sidecar -ne $expected) { throw ('C11DE_H1_R4_2_SIDECAR_MISMATCH:{0}' -f $Path) }
    return $actual
}

foreach ($path in @($TemplatePath, $IntentPath, $EnvelopePath, $DerivedPath, $LaunchSpecPath)) { Assert-File $path 'PREPARED_ARTIFACT' }
$templateSha = Assert-Sidecar $TemplatePath
$intentSha = Assert-Sidecar $IntentPath
$envelopeSha = Assert-Sidecar $EnvelopePath
$derivedSha = Assert-Sidecar $DerivedPath
$launchSpecSha = Assert-Sidecar $LaunchSpecPath
$template = Get-Content -LiteralPath $TemplatePath -Raw | ConvertFrom-Json
$intent = Get-Content -LiteralPath $IntentPath -Raw | ConvertFrom-Json
$envelope = Get-Content -LiteralPath $EnvelopePath -Raw | ConvertFrom-Json
$launchSpec = Get-Content -LiteralPath $LaunchSpecPath -Raw | ConvertFrom-Json

if ($template.schema -ne 'C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V2' -or $template.approval_status -ne 'NOT_APPROVED') { throw 'C11DE_H1_R4_2_AUTH_TEMPLATE_STATUS_INVALID' }
if ($template.request_id -ne $RequestId -or $template.challenge_id -ne 'CHALLENGE_004') { throw 'C11DE_H1_R4_2_AUTH_TEMPLATE_IDENTITY_INVALID' }
if ($template.project_root -ne $ProjectRoot) { throw 'C11DE_H1_R4_2_PROJECT_ROOT_IDENTITY_INVALID' }
if ($template.e1_intent_file_sha256 -ne $intentSha -or $template.envelope_sha256 -ne $envelopeSha -or $template.derived_launcher_sha256 -ne $derivedSha) { throw 'C11DE_H1_R4_2_PREPARED_FILE_SHA_IDENTITY_INVALID' }
if ($intent.intent_sha256 -ne $template.e1_intent_sha256 -or $launchSpec.e1_intent_sha256 -ne $template.e1_intent_sha256 -or $launchSpec.e1_intent_file_sha256 -ne $intentSha -or $envelope.e1_intent.intent_sha256 -ne $template.e1_intent_sha256) { throw 'C11DE_H1_R4_2_E1_INTENT_SEMANTIC_OR_FILE_SHA_LINK_INVALID' }
if ($launchSpec.envelope_sha256 -ne $envelopeSha -or $launchSpec.c_launcher.derived_script_sha256 -ne $derivedSha) { throw 'C11DE_H1_R4_2_LAUNCH_SPEC_SHA_IDENTITY_INVALID' }
if ($envelope.challenge_id -ne 'CHALLENGE_004' -or $envelope.status -ne 'PREPARED_E1_NOT_DISPATCHED') { throw 'C11DE_H1_R4_2_ENVELOPE_IDENTITY_INVALID' }
if ($envelope.e1_intent.request.request_id -ne $RequestId -or $envelope.e1_intent.request.selection.variant_id -ne 'CHALLENGE_004') { throw 'C11DE_H1_R4_2_ENVELOPE_NESTED_REQUEST_IDENTITY_INVALID' }
if ([int]$template.gameplay_seed -ne 314159 -or [int]$template.music_seed -ne 840001) { throw 'C11DE_H1_R4_2_SEED_TEMPLATE_INVALID' }
if ([int]$intent.seed_domains.gameplay.value -ne 314159 -or [int]$intent.seed_domains.music.value -ne 840001) { throw 'C11DE_H1_R4_2_E1_SEED_DOMAIN_INVALID' }
if ([int]$envelope.e1_intent.seed_domains.gameplay.value -ne 314159 -or [int]$envelope.e1_intent.seed_domains.music.value -ne 840001) { throw 'C11DE_H1_R4_2_ENVELOPE_SEED_DOMAIN_INVALID' }
if ([int]$template.source_fps -ne 60 -or [int]$template.source_frames -ne 900 -or [int]$template.delivery_fps -ne 30 -or [int]$template.delivery_frames -ne 450) { throw 'C11DE_H1_R4_2_TIMEBASE_INVALID' }
if ($template.audio_enabled -ne $false -or $template.d3_enabled -ne $false -or $template.mux_enabled -ne $false -or $template.release_authority -ne 'NONE') { throw 'C11DE_H1_R4_2_FORBIDDEN_SCOPE_IN_TEMPLATE' }
if (@($template.runtime_scopes).Count -ne 3 -or @($template.runtime_scopes | Where-Object { $_ -in @('GODOT_MOVIE_MAKER','FFMPEG_FINAL_VIDEO','FFPROBE_FINAL_QC') }).Count -ne 3) { throw 'C11DE_H1_R4_2_RUNTIME_SCOPES_INVALID' }
if ($template.output_root -ne $launchSpec.review_runtime_output_root) { throw 'C11DE_H1_R4_2_OUTPUT_ROOT_IDENTITY_INVALID' }
if (Test-Path -LiteralPath (Join-Path $ProjectRoot ($template.output_root.Replace('/', '\')))) { throw 'C11DE_H1_R4_2_RUNTIME_OUTPUT_ROOT_ALREADY_EXISTS' }

$ExpectedIntentRelative = ('artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4_2/' + $RequestId + '/E1_INTENT_V1.json')
if ($template.e1_intent_relative_path -ne $ExpectedIntentRelative -or $launchSpec.e1_intent_relative_path -ne $ExpectedIntentRelative) { throw 'C11DE_H1_R4_2_E1_INTENT_RELATIVE_PATH_INVALID' }
$RequiredPhrase = [string]$template.required_approval_text
if ([string]::IsNullOrWhiteSpace($RequiredPhrase) -or $ApprovalText -cne $RequiredPhrase) { throw 'C11DE_H1_R4_2_OPERATOR_APPROVAL_PHRASE_MISMATCH' }

$SourcePins = @(
    @{ Path='release\C11C_FREEZE_PACKAGE_MANIFEST.json'; Sha='e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953' },
    @{ Path='tools\prototypes\c11c_bulk\run_c11c_challenge_production.ps1'; Sha='c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5' },
    @{ Path='GeneradorMaestro.gd'; Sha='d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82' },
    @{ Path='Main.tscn'; Sha='5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7' },
    @{ Path='tools\c11d\d9\C11EChallengeLiveEditorialConsumer.gd'; Sha='c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc' },
    @{ Path='tools\c11d\d9\c11e_challenge_editorial_presentation_adapter.gd'; Sha='d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846' },
    @{ Path='c11c-suite\c11c-producer\c11e_production_service.py'; Sha='e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87' },
    @{ Path='definitions\c11d\production\C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json'; Sha='764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5' },
    @{ Path='docs\current\d\D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md'; Sha='3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461' },
    @{ Path='tools\c11d\e6\c11de_challenge_c_factory_h1_v2.py'; Sha='2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c' }
)
foreach ($pin in $SourcePins) {
    $path = Join-Path $ProjectRoot $pin.Path
    Assert-File $path $pin.Path
    if ((Get-Sha $path) -ne $pin.Sha) { throw ('C11DE_H1_R4_2_SOURCE_PIN_MISMATCH:{0}' -f $pin.Path) }
}

foreach ($toolName in @('godot','ffmpeg','ffprobe')) {
    $tool = $template.toolchain.$toolName
    Assert-File ([string]$tool.path) ('TOOLCHAIN_' + $toolName)
    if ((Get-Sha ([string]$tool.path)) -ne ([string]$tool.sha256)) { throw ('C11DE_H1_R4_2_TOOLCHAIN_SHA_MISMATCH:{0}' -f $toolName) }
}
if ($template.timeouts_seconds.godot -ne 900 -or $template.timeouts_seconds.ffmpeg -ne 900 -or $template.timeouts_seconds.ffprobe -ne 120) { throw 'C11DE_H1_R4_2_TIMEOUT_POLICY_MISMATCH' }
if ($template.process_counts.godot -ne 1 -or $template.process_counts.ffmpeg -ne 1 -or $template.process_counts.ffprobe -ne 2) { throw 'C11DE_H1_R4_2_PROCESS_COUNT_POLICY_MISMATCH' }

if ((Test-Path -LiteralPath $AuthorizationPath) -or (Test-Path -LiteralPath $AuthorizationSidecarPath)) { throw 'C11DE_H1_R4_2_AUTHORIZATION_ALREADY_EXISTS' }
$authorization = $template | ConvertTo-Json -Depth 40 | ConvertFrom-Json
$authorization.approval_status = 'APPROVED_BY_OPERATOR'
$authorization.approval_text = $ApprovalText
$authorization.runtime_authorized = $true
$authorization.operator_approved_at_utc = [DateTime]::UtcNow.ToString('o')
if ($authorization.schema -ne 'C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V2' -or $authorization.runtime_authorized -ne $true) { throw 'C11DE_H1_R4_2_AUTHORIZATION_SCHEMA_POSTIMAGE_INVALID' }
$authorization_bytes_text = ($authorization | ConvertTo-Json -Depth 40) + [Environment]::NewLine
$utf8 = New-Object System.Text.UTF8Encoding($false)
$authorization_bytes = $utf8.GetBytes($authorization_bytes_text)
$authorization_sha = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($authorization_bytes)).Replace('-', '').ToLowerInvariant()
$sidecar_text = ('{0}  {1}{2}' -f $authorization_sha, [IO.Path]::GetFileName($AuthorizationPath), [Environment]::NewLine)

$parent = Split-Path -Parent $AuthorizationPath
if (-not (Test-Path -LiteralPath $parent -PathType Container)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
$temp = $AuthorizationPath + '.tmp_' + [Guid]::NewGuid().ToString('N')
$tempSidecar = $temp + '.sha256'
$authorizationMoved = $false
try {
    [IO.File]::WriteAllBytes($temp, $authorization_bytes)
    [IO.File]::WriteAllText($tempSidecar, $sidecar_text, $utf8)
    if ((Get-Sha $temp) -ne $authorization_sha) { throw 'C11DE_H1_R4_2_AUTHORIZATION_POSTWRITE_SHA_MISMATCH' }
    Move-Item -LiteralPath $temp -Destination $AuthorizationPath -ErrorAction Stop
    $authorizationMoved = $true
    Move-Item -LiteralPath $tempSidecar -Destination $AuthorizationSidecarPath -ErrorAction Stop
    if ((Get-Sha $AuthorizationPath) -ne $authorization_sha) { throw 'C11DE_H1_R4_2_AUTHORIZATION_FINAL_SHA_MISMATCH' }
    $finalSidecar = (Get-Content -LiteralPath $AuthorizationSidecarPath -Raw).Trim()
    if ($finalSidecar -ne ('{0}  {1}' -f $authorization_sha, [IO.Path]::GetFileName($AuthorizationPath))) { throw 'C11DE_H1_R4_2_AUTHORIZATION_FINAL_SIDECAR_MISMATCH' }
} catch {
    if ($authorizationMoved -and (Test-Path -LiteralPath $AuthorizationPath)) { Remove-Item -LiteralPath $AuthorizationPath -Force -ErrorAction SilentlyContinue }
    if (Test-Path -LiteralPath $AuthorizationSidecarPath) { Remove-Item -LiteralPath $AuthorizationSidecarPath -Force -ErrorAction SilentlyContinue }
    throw
} finally {
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Force -ErrorAction SilentlyContinue }
    if (Test-Path -LiteralPath $tempSidecar) { Remove-Item -LiteralPath $tempSidecar -Force -ErrorAction SilentlyContinue }
}

Write-Host 'C11DE_H1_R4_2_AUTHORIZATION=CREATED_BY_EXPLICIT_OPERATOR_PHRASE'
Write-Host ('AUTHORIZATION_PATH=' + $AuthorizationPath)
Write-Host ('AUTHORIZATION_SHA256=' + $authorization_sha)
Write-Host 'RUNTIME=NOT_INVOKED;MEDIA_OUTPUTS=0'
