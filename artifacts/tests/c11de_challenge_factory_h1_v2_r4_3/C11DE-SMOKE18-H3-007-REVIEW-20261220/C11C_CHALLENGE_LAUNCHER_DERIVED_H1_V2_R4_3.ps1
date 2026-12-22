[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][ValidatePattern('^CHALLENGE_[0-9]{3}$')][string]$ChallengeId,
    [Parameter(Mandatory=$true)][ValidateRange(1,2147483646)][int]$Seed,
    [ValidateSet('MASTER_1080','REVIEW_720','MIN_540','META_REELS_FINAL_V1','LONGFORM_1080')][string]$DeliveryProfile='MASTER_1080',
    [string]$OutputRoot='',
    [Parameter(Mandatory=$true)][string]$C11EEditorialEnvelope,
    [Parameter(Mandatory=$true)][string]$C11ERuntimeAuthorizationFile,
    [switch]$NoSound,
    [switch]$ExportGif,
    [switch]$KeepAvi,
    [switch]$Force
)

$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest

$ProjectRoot='C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$C11EEditorialEnvelope=[IO.Path]::GetFullPath($C11EEditorialEnvelope)
$C11ERuntimeAuthorizationFile=[IO.Path]::GetFullPath($C11ERuntimeAuthorizationFile)
$projectPrefix=$ProjectRoot.TrimEnd('\')+'\'
foreach($boundPath in @($C11EEditorialEnvelope,$C11ERuntimeAuthorizationFile)){if(-not $boundPath.StartsWith($projectPrefix,[StringComparison]::OrdinalIgnoreCase)){throw 'C11DE_H1_BOUND_PATH_OUTSIDE_PROJECT'}}
if(-not(Test-Path -LiteralPath $C11EEditorialEnvelope -PathType Leaf)){throw 'C11DE_H1_ENVELOPE_MISSING'}
if(-not(Test-Path -LiteralPath $C11ERuntimeAuthorizationFile -PathType Leaf)){throw 'C11DE_H1_RUNTIME_HELD_NO_AUTHORIZATION_FILE'}
$pinRows=@(@{Path='release\C11C_FREEZE_PACKAGE_MANIFEST.json';Sha='e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'},@{Path='tools\prototypes\c11c_bulk\run_c11c_challenge_production.ps1';Sha='c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5'},@{Path='GeneradorMaestro.gd';Sha='d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82'},@{Path='Main.tscn';Sha='5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7'},@{Path='tools\c11d\d9\C11EChallengeLiveEditorialConsumer.gd';Sha='c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc'},@{Path='tools\c11d\d9\c11e_challenge_editorial_presentation_adapter.gd';Sha='d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846'},@{Path='core\presentation\C11CVisualEditorialLayer.gd';Sha='f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d'},@{Path='definitions\c11d\production\C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json';Sha='764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5'},@{Path='docs\current\d\D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md';Sha='3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461'})
foreach($pin in $pinRows){$pinPath=Join-Path $ProjectRoot $pin.Path;if(-not(Test-Path -LiteralPath $pinPath -PathType Leaf)){throw ('C11DE_H1_PIN_MISSING:'+ $pin.Path)};$actual=(Get-FileHash -LiteralPath $pinPath -Algorithm SHA256).Hash.ToLowerInvariant();if($actual -ne $pin.Sha){throw ('C11DE_H1_PIN_MISMATCH:'+ $pin.Path)}}
$envelopeSha=(Get-FileHash -LiteralPath $C11EEditorialEnvelope -Algorithm SHA256).Hash.ToLowerInvariant()
$sidecarText=(Get-Content -LiteralPath ($C11EEditorialEnvelope+'.sha256') -Raw).Trim()
if($sidecarText -notmatch ('^'+[regex]::Escape($envelopeSha)+'\s+')){throw 'C11DE_H1_ENVELOPE_SIDECAR_MISMATCH'}
$envelope=Get-Content -LiteralPath $C11EEditorialEnvelope -Raw | ConvertFrom-Json
$authorizationSha=(Get-FileHash -LiteralPath $C11ERuntimeAuthorizationFile -Algorithm SHA256).Hash.ToLowerInvariant()
$authorizationSidecar=(Get-Content -LiteralPath ($C11ERuntimeAuthorizationFile+'.sha256') -Raw).Trim()
if($authorizationSidecar -ne ($authorizationSha+'  '+[IO.Path]::GetFileName($C11ERuntimeAuthorizationFile))){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_SIDECAR_MISMATCH'}
$authorization=Get-Content -LiteralPath $C11ERuntimeAuthorizationFile -Raw | ConvertFrom-Json
if($authorization.schema -ne 'C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V3' -or $authorization.approval_status -ne 'APPROVED_BY_OPERATOR' -or $authorization.runtime_authorized -ne $true){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_NOT_APPROVED'}
if($authorization.request_id -ne $envelope.request_id -or $authorization.envelope_sha256 -ne $envelopeSha -or $authorization.challenge_id -ne $ChallengeId -or [int]$authorization.gameplay_seed -ne $Seed -or [int]$envelope.e1_intent.seed_domains.gameplay.value -ne $Seed -or [int]$authorization.music_seed -ne [int]$envelope.e1_intent.seed_domains.music.value -or $authorization.e1_intent_sha256 -ne $envelope.e1_intent.intent_sha256 -or $authorization.delivery_profile -ne $envelope.e1_intent.delivery.resolved_profile_id){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_IDENTITY_MISMATCH'}
$derivedSha=(Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($authorization.derived_launcher_sha256 -ne $derivedSha -or $authorization.source_launcher_sha256 -ne 'c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5'){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_SOURCE_IDENTITY_MISMATCH'}
if($authorization.project_root -ne $ProjectRoot -or $authorization.delivery_profile -ne $DeliveryProfile -or $authorization.output_root -ne $OutputRoot -or @($authorization.runtime_scopes).Count -ne 3 -or @($authorization.runtime_scopes | Where-Object {$_ -in @('GODOT_MOVIE_MAKER','FFMPEG_FINAL_VIDEO','FFPROBE_FINAL_QC')}).Count -ne 3){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_SCOPE_INVALID'}
$expectedReviewRoot=('artifacts/tests/c11de_challenge_factory_h1_v2_r4_3_runtime/'+[string]$envelope.request_id)
if($DeliveryProfile -ne 'REVIEW_720' -or $OutputRoot.Replace('\','/') -ne $expectedReviewRoot){throw 'C11DE_H1_REVIEW_OUTPUT_ROOT_OR_PROFILE_INVALID'}
if($envelope.challenge_id -ne $ChallengeId -or $envelope.status -ne 'PREPARED_E1_NOT_DISPATCHED' -or $envelope.e1_intent.request.mode -ne 'REVIEW'){throw 'C11DE_H1_ENVELOPE_SELECTOR_MISMATCH'}
if($envelope.e1_intent.delivery.audio_enabled -ne $false){throw 'C11DE_H1_AUDIO_IN_ENVELOPE_DISABLED'}
if([int]$envelope.source_timebase.fps -ne 60 -or [int]$envelope.source_timebase.total_frames -ne [int]$authorization.source_frames){throw 'C11DE_H1_ENVELOPE_SOURCE_TIMEBASE_MISMATCH'}
if(-not $NoSound){throw 'C11DE_H1_REVIEW_ROUTE_REQUIRES_NOSOUND'}
$expectedToolchain=@{godot=@{path='C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe';sha='8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d';version='4.7.1-stable-mono'};ffmpeg=@{path='C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin\ffmpeg.exe';sha='05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740';version='9.0-full_build'};ffprobe=@{path='C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin\ffprobe.exe';sha='51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b';version='9.0-full_build'}}
foreach($toolName in @('godot','ffmpeg','ffprobe')){$expected=$expectedToolchain[$toolName];$actual=$authorization.toolchain.$toolName;if($actual.path -ne $expected.path -or $actual.sha256 -ne $expected.sha -or $actual.version -ne $expected.version){throw ('C11DE_H1_R4_3_TOOLCHAIN_AUTH_MISMATCH:'+ $toolName)};if(-not(Test-Path -LiteralPath $expected.path -PathType Leaf)){throw ('C11DE_H1_R4_3_TOOLCHAIN_MISSING:'+ $toolName)};$actualSha=(Get-FileHash -LiteralPath $expected.path -Algorithm SHA256).Hash.ToLowerInvariant();if($actualSha -ne $expected.sha){throw ('C11DE_H1_R4_3_TOOLCHAIN_SHA_MISMATCH:'+ $toolName)}}
$script:GodotExecutablePath=$expectedToolchain.godot.path
$script:FFmpegExecutablePath=$expectedToolchain.ffmpeg.path
$script:FFProbeExecutablePath=$expectedToolchain.ffprobe.path
$expectedVisualPolicyApprovalRelativePath='artifacts/authorizations/c11de_smoke18_d9_visual_policy/CHVIS210_APPROVAL_V1.json'
if($authorization.visual_policy_approval_relative_path -ne $expectedVisualPolicyApprovalRelativePath){throw 'C11DE_H1_R4_3_VISUAL_POLICY_PATH_MISMATCH'}
$visualPolicyCandidateRelativePath='definitions/c11d/test_only/C11E_SMOKE18_D9_VISUAL_POLICY_RESOLUTION_CANDIDATE_CHVIS210_V1.json'
$visualPolicyCandidatePath=Join-Path $ProjectRoot ($visualPolicyCandidateRelativePath.Replace('/',[string][char]92))
if(-not(Test-Path -LiteralPath $visualPolicyCandidatePath -PathType Leaf)){throw 'C11DE_H1_R4_3_VISUAL_POLICY_CANDIDATE_MISSING'}
$visualPolicyCandidateSha=(Get-FileHash -LiteralPath $visualPolicyCandidatePath -Algorithm SHA256).Hash.ToLowerInvariant()
if($visualPolicyCandidateSha -ne '21b7bf7c619454f13db092475b4f79ce7bbd57382f8d1c9986e9e1f9a22e051b'){throw 'C11DE_H1_R4_3_VISUAL_POLICY_CANDIDATE_SHA_MISMATCH'}
$d4_8PolicyPath=Join-Path $ProjectRoot 'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'
if(-not(Test-Path -LiteralPath $d4_8PolicyPath -PathType Leaf)){throw 'C11DE_H1_R4_3_D4_8_POLICY_MISSING'}
$d4_8PolicySha=(Get-FileHash -LiteralPath $d4_8PolicyPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($d4_8PolicySha -ne '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07'){throw 'C11DE_H1_R4_3_D4_8_POLICY_SHA_MISMATCH'}
$visualPolicyApprovalPath=Join-Path $ProjectRoot ($expectedVisualPolicyApprovalRelativePath.Replace('/',[string][char]92))
if(-not(Test-Path -LiteralPath $visualPolicyApprovalPath -PathType Leaf)){throw 'C11DE_H1_R4_3_SMOKE18_VISUAL_POLICY_APPROVAL_MISSING'}
$visualPolicyApprovalSha=(Get-FileHash -LiteralPath $visualPolicyApprovalPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($authorization.visual_policy_approval_file_sha256 -ne $visualPolicyApprovalSha){throw 'C11DE_H1_R4_3_VISUAL_POLICY_APPROVAL_SHA_MISMATCH'}
$visualPolicyApproval=Get-Content -LiteralPath $visualPolicyApprovalPath -Raw | ConvertFrom-Json
if($visualPolicyApproval.schema -ne 'C11E-SMOKE18-D9-VISUAL-POLICY-APPROVAL-V1' -or $visualPolicyApproval.approval_status -ne 'APPROVED_BY_OPERATOR_AND_GOVERNANCE' -or $visualPolicyApproval.execution_authorized -ne $true){throw 'C11DE_H1_R4_3_VISUAL_POLICY_NOT_APPROVED'}
if($visualPolicyApproval.policy_candidate_sha256 -ne $visualPolicyCandidateSha -or $visualPolicyApproval.d4_8_policy_sha256 -ne $d4_8PolicySha){throw 'C11DE_H1_R4_3_VISUAL_POLICY_AUTHORITY_PIN_MISMATCH'}
if($visualPolicyApproval.challenge_timebase_mapping_status -ne 'APPROVED_FOR_ALL_SIX_SELECTORS' -or $visualPolicyApproval.challenge_frame_mapping -ne 'source_index=2*output_index'){throw 'C11DE_H1_R4_3_CHALLENGE_TIMEBASE_POLICY_NOT_ADOPTED'}
if($visualPolicyApproval.smoke18_scope -ne 'SMOKE18_D9_VISUAL_ONLY' -or $visualPolicyApproval.g5_execution_authorized -ne $false -or $visualPolicyApproval.release_authority -ne 'NONE'){throw 'C11DE_H1_R4_3_POLICY_SCOPE_INVALID'}
if($visualPolicyApproval.audio_enabled -ne $false -or $visualPolicyApproval.d3_enabled -ne $false -or $visualPolicyApproval.mux_enabled -ne $false){throw 'C11DE_H1_R4_3_FORBIDDEN_AUDIO_SCOPE'}
$expectedD9ManifestRelativePath='artifacts/tests/c11e/e6_d9_silent_video_materialization/SMOKE18_D9_ONE_SHOT_MANIFEST_V1.json'
if($authorization.d9_one_shot_manifest_relative_path -ne $expectedD9ManifestRelativePath){throw 'C11DE_H1_R4_3_D9_MANIFEST_PATH_MISMATCH'}
$d9ManifestPath=Join-Path $ProjectRoot ($expectedD9ManifestRelativePath.Replace('/',[string][char]92))
if(-not(Test-Path -LiteralPath $d9ManifestPath -PathType Leaf)){throw 'C11DE_H1_R4_3_D9_FULL_SMOKE18_MANIFEST_MISSING'}
$d9ManifestSha=(Get-FileHash -LiteralPath $d9ManifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($authorization.d9_one_shot_manifest_sha256 -ne $d9ManifestSha){throw 'C11DE_H1_R4_3_D9_MANIFEST_SHA_MISMATCH'}
$d9Manifest=Get-Content -LiteralPath $d9ManifestPath -Raw | ConvertFrom-Json
if($d9Manifest.schema -ne 'C11E-SMOKE18-D9-ONE-SHOT-MANIFEST-V1' -or $d9Manifest.manifest_status -ne 'FINAL_APPROVED' -or $d9Manifest.scope -ne 'SMOKE18_D9_VISUAL_ONLY'){throw 'C11DE_H1_R4_3_D9_MANIFEST_NOT_FINAL_APPROVED'}
$expectedSmoke18Rows=@('CHALLENGE_001','CHALLENGE_002','CHALLENGE_004','CHALLENGE_005','CHALLENGE_006','CHALLENGE_007','E6-L-01','E6-L-02','E6-L-03','E6-L-04','E6-L-05','E6-L-06','E6-DR-01','E6-DR-02','E6-DR-03','E6-DR-04','E6-DR-05','E6-DR-06')
if(@($d9Manifest.row_ids).Count -ne 18 -or (@($d9Manifest.row_ids | Sort-Object) -join '|') -ne (@($expectedSmoke18Rows | Sort-Object) -join '|')){throw 'C11DE_H1_R4_3_D9_MANIFEST_ROW_SET_MISMATCH'}
if(@($d9Manifest.rows).Count -ne 18 -or (@($d9Manifest.rows | ForEach-Object {$_.row_id} | Sort-Object) -join '|') -ne (@($expectedSmoke18Rows | Sort-Object) -join '|')){throw 'C11DE_H1_R4_3_D9_MANIFEST_ROW_OBJECT_SET_MISMATCH'}
$d9ChallengeRow=@($d9Manifest.rows | Where-Object {$_.row_id -eq $ChallengeId})
if($d9ChallengeRow.Count -ne 1 -or $d9ChallengeRow[0].family -ne 'challenge' -or $d9ChallengeRow[0].request_id -ne $authorization.request_id){throw 'C11DE_H1_R4_3_D9_CHALLENGE_ROW_IDENTITY_MISMATCH'}
if($d9ChallengeRow[0].e1_intent_sha256 -ne $authorization.e1_intent_sha256 -or $d9ChallengeRow[0].e1_intent_file_sha256 -ne $authorization.e1_intent_file_sha256 -or $d9ChallengeRow[0].envelope_sha256 -ne $authorization.envelope_sha256 -or $d9ChallengeRow[0].derived_launcher_sha256 -ne $authorization.derived_launcher_sha256){throw 'C11DE_H1_R4_3_D9_CHALLENGE_ROW_HASH_BINDING_MISMATCH'}
if([int]$d9ChallengeRow[0].source_fps -ne 60 -or [int]$d9ChallengeRow[0].source_frames -ne [int]$authorization.source_frames -or [int]$d9ChallengeRow[0].delivery_fps -ne 30 -or [int]$d9ChallengeRow[0].delivery_frames -ne [int]$authorization.delivery_frames){throw 'C11DE_H1_R4_3_D9_CHALLENGE_ROW_TIMEBASE_MISMATCH'}
if($d9Manifest.matrix_v5_sha256 -ne 'aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f' -or $d9Manifest.visual_policy_candidate_sha256 -ne $visualPolicyCandidateSha -or $d9Manifest.visual_policy_approval_file_sha256 -ne $visualPolicyApprovalSha -or $d9Manifest.d4_8_policy_sha256 -ne $d4_8PolicySha -or $d9Manifest.challenge_timebase_mapping_status -ne 'APPROVED_FOR_ALL_SIX_SELECTORS' -or $d9Manifest.challenge_frame_mapping -ne 'source_index=2*output_index'){throw 'C11DE_H1_R4_3_D9_MANIFEST_GOVERNANCE_BINDING_MISMATCH'}
if($d9Manifest.execution_authorized -ne $true -or $d9Manifest.g5_execution_authorized -ne $false -or $d9Manifest.audio_enabled -ne $false -or $d9Manifest.d3_enabled -ne $false -or $d9Manifest.mux_enabled -ne $false -or $d9Manifest.release_authority -ne 'NONE'){throw 'C11DE_H1_R4_3_D9_MANIFEST_SCOPE_INVALID'}
$expectedD9OneShotApprovalRelativePath='artifacts/authorizations/c11de_smoke18_d9_visual_policy/D9_ONE_SHOT_APPROVAL_V1.json'
if($authorization.d9_one_shot_approval_relative_path -ne $expectedD9OneShotApprovalRelativePath){throw 'C11DE_H1_R4_3_D9_APPROVAL_PATH_MISMATCH'}
$d9OneShotApprovalPath=Join-Path $ProjectRoot ($expectedD9OneShotApprovalRelativePath.Replace('/',[string][char]92))
if(-not(Test-Path -LiteralPath $d9OneShotApprovalPath -PathType Leaf)){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_MISSING'}
$d9OneShotApprovalSha=(Get-FileHash -LiteralPath $d9OneShotApprovalPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($authorization.d9_one_shot_approval_file_sha256 -ne $d9OneShotApprovalSha){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_SHA_MISMATCH'}
$d9OneShotApproval=Get-Content -LiteralPath $d9OneShotApprovalPath -Raw | ConvertFrom-Json
if($d9OneShotApproval.schema -ne 'C11E-SMOKE18-D9-ONE-SHOT-APPROVAL-V1' -or $d9OneShotApproval.approval_status -ne 'APPROVED_BY_OPERATOR' -or $d9OneShotApproval.runtime_authorized -ne $true){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_NOT_APPROVED'}
if($d9OneShotApproval.one_shot_manifest_sha256 -ne $d9ManifestSha -or $d9OneShotApproval.visual_policy_approval_file_sha256 -ne $visualPolicyApprovalSha -or $d9OneShotApproval.scope -ne 'SMOKE18_D9_VISUAL_ONLY' -or $d9OneShotApproval.g5_execution_authorized -ne $false -or $d9OneShotApproval.release_authority -ne 'NONE'){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_BINDING_OR_SCOPE_INVALID'}
$expectedE1IntentRelativePath='artifacts/tests/c11de_challenge_factory_h1_v2_r4_3/C11DE-SMOKE18-H3-007-REVIEW-20261220/E1_INTENT_V1.json'
if($authorization.e1_intent_relative_path -ne $expectedE1IntentRelativePath){throw 'C11DE_H1_R4_3_E1_INTENT_RELATIVE_PATH_MISMATCH'}
$e1IntentPath=Join-Path $ProjectRoot ($expectedE1IntentRelativePath.Replace('/',[string][char]92))
if(-not(Test-Path -LiteralPath $e1IntentPath -PathType Leaf)){throw 'C11DE_H1_R4_3_E1_INTENT_FILE_MISSING'}
$e1IntentFileSha=(Get-FileHash -LiteralPath $e1IntentPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($e1IntentFileSha -ne $authorization.e1_intent_file_sha256){throw 'C11DE_H1_R4_3_E1_INTENT_FILE_SHA_MISMATCH'}
$e1IntentSidecar=(Get-Content -LiteralPath ($e1IntentPath+'.sha256') -Raw).Trim()
if($e1IntentSidecar -ne ($e1IntentFileSha+'  E1_INTENT_V1.json')){throw 'C11DE_H1_R4_3_E1_INTENT_SIDECAR_MISMATCH'}
$e1IntentRecord=Get-Content -LiteralPath $e1IntentPath -Raw | ConvertFrom-Json
if($e1IntentRecord.intent_sha256 -ne $authorization.e1_intent_sha256){throw 'C11DE_H1_R4_3_E1_INTENT_RECORD_SHA_MISMATCH'}
$script:RuntimeTimeouts=@{godot=900;ffmpeg=900;ffprobe=120}
$script:ExpectedProcessCounts=@{godot=1;ffmpeg=1;ffprobe=2}
foreach($toolName in @('godot','ffmpeg','ffprobe')){if([int]$authorization.timeouts_seconds.$toolName -ne [int]$script:RuntimeTimeouts[$toolName]){throw ('C11DE_H1_R4_3_TIMEOUT_AUTH_MISMATCH:'+ $toolName)};if([int]$authorization.process_counts.$toolName -ne [int]$script:ExpectedProcessCounts[$toolName]){throw ('C11DE_H1_R4_3_PROCESS_COUNT_AUTH_MISMATCH:'+ $toolName)}}
$script:ProcessInvocations=@{GODOT=0;FFMPEG=0;FFPROBE=0}
$expectedApprovalText='AUTHORIZE_C11DE_H1_V2_R4_3_SMOKE18_CHALLENGE_SELECTOR_ONLY|POLICY_APPROVAL_SHA256=__POLICY_APPROVAL_SHA256__|D9_ONE_SHOT_MANIFEST_SHA256=__D9_ONE_SHOT_MANIFEST_SHA256__|D9_ONE_SHOT_APPROVAL_SHA256=__D9_ONE_SHOT_APPROVAL_SHA256__|C11DE-SMOKE18-H3-007-REVIEW-20261220|GAMEPLAY_SEED=7770001;MUSIC_SEED=840001|13a499d3eb177a39e7953fad373b9c8ae3f99cdda7fd2056fd8b4341f3df0934|0040815b83e8fa5aec08331faa9d8a36056fc99dc7dbd34b9ed389e7b029929b|1a426a55f7cf6d39b4ccb484e70d60d1f350e84fe07024f34156687e5aee2417|__DERIVED_SHA256__|8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d|05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740|51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b|GODOT=1|FFMPEG=1|FFPROBE=2|TIMEOUT_SECONDS=900,900,120|AUDIO=0|D3=0|MUX=0|RELEASE=NONE'
$expectedApprovalText=$expectedApprovalText.Replace('__DERIVED_SHA256__',$derivedSha).Replace('__POLICY_APPROVAL_SHA256__',[string]$authorization.visual_policy_approval_file_sha256).Replace('__D9_ONE_SHOT_MANIFEST_SHA256__',[string]$authorization.d9_one_shot_manifest_sha256).Replace('__D9_ONE_SHOT_APPROVAL_SHA256__',[string]$authorization.d9_one_shot_approval_file_sha256)
if($authorization.approval_text -ne $expectedApprovalText){throw 'C11DE_H1_R4_3_OPERATOR_APPROVAL_TEXT_MISMATCH'}
if($authorization.release_authority -ne 'NONE' -or $authorization.audio_enabled -ne $false -or $authorization.d3_enabled -ne $false -or $authorization.mux_enabled -ne $false){throw 'C11DE_H1_R4_3_FORBIDDEN_SCOPE_AUTHORIZED'}
foreach($forbiddenName in @('audio','d3','mux','dispatch','production')){if([int]$authorization.forbidden_process_counts.$forbiddenName -ne 0){throw ('C11DE_H1_R4_3_FORBIDDEN_PROCESS_COUNT_NONZERO:'+ $forbiddenName)}}
Write-Host 'C11DE_H1_DERIVED_C_LAUNCHER=PINNED; EDITORIAL_ENVELOPE=BOUND; RUNTIME_AUTHORIZATION=PASS'
$source=Join-Path $ProjectRoot "challenges\$ChallengeId.json"
if(-not(Test-Path -LiteralPath $source -PathType Leaf)){throw "Challenge definition not found: $source"}

$cfg=Get-Content -Raw -LiteralPath $source -Encoding UTF8 | ConvertFrom-Json
if($null -eq $cfg.generation){throw "Challenge has no generation block: $ChallengeId"}
if($null -eq $cfg.video){throw "Challenge has no video block: $ChallengeId"}
$cfg.generation.seed=$Seed

$video=$cfg.video
$fps=[int]$video.fps
if($fps -lt 24 -or $fps -gt 60){throw "Challenge FPS outside supported range: $fps"}

function Convert-ToFrames {
    param([double]$Seconds,[int]$Rate)
    if($Seconds -lt 0){throw "Challenge timeline contains a negative duration: $Seconds"}
    return [Math]::Max(0,[int][Math]::Floor(($Seconds*$Rate)+0.5))
}

# Canonical C6-D4/C11-A.1 timing: derive exclusively from the four declarative phases.
# Legacy total_duration, when present in old definitions, is intentionally ignored.
$hookFrames=Convert-ToFrames ([double]$video.hook_duration) $fps
$gameFrames=Convert-ToFrames ([double]$video.game_duration) $fps
$revealDuration=0.0
$revealProperty=$video.PSObject.Properties['reveal_duration']
if($null -ne $revealProperty){$revealDuration=[double]$revealProperty.Value}
$revealFrames=Convert-ToFrames $revealDuration $fps
$ctaFrames=Convert-ToFrames ([double]$video.cta_duration) $fps
$frames=$hookFrames+$gameFrames+$revealFrames+$ctaFrames
if($frames -le 0){throw "Challenge timeline has no frames: $ChallengeId"}
if($gameFrames -le 0){throw "Challenge game_duration must be > 0: $ChallengeId"}
$total=$frames/[double]$fps
$deliveryFps=30
if($fps -ne 60 -or ($frames % 2) -ne 0){throw 'C11DE_H1_SOURCE_MUST_BE_60FPS_WITH_EVEN_FRAME_COUNT'}
$deliveryFrames=[int]($frames/2)
if($deliveryFrames -le 0){throw 'C11DE_H1_DELIVERY_FRAME_COUNT_INVALID'}
if([int]$authorization.source_fps -ne $fps -or [int]$authorization.source_frames -ne $frames -or [int]$authorization.delivery_fps -ne $deliveryFps -or [int]$authorization.delivery_frames -ne $deliveryFrames){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_TIMEBASE_MISMATCH'}
if($Force -or $ExportGif -or $KeepAvi){throw 'C11DE_H1_UNEXPECTED_OPTIONAL_OUTPUT_OR_FORCE'}

$sourceWidth=540
$sourceHeight=960
$profileTable = @{
    'MASTER_1080' = @{ Width=1080; Height=1920; DurationMax=90.0; Social=$true; AliasOf='' }
    'META_REELS_FINAL_V1' = @{ Width=1080; Height=1920; DurationMax=90.0; Social=$true; AliasOf='MASTER_1080' }
    'REVIEW_720' = @{ Width=720; Height=1280; DurationMax=90.0; Social=$true; AliasOf='' }
    'MIN_540' = @{ Width=540; Height=960; DurationMax=90.0; Social=$true; AliasOf='' }
    'LONGFORM_1080' = @{ Width=1080; Height=1920; DurationMax=0.0; Social=$false; AliasOf='' }
}
$profile=$profileTable[$DeliveryProfile]
$width=[int]$profile.Width
$height=[int]$profile.Height
$gop=[int]($deliveryFps*3)
if($profile.Social -and ($total -lt 3.0 -or $total -gt $profile.DurationMax)){throw "Delivery profile $DeliveryProfile requires duration 3-90s; effective timeline is $total s."}
if([string]::IsNullOrWhiteSpace($OutputRoot)){$OutputRoot=Join-Path $ProjectRoot 'artifacts\production\challenges'}
elseif(-not [IO.Path]::IsPathRooted($OutputRoot)){$OutputRoot=Join-Path $ProjectRoot $OutputRoot}
$OutputRoot=[IO.Path]::GetFullPath($OutputRoot)
$productRoot=Join-Path $OutputRoot $ChallengeId
if((Test-Path -LiteralPath $productRoot -PathType Container) -and -not $Force){throw "Challenge product exists: $productRoot. Use -Force for deliberate replacement."}

$stage=Join-Path $ProjectRoot ('artifacts\scratch\challenge_production\'+[guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $stage | Out-Null
$request=Join-Path $stage "${ChallengeId}_seed_${Seed}_effective.json"
$avi=Join-Path $stage "${ChallengeId}_seed_${Seed}_source.avi"
$pcm=Join-Path $stage "${ChallengeId}_seed_${Seed}.pcm"
$out=Join-Path $stage "${ChallengeId}_seed_${Seed}.mp4"
$runLog=Join-Path $stage 'godot.log'
$commandFile=Join-Path $stage 'godot_command.txt'
[IO.File]::WriteAllText($request,($cfg|ConvertTo-Json -Depth 40),(New-Object Text.UTF8Encoding($false)))

function Quote-NativeArg {
    param([Parameter(Mandatory=$true)][string]$Value)
    if($Value -notmatch '[\s"]'){return $Value}
    return '"'+(($Value -replace '(\\*)"','$1$1\"') -replace '(\\+)$','$1$1')+'"'
}

function Resolve-GodotExecutable {
    if(-not(Test-Path -LiteralPath $script:GodotExecutablePath -PathType Leaf)){throw 'C11DE_H1_R4_3_GODOT_EXECUTABLE_MISSING'}
    return [string]$script:GodotExecutablePath
}

function Invoke-BoundedNativeProcess {
    param([ValidateSet('GODOT','FFMPEG','FFPROBE')][string]$ToolKey,[string]$FilePath,[string[]]$Arguments,[string]$WorkingDirectory,[string]$StdoutPath,[string]$StderrPath,[string]$CommandPath,[int]$TimeoutSeconds)
    if($TimeoutSeconds -lt 1){throw ('C11DE_H1_R4_3_TIMEOUT_INVALID:'+ $ToolKey)}
    if(-not(Test-Path -LiteralPath $FilePath -PathType Leaf)){throw ('C11DE_H1_R4_3_EXECUTABLE_MISSING:'+ $ToolKey)}
    $psi=New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName=$FilePath;$psi.WorkingDirectory=$WorkingDirectory;$psi.UseShellExecute=$false;$psi.CreateNoWindow=$true;$psi.RedirectStandardOutput=$true;$psi.RedirectStandardError=$true
    $psi.StandardOutputEncoding=[Text.Encoding]::UTF8;$psi.StandardErrorEncoding=[Text.Encoding]::UTF8
    $quoted=foreach($arg in $Arguments){Quote-NativeArg ([string]$arg)};$psi.Arguments=$quoted -join ' '
    [IO.File]::WriteAllText($CommandPath,($FilePath+' '+$psi.Arguments),(New-Object Text.UTF8Encoding($false)))
    $proc=New-Object System.Diagnostics.Process;$proc.StartInfo=$psi
    if(-not $proc.Start()){throw ('C11DE_H1_R4_3_PROCESS_START_FAILED:'+ $ToolKey)}
    $script:ProcessInvocations[$ToolKey]=[int]$script:ProcessInvocations[$ToolKey]+1
    $stdoutTask=$proc.StandardOutput.ReadToEndAsync();$stderrTask=$proc.StandardError.ReadToEndAsync()
    $waited=$proc.WaitForExit($TimeoutSeconds*1000);$timedOut=(-not $waited)
    if($timedOut){try{$proc.Kill()}catch{};try{$proc.WaitForExit()}catch{}}
    $stdoutText=$stdoutTask.Result;$stderrText=$stderrTask.Result
    [IO.File]::WriteAllText($StdoutPath,$stdoutText,(New-Object Text.UTF8Encoding($false)));[IO.File]::WriteAllText($StderrPath,$stderrText,(New-Object Text.UTF8Encoding($false)))
    return [pscustomobject]@{ExitCode=[int]$proc.ExitCode;TimedOut=[bool]$timedOut;Stdout=$stdoutText;Stderr=$stderrText;TimeoutSeconds=$TimeoutSeconds;ToolKey=$ToolKey}
}

function Invoke-GodotMovieProcess {
    param([string]$FilePath,[string[]]$Arguments,[string]$WorkingDirectory,[string]$StdoutPath,[string]$StderrPath,[string]$CommandPath)
    $result=Invoke-BoundedNativeProcess -ToolKey 'GODOT' -FilePath $script:GodotExecutablePath -Arguments $Arguments -WorkingDirectory $WorkingDirectory -StdoutPath $StdoutPath -StderrPath $StderrPath -CommandPath $CommandPath -TimeoutSeconds ([int]$script:RuntimeTimeouts.godot)
    [IO.File]::WriteAllText($runLog,$result.Stdout+"`n"+$result.Stderr,(New-Object Text.UTF8Encoding($false)))
    if($result.TimedOut){throw ('C11DE_H1_R4_3_GODOT_TIMEOUT_SECONDS:'+ $result.TimeoutSeconds)}
    return [int]$result.ExitCode
}

function Invoke-FFProbe {
    param([string]$VideoPath,[string]$Label='source')
    $args=@('-v','error','-count_frames','-show_streams','-show_format','-of','json','--',$VideoPath)
    $result=Invoke-BoundedNativeProcess -ToolKey 'FFPROBE' -FilePath $script:FFProbeExecutablePath -Arguments $args -WorkingDirectory $ProjectRoot -StdoutPath (Join-Path $stage ('ffprobe_'+$Label+'_stdout.log')) -StderrPath (Join-Path $stage ('ffprobe_'+$Label+'_stderr.log')) -CommandPath (Join-Path $stage ('ffprobe_'+$Label+'_command.txt')) -TimeoutSeconds ([int]$script:RuntimeTimeouts.ffprobe)
    if($result.TimedOut){throw ('C11DE_H1_R4_3_FFPROBE_TIMEOUT_SECONDS:'+ $Label + ':' + $result.TimeoutSeconds)}
    if($result.ExitCode -ne 0){throw ('C11DE_H1_R4_3_FFPROBE_EXIT_NONZERO:'+ $Label + ':' + $result.ExitCode + ':' + $result.Stderr)}
    return ($result.Stdout | ConvertFrom-Json)
}

function Enter-ChallengeNativeViewport {
    param([string]$Root)
    $override=Join-Path $Root 'override.cfg'
    if(-not(Test-Path -LiteralPath $override -PathType Leaf)){return $null}
    $quarantine=Join-Path $Root ('.override.challenge_quarantine_'+[guid]::NewGuid().ToString('N')+'.cfg')
    Move-Item -LiteralPath $override -Destination $quarantine -Force
    return [pscustomobject]@{Original=$override;Quarantine=$quarantine}
}

function Exit-ChallengeNativeViewport {
    param([object]$State)
    if($null -eq $State){return}
    $original=[string]$State.Original
    $quarantine=[string]$State.Quarantine
    if(Test-Path -LiteralPath $original){Remove-Item -LiteralPath $original -Force}
    if(Test-Path -LiteralPath $quarantine){Move-Item -LiteralPath $quarantine -Destination $original -Force}
}

$nativeViewportState=$null
$success=$false
try{
    Write-Host "[CHALLENGE] $ChallengeId seed=$Seed profile=$DeliveryProfile source=${sourceWidth}x${sourceHeight} delivery=${width}x${height} fps=$fps duration=$total frames=$frames"
    Write-Host "[CHALLENGE] Standard delivery profile: MASTER_1080=1080x1920; review/minimum profiles are additive; runtime capture remains native 540x960."
    Write-Host '[CHALLENGE] Contract-safe path: Godot source capture remains native 540x960; delivery scale is post-capture FFmpeg only.'

    # Challenge capture is deliberately isolated from the C11-C visual prototype override.
    # Any stale override.cfg is quarantined temporarily and restored byte-for-byte afterward.
    $nativeViewportState=Enter-ChallengeNativeViewport -Root $ProjectRoot

    $godotExe=Resolve-GodotExecutable
    $stdout=Join-Path $stage 'godot_stdout.log'
    $stderr=Join-Path $stage 'godot_stderr.log'
    $godotArgs=@(
        '--path',$ProjectRoot,
        '--scene','Main.tscn',
        '--write-movie',$avi,
        '--fixed-fps',([string]$fps),
        '--quit-after',([string]$frames),
        '--',
        ('--config={0}' -f $request),
        ('--c11e-editorial-envelope={0}' -f $C11EEditorialEnvelope)
    )
    if(-not $NoSound){$godotArgs += ('--audio-output={0}' -f $pcm)}

    $godotExit=Invoke-GodotMovieProcess -FilePath $godotExe -Arguments $godotArgs -WorkingDirectory $ProjectRoot -StdoutPath $stdout -StderrPath $stderr -CommandPath $commandFile
    $godotLogText=Get-Content -Raw -LiteralPath $runLog -Encoding UTF8
    if($godotExit -ne 0){throw "Godot challenge render failed: exit=$godotExit. Diagnostic stage retained: $stage"}
    if($godotLogText -notmatch 'Movie Maker mode enabled'){throw "Godot did not enter Movie Maker mode. Diagnostic stage retained: $stage"}
    if($godotLogText -notmatch 'Done recording movie at path:'){throw "Godot did not report Movie Maker completion. Diagnostic stage retained: $stage"}
    # The actual source AVI is the authority for source resolution. Log text is telemetry only.
    if($godotLogText -notmatch ("recording movie in\s+540.*960\s+@\s+"+[regex]::Escape([string]$fps)+" FPS")){
        Write-Warning "Godot source-resolution telemetry could not be matched textually; FFprobe will be authoritative. Diagnostic stage retained: $stage"
    }
    if($godotLogText -match 'CHALLENGE_INVALID'){throw "GeneradorMaestro rejected the challenge configuration. Diagnostic stage retained: $stage"}
    if($godotLogText -match '\[ERROR_JSON\]'){throw "Godot emitted [ERROR_JSON]. Diagnostic stage retained: $stage"}
    if(-not(Test-Path -LiteralPath $avi -PathType Leaf)){throw "Movie Maker did not create source AVI: $avi. Diagnostic stage retained: $stage"}

    $aviProbe=Invoke-FFProbe $avi 'source'
    $sourceVideoStreams=@($aviProbe.streams|Where-Object{$_.codec_type -eq 'video'})
    if($sourceVideoStreams.Count -ne 1){throw ('C11DE_H1_R4_3_SOURCE_VIDEO_STREAM_COUNT_INVALID:'+ $sourceVideoStreams.Count)}
    $avis=$sourceVideoStreams[0]
    if([int]$avis.width -ne $sourceWidth -or [int]$avis.height -ne $sourceHeight){throw "Source AVI resolution mismatch: $($avis.width)x$($avis.height); expected ${sourceWidth}x${sourceHeight}. Diagnostic stage retained: $stage"}
    if([string]$avis.r_frame_rate -ne ("{0}/1" -f $fps)){throw "Source AVI FPS mismatch: $($avis.r_frame_rate); expected ${fps}/1. Diagnostic stage retained: $stage"}
    if([int]$avis.nb_read_frames -ne $frames){throw "Source AVI frame mismatch: $($avis.nb_read_frames); expected $frames. Diagnostic stage retained: $stage"}

    # Build FFmpeg inputs first; raw C7 PCM must be declared before its -i.
    $ff=@('-y','-hide_banner','-loglevel','error','-i',$avi)
    $hasAudio=(-not $NoSound -and (Test-Path -LiteralPath $pcm -PathType Leaf))
    if($hasAudio){
        $ff += @('-f','s16le','-ar','44100','-ac','1','-i',$pcm,'-map','0:v:0','-map','1:a:0')
    }else{
        $ff += @('-map','0:v:0','-an')
    }
    $ff += @(
        '-vf',("select=not(mod(n\,2)),setpts=N/($deliveryFps*TB),scale={0}:{1}:flags=lanczos" -f $width,$height),
        '-r',([string]$deliveryFps),
        '-c:v','libx264','-preset','fast','-crf','18','-profile:v','high','-pix_fmt','yuv420p','-color_range','tv',
        '-g',([string]$gop),'-keyint_min',([string]$gop),'-sc_threshold','0','-flags','+cgop',
        '-x264-params',("open_gop=0:keyint=$gop:min-keyint=$gop:scenecut=0"),'-movflags','+faststart'
    )
    if($hasAudio){
        $ff += @('-c:a','aac','-profile:a','aac_low','-b:a','192k','-ar','48000','-ac','2','-shortest')
    }
    $ff += $out
    $ffmpegResult=Invoke-BoundedNativeProcess -ToolKey 'FFMPEG' -FilePath $script:FFmpegExecutablePath -Arguments $ff -WorkingDirectory $ProjectRoot -StdoutPath (Join-Path $stage 'ffmpeg_stdout.log') -StderrPath (Join-Path $stage 'ffmpeg_stderr.log') -CommandPath (Join-Path $stage 'ffmpeg_command.txt') -TimeoutSeconds ([int]$script:RuntimeTimeouts.ffmpeg)
    if($ffmpegResult.TimedOut){throw ('C11DE_H1_R4_3_FFMPEG_TIMEOUT_SECONDS:'+ $ffmpegResult.TimeoutSeconds + '. Diagnostic stage retained: ' + $stage)}
    if($ffmpegResult.ExitCode -ne 0){throw ('FFmpeg delivery encode failed. Exit='+$ffmpegResult.ExitCode+' stderr='+$ffmpegResult.Stderr+'. Diagnostic stage retained: '+$stage)}
    if(-not(Test-Path -LiteralPath $out -PathType Leaf)){throw "Final MP4 missing: $out. Diagnostic stage retained: $stage"}

    $finalProbeResult=Invoke-BoundedNativeProcess -ToolKey 'FFPROBE' -FilePath $script:FFProbeExecutablePath -Arguments @('-v','error','-count_frames','-show_streams','-show_format','-of','json','--',$out) -WorkingDirectory $ProjectRoot -StdoutPath (Join-Path $stage 'ffprobe_final_stdout.log') -StderrPath (Join-Path $stage 'ffprobe_final_stderr.log') -CommandPath (Join-Path $stage 'ffprobe_final_command.txt') -TimeoutSeconds ([int]$script:RuntimeTimeouts.ffprobe)
    if($finalProbeResult.TimedOut){throw ('C11DE_H1_R4_3_FFPROBE_TIMEOUT_SECONDS:final:'+$finalProbeResult.TimeoutSeconds)}
    if($finalProbeResult.ExitCode -ne 0){throw ('ffprobe failed on final MP4. Exit='+$finalProbeResult.ExitCode+' stderr='+$finalProbeResult.Stderr+'. Diagnostic stage retained: '+$stage)}
    $probe=$finalProbeResult.Stdout | ConvertFrom-Json
    $streams=@($probe.streams)
    if(@($streams).Count -ne 1){throw ('C11DE_H1_R4_3_FINAL_STREAM_COUNT_INVALID:'+ @($streams).Count)}
    $videoStreams=@($streams|Where-Object{$_.codec_type -eq 'video'})
    if($videoStreams.Count -ne 1){throw ('C11DE_H1_R4_3_VIDEO_STREAM_COUNT_INVALID:'+ $videoStreams.Count)}
    $v=$videoStreams[0]
    $audioStreams=@($streams|Where-Object{$_.codec_type -eq 'audio'})
    if($audioStreams.Count -ne 0){throw ('C11DE_H1_R4_3_AUDIO_STREAM_COUNT_INVALID:'+ $audioStreams.Count)}
    if([int]$v.width -ne $width -or [int]$v.height -ne $height){throw "Final resolution mismatch: $($v.width)x$($v.height); expected ${width}x${height}"}
    if([string]$v.r_frame_rate -ne ("{0}/1" -f $deliveryFps)){throw "Final FPS mismatch: $($v.r_frame_rate); expected ${deliveryFps}/1"}
    if([int]$v.nb_read_frames -ne $deliveryFrames){throw "Final frame mismatch: $($v.nb_read_frames); expected $deliveryFrames"}
    if([string]$v.codec_name -ne 'h264'){throw "Final codec mismatch: $($v.codec_name)"}
    if([string]$v.profile -notmatch 'High'){throw "Final H.264 profile is not High: $($v.profile)"}
    if([math]::Abs([double]$probe.format.duration-[double]$total) -gt 0.05){throw ('C11DE_H1_R4_3_FINAL_DURATION_MISMATCH:'+ $probe.format.duration + ':' + $total)}
    if([string]$v.pix_fmt -ne 'yuv420p'){throw "Final pixel format is not yuv420p: $($v.pix_fmt)"}
    if([string]$v.color_range -ne 'tv'){throw "Final color range is not tv: $($v.color_range)"}
    if([string]$v.field_order -notin @('', 'progressive')){throw "Final video is not progressive: field_order=$($v.field_order)"}
    if($hasAudio){
        $a=@($streams|Where-Object{$_.codec_type -eq 'audio'})|Select-Object -First 1
        if($null -eq $a){throw "Final audio stream missing although C7 audio was requested. Diagnostic stage retained: $stage"}
        if([string]$a.codec_name -ne 'aac'){throw "Final audio codec mismatch: $($a.codec_name)"}
        if([string]$a.sample_rate -ne '48000' -or [int]$a.channels -ne 2){throw "Final audio format mismatch: $($a.sample_rate) Hz / $($a.channels) channels; expected 48000 / 2"}
        if([math]::Abs([double]$v.duration-[double]$a.duration) -gt 0.05){throw "A/V duration mismatch exceeds 50 ms: video=$($v.duration) audio=$($a.duration)"}
    }else{
        $unexpectedAudio=@($streams|Where-Object{$_.codec_type -eq 'audio'})
        if($unexpectedAudio.Count -ne 0){throw 'Silent review MP4 contains an unexpected audio stream.'}
    }
    if($profile.Social -and [double]$probe.format.duration -gt [double]$profile.DurationMax){throw "Delivery target duration exceeds profile maximum $($profile.DurationMax)s."}
    foreach($toolName in @('GODOT','FFMPEG','FFPROBE')){$actualCount=[int]$script:ProcessInvocations[$toolName];$expectedCount=[int]$script:ExpectedProcessCounts[$toolName.ToLowerInvariant()];if($actualCount -ne $expectedCount){throw ('C11DE_H1_R4_3_PROCESS_COUNT_INVALID:'+ $toolName + ':' + $actualCount + ':' + $expectedCount)}}

    if($Force -and(Test-Path -LiteralPath $productRoot -PathType Container)){Remove-Item -LiteralPath $productRoot -Recurse -Force}
    New-Item -ItemType Directory -Force -Path $productRoot | Out-Null
    $productMp4=Join-Path $productRoot "${ChallengeId}_seed_${Seed}.mp4"
    Copy-Item -LiteralPath $out -Destination $productMp4 -Force
    Copy-Item -LiteralPath $request -Destination (Join-Path $productRoot 'challenge_definition_effective.json') -Force
    Copy-Item -LiteralPath $runLog -Destination (Join-Path $productRoot 'godot.log') -Force
    if(Test-Path -LiteralPath $commandFile){Copy-Item -LiteralPath $commandFile -Destination (Join-Path $productRoot 'godot_command.txt') -Force}
    Copy-Item -LiteralPath $C11EEditorialEnvelope -Destination (Join-Path $productRoot 'D_EDITORIAL_ENVELOPE_V1.json') -Force
    Copy-Item -LiteralPath ($C11EEditorialEnvelope+'.sha256') -Destination (Join-Path $productRoot 'D_EDITORIAL_ENVELOPE_V1.json.sha256') -Force
    Copy-Item -LiteralPath $C11ERuntimeAuthorizationFile -Destination (Join-Path $productRoot 'RUNTIME_AUTHORIZATION_V3.json') -Force
    Copy-Item -LiteralPath ($C11ERuntimeAuthorizationFile+'.sha256') -Destination (Join-Path $productRoot 'RUNTIME_AUTHORIZATION_V3.json.sha256') -Force
    Copy-Item -LiteralPath $PSCommandPath -Destination (Join-Path $productRoot 'C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_3.ps1') -Force
    foreach($logName in @('godot_stdout.log','godot_stderr.log','ffmpeg_stdout.log','ffmpeg_stderr.log','ffmpeg_command.txt','ffprobe_source_stdout.log','ffprobe_source_stderr.log','ffprobe_source_command.txt','ffprobe_final_stdout.log','ffprobe_final_stderr.log','ffprobe_final_command.txt')){$logPath=Join-Path $stage $logName;if(Test-Path -LiteralPath $logPath -PathType Leaf){Copy-Item -LiteralPath $logPath -Destination (Join-Path $productRoot $logName) -Force}}
    if($KeepAvi){Copy-Item -LiteralPath $avi -Destination (Join-Path $productRoot "${ChallengeId}_seed_${Seed}_source.avi") -Force}
    if($ExportGif){& ffmpeg -y -hide_banner -loglevel error -i $productMp4 -vf 'fps=24,scale=360:640:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=96:stats_mode=diff[p];[s1][p]paletteuse=dither=sierra2_4a' -loop 0 (Join-Path $productRoot "${ChallengeId}_seed_${Seed}.gif");if($LASTEXITCODE -ne 0){throw "GIF export failed. Diagnostic stage retained: $stage"}}

    $content=[string]$cfg.content.hook
    $hashtags='#VisualChallenge #GenerativeArt #GodotEngine #ProceduralArt'
    $copy="$content`n`nChallenge $ChallengeId · $($cfg.mechanic)`n`n$hashtags"
    [IO.File]::WriteAllText((Join-Path $productRoot 'social.txt'),("COPY_PASTE_READY:`n"+$copy+"`n`nTITLE:`n$ChallengeId · $($cfg.mechanic)`n`nDESCRIPTION:`n$copy`n`nHASHTAGS:`n$hashtags`n"),(New-Object Text.UTF8Encoding($false)))

    $manifest=[ordered]@{
        schema='C11-C-CHALLENGE-PRODUCTION-V3'
        revision='2.17.8'
        status='CONTRACT_SAFE_ADDITIVE_WRAPPER_PENDING_SMOKE'
        challenge_id=$ChallengeId
        seed=$Seed
        mechanic=$cfg.mechanic
        delivery_profile=$DeliveryProfile
        standard_delivery_profile='MASTER_1080'
        profile_alias=([string]$profile.AliasOf)
        simulation_canvas='1080x1920'
        logical_presentation='540x960'
        source_movie_resolution='540x960'
        delivery_resolution="${width}x${height}"
        delivery_scale_filter=("scale={0}:{1}:flags=lanczos" -f $width,$height)
        delivery_frame_selection_filter='select=not(mod(n\,2)),setpts=N/(30*TB)'
        source_to_delivery_frame_mapping='source_index=2*output_index'
        color_range='tv'
        physical_resolution="${width}x${height}"
        fps=$deliveryFps
        source_fps=$fps
        duration_seconds=$total
        frames=$deliveryFrames
        source_frames=$frames
        timing_source='hook_duration+game_duration+(optional)reveal_duration+cta_duration'
        legacy_total_duration_ignored=$true
        gop_seconds=3
        closed_gop_encoder_contract=$true
        video_codec='h264'
        pixel_format='yuv420p'
        video_profile='high'
        audio_present=([bool](@($streams|Where-Object{$_.codec_type -eq 'audio'}).Count))
        product=$productMp4
        source_definition=$source
        asset_paths=$cfg.assets
        c11de_runtime_toolchain=$authorization.toolchain
        c11de_runtime_timeouts_seconds=$authorization.timeouts_seconds
        c11de_runtime_process_counts=$script:ProcessInvocations
    }
    [IO.File]::WriteAllText((Join-Path $productRoot 'production_manifest.json'),($manifest|ConvertTo-Json -Depth 30),(New-Object Text.UTF8Encoding($false)))

    $success=$true
    Write-Host "[CHALLENGE] PASS $ChallengeId seed=$Seed -> $productRoot"
    Write-Host "[CHALLENGE] Source  ${sourceWidth}x${sourceHeight} / $frames frames -> Delivery ${width}x${height}"
}
finally{
    if($null -ne $nativeViewportState){try{Exit-ChallengeNativeViewport -State $nativeViewportState}catch{Write-Warning "No se pudo restaurar override.cfg: $($_.Exception.Message)"}}
    if($success){if(Test-Path -LiteralPath $stage){Remove-Item -LiteralPath $stage -Recurse -Force -ErrorAction SilentlyContinue}}
    else{Write-Host "[CHALLENGE] FAILURE DIAGNOSTICS RETAINED: $stage" -ForegroundColor Red}
}
