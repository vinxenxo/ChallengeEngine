#requires -Version 5.1
[CmdletBinding()]
param(
    [string]$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS',
    [string]$RequestId = 'C11DE-H1-V2-R4-1-CH004-REVIEW',
    [switch]$ExecuteCanary
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2.0

$Tokens = $null
$ParseErrors = $null
[void][System.Management.Automation.Language.Parser]::ParseFile($PSCommandPath, [ref]$Tokens, [ref]$ParseErrors)
if ($ParseErrors.Count -gt 0) { throw 'C11DE_H1_R4_1_CANARY_WRAPPER_PS51_AST_FAILED' }
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'C11DE_H1_R4_1_REQUIRES_WINDOWS_POWERSHELL_51' }

if (-not $ExecuteCanary) {
    Write-Host 'C11DE_H1_V2_R4_1_CH004_CANARY=HELD'
    Write-Host 'NO_PROCESS_INVOCATIONS; ADD -ExecuteCanary ONLY AFTER OPERATOR AUTHORIZATION'
    return
}

$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { throw 'C11DE_H1_R4_1_PROJECT_ROOT_MISSING' }
if ($RequestId -ne 'C11DE-H1-V2-R4-1-CH004-REVIEW') { throw 'C11DE_H1_R4_1_REQUEST_ID_NOT_ALLOWED' }

$Prepared = Join-Path $ProjectRoot ('artifacts\tests\c11e\c11de_challenge_factory_h1_v2_r4_1\' + $RequestId)
$LaunchSpecPath = Join-Path $Prepared 'C_FACTORY_LAUNCH_SPEC_V2_R4_1.json'
$IntentPath = Join-Path $Prepared 'E1_INTENT_V1.json'
$EnvelopePath = Join-Path $Prepared 'D_EDITORIAL_ENVELOPE_V1.json'
$AuthPath = Join-Path $ProjectRoot ('artifacts\authorizations\c11de_challenge_h1_v2_r4_1\' + $RequestId + '.json')
$DerivedPath = Join-Path $Prepared 'C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_1.ps1'

function Get-Sha([string]$Path) { return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Assert-File([string]$Path, [string]$Label) { if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { throw ('C11DE_H1_R4_1_FILE_MISSING:{0}:{1}' -f $Label, $Path) } }
function Assert-Sidecar([string]$Path) {
    Assert-File $Path 'SIDECAR_TARGET'
    Assert-File ($Path + '.sha256') 'SIDECAR_FILE'
    $hash = Get-Sha $Path
    $sidecar = (Get-Content -LiteralPath ($Path + '.sha256') -Raw).Trim()
    if ($sidecar -ne ('{0}  {1}' -f $hash, [IO.Path]::GetFileName($Path))) { throw ('C11DE_H1_R4_1_SIDECAR_MISMATCH:{0}' -f $Path) }
    return $hash
}

foreach ($path in @($LaunchSpecPath, $IntentPath, $EnvelopePath, $DerivedPath, $AuthPath)) { Assert-File $path 'CANARY_INPUT' }
$null = Assert-Sidecar $LaunchSpecPath
$intentSha = Assert-Sidecar $IntentPath
$envelopeSha = Assert-Sidecar $EnvelopePath
$authSha = Assert-Sidecar $AuthPath
$derivedSha = Assert-Sidecar $DerivedPath
$launch = Get-Content -LiteralPath $LaunchSpecPath -Raw | ConvertFrom-Json
$intent = Get-Content -LiteralPath $IntentPath -Raw | ConvertFrom-Json
$envelope = Get-Content -LiteralPath $EnvelopePath -Raw | ConvertFrom-Json
$authorization = Get-Content -LiteralPath $AuthPath -Raw | ConvertFrom-Json

if ($authorization.schema -ne 'C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V2' -or $authorization.approval_status -ne 'APPROVED_BY_OPERATOR' -or $authorization.runtime_authorized -ne $true) { throw 'C11DE_H1_R4_1_RUNTIME_AUTHORIZATION_NOT_APPROVED' }
if ($authorization.approval_text -ne $authorization.required_approval_text) { throw 'C11DE_H1_R4_1_RUNTIME_AUTHORIZATION_PHRASE_MISMATCH' }
if ($authorization.request_id -ne $RequestId -or $launch.request_id -ne $RequestId -or $envelope.request_id -ne $RequestId) { throw 'C11DE_H1_R4_1_REQUEST_ID_MISMATCH' }
if ($authorization.challenge_id -ne 'CHALLENGE_004' -or $launch.challenge_id -ne 'CHALLENGE_004' -or $envelope.challenge_id -ne 'CHALLENGE_004') { throw 'C11DE_H1_R4_1_SELECTOR_MISMATCH' }
if ($envelope.e1_intent.request.request_id -ne $RequestId -or $envelope.e1_intent.request.selection.variant_id -ne 'CHALLENGE_004') { throw 'C11DE_H1_R4_1_ENVELOPE_NESTED_REQUEST_IDENTITY_INVALID' }
if ([int]$authorization.gameplay_seed -ne 314159 -or [int]$authorization.music_seed -ne 840001 -or [int]$launch.gameplay_seed -ne 314159 -or [int]$launch.music_seed -ne 840001) { throw 'C11DE_H1_R4_1_SEED_AUTHORIZATION_INVALID' }
if ([int]$intent.seed_domains.gameplay.value -ne 314159 -or [int]$intent.seed_domains.music.value -ne 840001) { throw 'C11DE_H1_R4_1_E1_SEED_DOMAIN_INVALID' }
if ([int]$envelope.e1_intent.seed_domains.gameplay.value -ne 314159 -or [int]$envelope.e1_intent.seed_domains.music.value -ne 840001) { throw 'C11DE_H1_R4_1_ENVELOPE_SEED_DOMAIN_INVALID' }
if ($authorization.e1_intent_file_sha256 -ne $intentSha -or $authorization.envelope_sha256 -ne $envelopeSha -or $authorization.derived_launcher_sha256 -ne $derivedSha -or $launch.c_launcher.derived_script_sha256 -ne $derivedSha) { throw 'C11DE_H1_R4_1_FILE_SHA_IDENTITY_MISMATCH' }
if ($intent.intent_sha256 -ne $authorization.e1_intent_sha256 -or $launch.e1_intent_sha256 -ne $authorization.e1_intent_sha256 -or $launch.e1_intent_file_sha256 -ne $intentSha -or $envelope.e1_intent.intent_sha256 -ne $authorization.e1_intent_sha256) { throw 'C11DE_H1_R4_1_E1_INTENT_SEMANTIC_OR_FILE_SHA_LINK_INVALID' }
if ($authorization.project_root -ne $ProjectRoot -or $authorization.output_root -ne $launch.review_runtime_output_root) { throw 'C11DE_H1_R4_1_PROJECT_OR_OUTPUT_ROOT_MISMATCH' }
$ExpectedIntentRelative = ('artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4_1/' + $RequestId + '/E1_INTENT_V1.json')
if ($authorization.e1_intent_relative_path -ne $ExpectedIntentRelative -or $launch.e1_intent_relative_path -ne $ExpectedIntentRelative) { throw 'C11DE_H1_R4_1_E1_INTENT_RELATIVE_PATH_INVALID' }
if ($authorization.audio_enabled -ne $false -or $authorization.d3_enabled -ne $false -or $authorization.mux_enabled -ne $false -or $authorization.release_authority -ne 'NONE') { throw 'C11DE_H1_R4_1_FORBIDDEN_SCOPE_IN_AUTHORIZATION' }
if ([int]$authorization.source_fps -ne 60 -or [int]$authorization.source_frames -ne 900 -or [int]$authorization.delivery_fps -ne 30 -or [int]$authorization.delivery_frames -ne 450) { throw 'C11DE_H1_R4_1_TIMEBASE_MISMATCH' }
if ($authorization.process_counts.godot -ne 1 -or $authorization.process_counts.ffmpeg -ne 1 -or $authorization.process_counts.ffprobe -ne 2) { throw 'C11DE_H1_R4_1_PROCESS_COUNTS_MISMATCH' }
if ($authorization.timeouts_seconds.godot -ne 900 -or $authorization.timeouts_seconds.ffmpeg -ne 900 -or $authorization.timeouts_seconds.ffprobe -ne 120) { throw 'C11DE_H1_R4_1_TIMEOUTS_MISMATCH' }
if ($envelope.status -ne 'PREPARED_E1_NOT_DISPATCHED' -or $envelope.e1_intent.request.mode -ne 'REVIEW') { throw 'C11DE_H1_R4_1_ENVELOPE_NOT_REVIEW' }

$OutputRoot = Join-Path $ProjectRoot ($authorization.output_root.Replace('/', '\'))
if (Test-Path -LiteralPath $OutputRoot) { throw 'C11DE_H1_R4_1_CANARY_OUTPUT_ROOT_ALREADY_EXISTS_NO_RETRY' }

$DerivedTokens = $null
$DerivedErrors = $null
[void][System.Management.Automation.Language.Parser]::ParseFile($DerivedPath, [ref]$DerivedTokens, [ref]$DerivedErrors)
if ($DerivedErrors.Count -gt 0) { $DerivedErrors | Format-List; throw 'C11DE_H1_R4_1_DERIVED_LAUNCHER_PS51_AST_FAILED' }

$arguments = @{
    ChallengeId = [string]$launch.challenge_id
    Seed = [int]$launch.gameplay_seed
    DeliveryProfile = [string]$launch.delivery_profile
    OutputRoot = [string]$launch.review_runtime_output_root
    NoSound = $true
    C11EEditorialEnvelope = $EnvelopePath
    C11ERuntimeAuthorizationFile = $AuthPath
}
Write-Host 'C11DE_H1_V2_R4_1_CH004_CANARY=STARTING_ONE_AUTHORIZED_REVIEW_RUN'
Write-Host ('RUNTIME_AUTHORIZATION_SHA256=' + $authSha)
Write-Host ('DERIVED_LAUNCHER_SHA256=' + $derivedSha)
Write-Host ('OUTPUT_ROOT=' + $OutputRoot)

# One invocation only. Failure diagnostics are preserved by the derived C runner;
# this wrapper never retries or cleans a partially completed run.
& $DerivedPath @arguments

$ProductRoot = Join-Path $OutputRoot 'CHALLENGE_004'
$ProductMp4 = Join-Path $ProductRoot 'CHALLENGE_004_seed_314159.mp4'
$ManifestPath = Join-Path $ProductRoot 'production_manifest.json'
Assert-File $ProductMp4 'FINAL_MP4'
Assert-File $ManifestPath 'PRODUCTION_MANIFEST'
$manifest = Get-Content -LiteralPath $ManifestPath -Raw | ConvertFrom-Json
if ($manifest.challenge_id -ne 'CHALLENGE_004' -or [int]$manifest.fps -ne 30 -or [int]$manifest.frames -ne 450 -or [int]$manifest.source_fps -ne 60 -or [int]$manifest.source_frames -ne 900) { throw 'C11DE_H1_R4_1_FINAL_MANIFEST_TIMEBASE_MISMATCH' }
if ($manifest.audio_present -ne $false -or [string]$manifest.pixel_format -ne 'yuv420p' -or [string]$manifest.color_range -ne 'tv' -or [string]$manifest.video_profile -ne 'high' -or [string]$manifest.video_codec -ne 'h264') { throw 'C11DE_H1_R4_1_FINAL_MANIFEST_VIDEO_QC_MISMATCH' }
if ([int]$manifest.c11de_runtime_process_counts.GODOT -ne 1 -or [int]$manifest.c11de_runtime_process_counts.FFMPEG -ne 1 -or [int]$manifest.c11de_runtime_process_counts.FFPROBE -ne 2) { throw 'C11DE_H1_R4_1_FINAL_MANIFEST_PROCESS_COUNTS_MISMATCH' }
if ([int]$manifest.c11de_runtime_timeouts_seconds.godot -ne 900 -or [int]$manifest.c11de_runtime_timeouts_seconds.ffmpeg -ne 900 -or [int]$manifest.c11de_runtime_timeouts_seconds.ffprobe -ne 120) { throw 'C11DE_H1_R4_1_FINAL_MANIFEST_TIMEOUTS_MISMATCH' }
if ($manifest.c11de_runtime_toolchain.godot.sha256 -ne $authorization.toolchain.godot.sha256 -or $manifest.c11de_runtime_toolchain.ffmpeg.sha256 -ne $authorization.toolchain.ffmpeg.sha256 -or $manifest.c11de_runtime_toolchain.ffprobe.sha256 -ne $authorization.toolchain.ffprobe.sha256) { throw 'C11DE_H1_R4_1_FINAL_MANIFEST_TOOLCHAIN_MISMATCH' }
$mp4Files = @(Get-ChildItem -LiteralPath $ProductRoot -File -Filter '*.mp4')
if ($mp4Files.Count -ne 1) { throw ('C11DE_H1_R4_1_FINAL_MP4_COUNT_INVALID:{0}' -f $mp4Files.Count) }
$forbidden = @(Get-ChildItem -LiteralPath $ProductRoot -File | Where-Object { $_.Extension.ToLowerInvariant() -in @('.avi','.gif','.wav','.mp3','.flac') })
if ($forbidden.Count -ne 0) { throw 'C11DE_H1_R4_1_UNEXPECTED_MEDIA_ARTIFACT' }

$mp4Sha = Get-Sha $ProductMp4
$manifestSha = Get-Sha $ManifestPath
$receipt = [ordered]@{
    schema = 'C11DE-H1-V2-R4_1-CH004-CANARY-OPERATOR-RECEIPT-V1'
    status = 'PASS_PHYSICAL_REVIEW_VIDEO_QC'
    request_id = $RequestId
    challenge_id = 'CHALLENGE_004'
    source_fps = 60
    source_frames = 900
    delivery_fps = 30
    delivery_frames = 450
    gameplay_seed = 314159
    music_seed = 840001
    audio_streams = 0
    d3_invoked = $false
    audio_generated = $false
    mux_invoked = $false
    release_authority = 'NONE'
    runtime_authorization_sha256 = $authSha
    envelope_sha256 = $envelopeSha
    derived_launcher_sha256 = $derivedSha
    mp4_path = $ProductMp4
    mp4_bytes = (Get-Item -LiteralPath $ProductMp4).Length
    mp4_sha256 = $mp4Sha
    manifest_sha256 = $manifestSha
    process_counts = $manifest.c11de_runtime_process_counts
    toolchain = $manifest.c11de_runtime_toolchain
    timeouts_seconds = $manifest.c11de_runtime_timeouts_seconds
    human_review = 'PENDING'
}
$receiptPath = Join-Path $ProductRoot 'C11DE_H1_V2_R4_1_CH004_CANARY_RECEIPT_V1.json'
$receiptBytes = ($receipt | ConvertTo-Json -Depth 40) + [Environment]::NewLine
$utf8 = New-Object System.Text.UTF8Encoding($false)
$temp = $receiptPath + '.tmp_' + [Guid]::NewGuid().ToString('N')
try {
    [IO.File]::WriteAllText($temp, $receiptBytes, $utf8)
    Move-Item -LiteralPath $temp -Destination $receiptPath -ErrorAction Stop
} finally {
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Force -ErrorAction SilentlyContinue }
}
$receiptSha = Get-Sha $receiptPath
[IO.File]::WriteAllText(($receiptPath + '.sha256'), ('{0}  {1}{2}' -f $receiptSha, [IO.Path]::GetFileName($receiptPath), [Environment]::NewLine), $utf8)

Write-Host 'C11DE_H1_V2_R4_1_CH004_CANARY=PASS'
Write-Host ('MP4_SHA256=' + $mp4Sha)
Write-Host ('CANARY_RECEIPT=' + $receiptPath)
Write-Host 'HUMAN_REVIEW=PENDING; G5_AUDIO_MUX=NOT_INVOKED; RELEASE_AUTHORITY=NONE'
