[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$PolicyPath,
    [Parameter(Mandatory=$true)][string]$ManifestPath
)
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'POWERSHELL_5_1_REQUIRED' }
$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
if ($ProjectRoot -cne 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS') { throw 'ACTIVE_CHECKOUT_PATH_MISMATCH' }
$PolicyPath = [IO.Path]::GetFullPath($PolicyPath)
$ManifestPath = [IO.Path]::GetFullPath($ManifestPath)
$PolicyName = 'C11E_E6_CHALLENGE_RUNTIME_READBACK_POLICY_DRAFT_V1.json'
$ManifestName = 'C11E_E6_CHALLENGE_RUNTIME_READBACK_EXECUTION_MANIFEST_DRAFT_V1.json'
if ((Split-Path -Leaf $PolicyPath) -cne $PolicyName -or (Split-Path -Leaf $ManifestPath) -cne $ManifestName) { throw 'POLICY_OR_MANIFEST_FILENAME_MISMATCH' }
if ((Split-Path -Parent $PolicyPath) -cne (Split-Path -Parent $ManifestPath)) { throw 'POLICY_AND_MANIFEST_MUST_SHARE_PREP_RUN_DIRECTORY' }
$AllowedPrefix = [IO.Path]::GetFullPath((Join-Path $ProjectRoot 'artifacts\tests\c11e\e6_challenge_drill_next_gate_prepare'))
if (-not $PolicyPath.StartsWith($AllowedPrefix + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'POLICY_PATH_OUTSIDE_PREPARE_EVIDENCE_ROOT' }
if (-not (Test-Path -LiteralPath $PolicyPath -PathType Leaf) -or -not (Test-Path -LiteralPath $ManifestPath -PathType Leaf)) { throw 'POLICY_OR_MANIFEST_MISSING' }
function Get-Sha([string]$Path) { return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Assert-Sidecar([string]$Path, [string]$Digest) {
    $Sidecar = $Path + '.sha256'
    $ExpectedLine = $Digest + '  ' + (Split-Path -Leaf $Path)
    if (-not (Test-Path -LiteralPath $Sidecar -PathType Leaf)) { throw ('APPROVAL_SIDECAR_MISSING:' + (Split-Path -Leaf $Sidecar)) }
    if ((Get-Content -LiteralPath $Sidecar -Raw -Encoding ASCII).Trim() -cne $ExpectedLine) { throw ('APPROVAL_SIDECAR_MISMATCH:' + (Split-Path -Leaf $Sidecar)) }
}

function Get-ProtectedPathState([string]$Root) {
    $Rows = New-Object System.Collections.ArrayList
    foreach ($Rel in @('AGENTS.md','CONTINUE.md')) {
        $Full = Join-Path $Root $Rel
        $Exists = Test-Path -LiteralPath $Full -PathType Leaf
        $Bytes = 0; $Digest = ''
        if ($Exists) {
            $Item = Get-Item -LiteralPath $Full -Force
            if (($Item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { throw ('PROTECTED_ROOT_FILE_IS_REPARSE_POINT:' + $Rel) }
            $Bytes = $Item.Length; $Digest = Get-Sha $Full
        }
        [void]$Rows.Add([ordered]@{ path = $Rel; kind = 'FILE'; exists = $Exists; bytes = $Bytes; sha256 = $Digest })
    }
    $ContinueRoot = Join-Path $Root '.continue'
    $ContinueExists = Test-Path -LiteralPath $ContinueRoot -PathType Container
    [void]$Rows.Add([ordered]@{ path = '.continue'; kind = 'DIRECTORY'; exists = $ContinueExists; bytes = 0; sha256 = '' })
    if ($ContinueExists) {
        $RootItem = Get-Item -LiteralPath $ContinueRoot -Force
        if (($RootItem.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { throw 'PROTECTED_CONTINUE_ROOT_IS_REPARSE_POINT' }
        $Items = @(Get-ChildItem -LiteralPath $ContinueRoot -Force -Recurse | Sort-Object { $_.FullName.ToLowerInvariant() })
        foreach ($Item in $Items) {
            if (($Item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { throw ('PROTECTED_CONTINUE_TREE_CONTAINS_REPARSE_POINT:' + $Item.FullName) }
            $RelPath = $Item.FullName.Substring($Root.TrimEnd('\').Length + 1).Replace('\','/')
            if ($Item.PSIsContainer) {
                [void]$Rows.Add([ordered]@{ path = $RelPath; kind = 'DIRECTORY'; exists = $true; bytes = 0; sha256 = '' })
            } else {
                [void]$Rows.Add([ordered]@{ path = $RelPath; kind = 'FILE'; exists = $true; bytes = $Item.Length; sha256 = (Get-Sha $Item.FullName) })
            }
        }
    }
    return ,@($Rows.ToArray())
}
$PolicySha = Get-Sha $PolicyPath
$ManifestSha = Get-Sha $ManifestPath
Assert-Sidecar -Path $PolicyPath -Digest $PolicySha
Assert-Sidecar -Path $ManifestPath -Digest $ManifestSha
$Policy = Get-Content -LiteralPath $PolicyPath -Raw -Encoding UTF8 | ConvertFrom-Json
$Manifest = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($Policy.status -cne 'DRAFT_NOT_APPROVED_NOT_EFFECTIVE' -or $Manifest.status -cne 'DRAFT_NOT_AUTHORIZED_NOT_EXECUTED') { throw 'DRAFT_STATUS_REQUIRED' }
if ($Manifest.policy_sha256 -cne $PolicySha -or $Manifest.authorization.policy_sha256 -cne $PolicySha) { throw 'POLICY_HASH_NOT_BOUND_IN_MANIFEST' }
$ProjectPrefix = $ProjectRoot.TrimEnd('\') + '\'
if (-not $PolicyPath.StartsWith($ProjectPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'POLICY_PATH_OUTSIDE_ACTIVE_CHECKOUT' }
$ExpectedPolicyRef = $PolicyPath.Substring($ProjectPrefix.Length).Replace('\','/')
if ($Manifest.policy_ref -cne $ExpectedPolicyRef) { throw 'POLICY_REFERENCE_PATH_MISMATCH' }
if ($Manifest.manifest_sha256_binding -cne 'EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD' -or $Manifest.authorization.manifest_sha256_binding -cne 'EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD') { throw 'MANIFEST_HASH_BINDING_DECLARATION_MISMATCH' }
if ($Manifest.authorization.one_shot -ne $true -or $Manifest.authorization.operator_identity -cne 'Vicente' -or $Manifest.authorization.status -cne 'NOT_AUTHORIZED' -or $Manifest.authorization.governance_approval_required -cne 'APPROVE_D4_8_SUCCESSOR_FOR_CHALLENGE_ONE_IMPORT_PLUS_18_RUNTIME_READBACK_ONLY_NO_MEDIA_TEST_ONLY' -or $Manifest.authorization.final_consent_required -cne 'AUTHORIZE_E6_CHALLENGE_ONE_EDITOR_IMPORT_PLUS_18_NESTED_HEADLESS_D_CONSUMER_READBACK_NO_MEDIA_TEST_ONLY') { throw 'MANIFEST_AUTHORIZATION_REQUIREMENTS_MISMATCH' }
if ($Policy.immutable_predecessor.sha256 -cne '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07' -or $Policy.immutable_predecessor.status -cne 'UNCHANGED_BLOCKED') { throw 'D4_8_V2_PREDECESSOR_MISMATCH' }
$ExpectedArtifactsIgnorePath = 'artifacts/.gdignore'
$ExpectedArtifactsIgnoreSha = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
function Assert-ArtifactsScanExclusion {
    $IgnorePath = Join-Path $ProjectRoot 'artifacts\.gdignore'
    if (-not (Test-Path -LiteralPath $IgnorePath -PathType Leaf)) { throw 'GODOT_ARTIFACTS_GDIGNORE_MISSING' }
    if ((Get-Item -LiteralPath $IgnorePath).Length -ne 0 -or (Get-Sha $IgnorePath) -cne $ExpectedArtifactsIgnoreSha) { throw 'GODOT_ARTIFACTS_GDIGNORE_HASH_OR_SIZE_MISMATCH' }
    foreach ($Object in @($Policy.artifact_scan_exclusion, $Manifest.artifact_scan_exclusion)) {
        if ($null -eq $Object -or $Object.path -cne $ExpectedArtifactsIgnorePath -or $Object.bytes -ne 0 -or $Object.sha256 -cne $ExpectedArtifactsIgnoreSha -or $Object.mechanism -cne 'EMPTY_GODOT_GDIGNORE' -or $Object.scope -cne 'ENTIRE_ARTIFACTS_SUBTREE_EXCLUDED_FROM_GODOT_FILESYSTEM_SCAN_AND_IMPORT' -or $Object.runtime_access -cne 'ABSOLUTE_OS_PATH_WITH_FILEACCESS_FOR_BOUND_D_ENVELOPES') { throw 'ARTIFACTS_SCAN_EXCLUSION_POLICY_OR_MANIFEST_MISMATCH' }
    }
    if ($Policy.runtime_requirements.require_artifacts_scan_exclusion -ne $true -or $Policy.runtime_requirements.artifact_scan_exclusion_path -cne $ExpectedArtifactsIgnorePath -or $Policy.runtime_requirements.artifact_envelopes_read_by_absolute_fileaccess -ne $true) { throw 'ARTIFACTS_SCAN_EXCLUSION_RUNTIME_REQUIREMENT_MISMATCH' }
}
Assert-ArtifactsScanExclusion
$C11C = Join-Path $ProjectRoot 'release\C11C_FREEZE_PACKAGE_MANIFEST.json'
$D48 = Join-Path $ProjectRoot 'definitions\c11d\production\C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'
$C11CSha = Get-Sha $C11C; $D48Sha = Get-Sha $D48
$ProtectedBeforeApproval = Get-ProtectedPathState $ProjectRoot
if ($C11CSha -cne 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953') { throw 'C11C_FROZEN_MANIFEST_MISMATCH' }
if ($D48Sha -cne '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07') { throw 'D4_8_V2_MISMATCH' }
foreach ($Key in @('audio','ffmpeg','ffprobe','mux','media_output','production_dispatch','renderer_release','batch_id')) { if ($Policy.proposed_scope.$Key -ne $false) { throw ('POLICY_FORBIDDEN_SCOPE_NOT_FALSE:' + $Key) } }
if (($Policy.proposed_scope.selectors -join '|') -cne 'CHALLENGE_001|CHALLENGE_002|CHALLENGE_004|CHALLENGE_005|CHALLENGE_006|CHALLENGE_007' -or ($Policy.proposed_scope.nested_probes_per_selector -join '|') -cne 'A|B_REPEAT|C_CHANGED_MUSIC_SEED' -or $Policy.proposed_scope.top_level_smoke18_rows_added -ne 0 -or $Policy.proposed_scope.editor_import_processes -ne 1 -or $Policy.proposed_scope.challenge_runtime_invocations -ne 18 -or $Policy.proposed_scope.godot_processes_total -ne 19 -or $Policy.proposed_scope.max_concurrent_godot_processes -ne 1 -or $Policy.proposed_scope.max_processes_per_attempt -ne 19) { throw 'POLICY_SCOPE_NOT_EXACT' }
if ($Manifest.project_root -cne $ProjectRoot -or $Manifest.scene -cne 'res://Main.tscn') { throw 'MANIFEST_PROJECT_OR_SCENE_MISMATCH' }
if ($Manifest.process_model.sequential -ne $true -or $Manifest.process_model.total_godot_processes -ne 19 -or $Manifest.process_model.editor_import_processes -ne 1 -or $Manifest.process_model.runtime_invocations -ne 18 -or $Manifest.process_model.max_concurrent -ne 1 -or $Manifest.process_model.stop_on_first_failure -ne $true -or $Manifest.process_model.timeout_seconds_per_process -ne 300) { throw 'PROCESS_MODEL_NOT_EXACT' }
$ExpectedImportArgv = @('--headless','--editor','--path',$ProjectRoot,'--import')
if ($Manifest.import_preflight.process_count -ne 1 -or $Manifest.import_preflight.timeout_seconds -ne 300 -or $Manifest.import_preflight.required_exit_code -ne 0 -or $Manifest.import_preflight.required_stderr_bytes -ne 0 -or $Manifest.import_preflight.global_script_class_cache -cne '.godot/global_script_class_cache.cfg') { throw 'GODOT_EDITOR_IMPORT_PREFLIGHT_NOT_EXACT' }
if (($Manifest.import_preflight.argv -join '|') -cne ($ExpectedImportArgv -join '|')) { throw 'GODOT_EDITOR_IMPORT_ARGV_MISMATCH' }
if (($Manifest.import_preflight.required_global_classes -join '|') -cne 'VideoTimeline|FrameSnapshot|SimulationResult|ChallengeRuntimeContext|UnifiedSocialFrame|PresentationProfile|CoordinateMapper') { throw 'GODOT_GLOBAL_CLASS_CACHE_ALLOWLIST_MISMATCH' }
if ($Manifest.invocations.Count -ne 18 -or $Manifest.runtime_expected_frame_total_across_nested_probes -ne 10800) { throw 'INVOCATION_COUNT_OR_FRAME_TOTAL_NOT_EXACT' }
$ExpectedSelectors = @('CHALLENGE_001','CHALLENGE_002','CHALLENGE_004','CHALLENGE_005','CHALLENGE_006','CHALLENGE_007')
$ExpectedVariants = @('A','B_REPEAT','C_CHANGED_MUSIC_SEED')
$ExpectedPairs = @()
foreach ($Selector in $ExpectedSelectors) { foreach ($Variant in $ExpectedVariants) { $ExpectedPairs += ($Selector + '|' + $Variant) } }
$ActualPairs = @($Manifest.invocations | ForEach-Object { $_.smoke18_parent_row + '|' + $_.probe_variant })
if (($ActualPairs -join ';') -cne ($ExpectedPairs -join ';')) { throw 'INVOCATION_SELECTOR_VARIANT_ORDER_MISMATCH' }
$ExpectedAllowed = @('one editor-import stdout log','one editor-import stderr log','one stdout log per runtime invocation','one stderr log per runtime invocation','one JSON process receipt per invocation','one summary receipt','sidecars','compact evidence ZIP','Godot .godot import/class cache only')
$ExpectedForbidden = @('PNG','JPG','MP4','WAV','PCM','AAC','MP3','AVI','muxed files','MovieWriter','BatchId','any canonical source mutation','any C11-C/D4.8 write')
if (($Manifest.outputs.allowed -join '|') -cne ($ExpectedAllowed -join '|')) { throw 'OUTPUT_ALLOWLIST_NOT_EXACT' }
if (($Manifest.outputs.forbidden -join '|') -cne ($ExpectedForbidden -join '|')) { throw 'FORBIDDEN_OUTPUT_ALLOWLIST_NOT_EXACT' }
$ExpectedDependencyPaths = @('project.godot','Main.tscn','core/authoring/ChallengeMigrationAdapter.gd','core/execution/ChallengeTimelineBuilder.gd','core/authoring/ChallengeTimeLiine.gd','core/authoring/TemporalCore.gd','core/validation/ChallengeDefinitionValidator.gd','core/presentation/PresentationProfile.gd','core/validation/PresentationProfileValidator.gd','tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd','tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd','GeneradorMaestro.gd')
if ($Manifest.source_dependency_pins.Count -ne 12) { throw 'SOURCE_DEPENDENCY_PIN_COUNT_MISMATCH' }
$DependencyPaths = @($Manifest.source_dependency_pins | ForEach-Object { $_.path })
$ActualDependencySet = (@($DependencyPaths | Sort-Object) -join '|')
$ExpectedDependencySet = (@($ExpectedDependencyPaths | Sort-Object) -join '|')
if ($ActualDependencySet -cne $ExpectedDependencySet) { throw 'SOURCE_DEPENDENCY_PIN_SET_MISMATCH' }
foreach ($Pin in $Manifest.source_dependency_pins) {
    $PinPath = [IO.Path]::GetFullPath((Join-Path $ProjectRoot ($Pin.path -replace '/', '\')))
    if (-not $PinPath.StartsWith($ProjectPrefix, [StringComparison]::OrdinalIgnoreCase) -or -not (Test-Path -LiteralPath $PinPath -PathType Leaf)) { throw ('SOURCE_DEPENDENCY_PATH_INVALID:' + $Pin.path) }
    if ((Get-Sha $PinPath) -cne $Pin.sha256 -or (Get-Item -LiteralPath $PinPath).Length -ne $Pin.bytes) { throw ('SOURCE_DEPENDENCY_PIN_MISMATCH:' + $Pin.path) }
}
$ExpectedCanonical = @{
    'CHALLENGE_001' = @{ path = 'challenges/CHALLENGE_001.json'; bytes = 1085; sha256 = 'ec8925fa5b4ab996a791c8cf7f5b139470774720f57880c5b01b2d0aa5b57bea' }
    'CHALLENGE_002' = @{ path = 'challenges/CHALLENGE_002.json'; bytes = 1218; sha256 = 'db5d70a28c460e986e785c6787447529372ac5ea3b5a7ff0507667decbe2a160' }
    'CHALLENGE_004' = @{ path = 'challenges/CHALLENGE_004.json'; bytes = 1543; sha256 = '6a674c02c2d8831a872691954f1cc40e2492193f9b136f60656730a7be686b71' }
    'CHALLENGE_005' = @{ path = 'challenges/CHALLENGE_005.json'; bytes = 917; sha256 = 'e173736fcbb0e340cd250be1111fa9d38489934d55cc0e0c93835c66f9596e30' }
    'CHALLENGE_006' = @{ path = 'challenges/CHALLENGE_006.json'; bytes = 1097; sha256 = '2d7d7397cbb0a2109f300859a5d7c0830ded0553522a5120f61750f5bc0b5694' }
    'CHALLENGE_007' = @{ path = 'challenges/CHALLENGE_007.json'; bytes = 1388; sha256 = '269f9588e5a6b7d253e2e944440cc41dc3a9db8967775ffa819edebe729a3a61' }
}
for ($i = 0; $i -lt 18; $i++) {
    $Inv = $Manifest.invocations[$i]
    $Selector = [string]$Inv.smoke18_parent_row
    $Variant = [string]$Inv.probe_variant
    if ([int]$Inv.ordinal -ne ($i + 1) -or $Inv.status -cne 'PREPARED_NOT_AUTHORIZED_NOT_EXECUTED' -or $Inv.probe_is_nested_not_top_level_row -ne $true -or $Inv.source_fps -ne 60) { throw ('INVOCATION_METADATA_MISMATCH:' + ($i + 1)) }
    $CanonicalPin = $ExpectedCanonical[$Selector]
    if ($null -eq $CanonicalPin -or $Inv.canonical_config.path -cne $CanonicalPin.path -or $Inv.canonical_config.bytes -ne $CanonicalPin.bytes -or $Inv.canonical_config.sha256 -cne $CanonicalPin.sha256) { throw ('CANONICAL_CONFIG_MANIFEST_PIN_MISMATCH:' + $Selector) }
    $ConfigPath = [IO.Path]::GetFullPath((Join-Path $ProjectRoot ($Inv.canonical_config.path -replace '/', '\')))
    $EnvelopePath = [IO.Path]::GetFullPath((Join-Path $ProjectRoot ($Inv.envelope.path -replace '/', '\')))
    if (-not $ConfigPath.StartsWith($ProjectPrefix, [StringComparison]::OrdinalIgnoreCase) -or -not $EnvelopePath.StartsWith($ProjectPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw ('INVOCATION_INPUT_PATH_ESCAPE:' + ($i + 1)) }
    if ((Get-Sha $ConfigPath) -cne $Inv.canonical_config.sha256 -or (Get-Item -LiteralPath $ConfigPath).Length -ne $Inv.canonical_config.bytes) { throw ('CANONICAL_CONFIG_FILE_PIN_MISMATCH:' + $Selector) }
    if ((Get-Sha $EnvelopePath) -cne $Inv.envelope.sha256 -or (Get-Item -LiteralPath $EnvelopePath).Length -ne $Inv.envelope.bytes) { throw ('ENVELOPE_FILE_PIN_MISMATCH:' + ($i + 1)) }
    Assert-Sidecar -Path $EnvelopePath -Digest $Inv.envelope.sha256
    $ExpectedArgv = @('--headless','--path',$ProjectRoot,'--scene','res://Main.tscn','--','--config=' + $ConfigPath,'--c11e-editorial-envelope=' + $EnvelopePath)
    # Compare the Windows argv semantically but exactly after canonical path normalization.
    # Python ntpath and .NET GetFullPath may serialize equivalent paths with different case/separators.
    $ActualArgv = @($Inv.argv | ForEach-Object { [string]$_ })
    if ($ActualArgv.Count -ne 8) { throw ('INVOCATION_ARGV_CARDINALITY_MISMATCH:' + ($i + 1)) }
    if ($ActualArgv[0] -cne '--headless' -or $ActualArgv[1] -cne '--path' -or $ActualArgv[3] -cne '--scene' -or $ActualArgv[4] -cne 'res://Main.tscn' -or $ActualArgv[5] -cne '--') { throw ('INVOCATION_ARGV_FIXED_TOKENS_MISMATCH:' + ($i + 1)) }
    foreach ($RelativeInput in @([string]$Inv.canonical_config.path, [string]$Inv.envelope.path)) {
        $RelativeNormalized = $RelativeInput.Replace('/', '\')
        $RelativeSegments = @($RelativeNormalized.Split('\'))
        if ([IO.Path]::IsPathRooted($RelativeNormalized) -or $RelativeNormalized.StartsWith('\') -or $RelativeNormalized.Contains(':') -or ($RelativeSegments -contains '.') -or ($RelativeSegments -contains '..') -or [string]::IsNullOrWhiteSpace($RelativeNormalized)) { throw ('INVOCATION_RELATIVE_PATH_NOT_CANONICAL:' + ($i + 1)) }
    }
    $ActualProjectRoot = [string]$ActualArgv[2]
    if (-not [IO.Path]::IsPathRooted($ActualProjectRoot)) { throw ('INVOCATION_PROJECT_ROOT_NOT_ABSOLUTE:' + ($i + 1)) }
    $ActualProjectRootCanonical = [IO.Path]::GetFullPath($ActualProjectRoot).TrimEnd('\')
    $ExpectedProjectRootCanonical = $ProjectRoot.TrimEnd('\')
    if ([string]::Compare($ActualProjectRootCanonical, $ExpectedProjectRootCanonical, $true) -ne 0) { throw ('INVOCATION_PROJECT_ROOT_MISMATCH:' + ($i + 1)) }
    $ConfigPrefix = '--config='
    $EnvelopePrefix = '--c11e-editorial-envelope='
    if (-not $ActualArgv[6].StartsWith($ConfigPrefix, [StringComparison]::Ordinal) -or -not $ActualArgv[7].StartsWith($EnvelopePrefix, [StringComparison]::Ordinal)) { throw ('INVOCATION_ARGV_INPUT_SWITCH_MISMATCH:' + ($i + 1)) }
    $ActualConfigRaw = $ActualArgv[6].Substring($ConfigPrefix.Length)
    $ActualEnvelopeRaw = $ActualArgv[7].Substring($EnvelopePrefix.Length)
    foreach ($ActualPath in @($ActualConfigRaw, $ActualEnvelopeRaw)) {
        if (-not [IO.Path]::IsPathRooted($ActualPath)) { throw ('INVOCATION_ARGV_INPUT_PATH_NOT_ABSOLUTE:' + ($i + 1)) }
        $ActualSegments = @($ActualPath.Replace('/', '\').Split('\'))
        if (($ActualSegments -contains '.') -or ($ActualSegments -contains '..')) { throw ('INVOCATION_ARGV_INPUT_PATH_HAS_DOT_SEGMENT:' + ($i + 1)) }
    }
    $ActualConfigCanonical = [IO.Path]::GetFullPath($ActualConfigRaw)
    $ActualEnvelopeCanonical = [IO.Path]::GetFullPath($ActualEnvelopeRaw)
    if (-not $ActualConfigCanonical.StartsWith($ProjectPrefix, [StringComparison]::OrdinalIgnoreCase) -or -not $ActualEnvelopeCanonical.StartsWith($ProjectPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw ('INVOCATION_ARGV_INPUT_PATH_ESCAPE:' + ($i + 1)) }
    if ([string]::Compare($ActualConfigCanonical, $ConfigPath, $true) -ne 0 -or [string]::Compare($ActualEnvelopeCanonical, $EnvelopePath, $true) -ne 0) { throw ('INVOCATION_ARGV_NOT_EXACT:' + ($i + 1)) }
    if ($Inv.expected_completion_marker -cne 'C11E_E4A6_LIVE_CONSUMER_SUMMARY=' -or $Inv.expected_mount_count -ne 1 -or $Inv.expected_reserved_band_black_frames -ne $Inv.total_frames) { throw ('INVOCATION_OUTPUT_PREDICATE_MISMATCH:' + ($i + 1)) }
    foreach ($ForbiddenToken in @('--write-movie','--audio-output','--movie','--path-to-movie','--render')) { if (@($Inv.argv | Where-Object { ([string]$_).Contains($ForbiddenToken) }).Count -gt 0) { throw ('FORBIDDEN_RUNTIME_ARGV_TOKEN:' + $ForbiddenToken) } }
}
if ($Manifest.godot.sha256 -cne '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d' -or $Manifest.godot.bytes -ne 179589128 -or $Manifest.godot.version -cne '4.7.1.stable.mono.official.a13da4feb') { throw 'GODOT_MANIFEST_PIN_MISMATCH' }
$GodotPath = [IO.Path]::GetFullPath([string]$Manifest.godot.path)
if (-not (Test-Path -LiteralPath $GodotPath -PathType Leaf)) { throw 'PINNED_GODOT_EXECUTABLE_MISSING' }
if ((Get-Sha $GodotPath) -cne $Manifest.godot.sha256 -or (Get-Item -LiteralPath $GodotPath).Length -ne $Manifest.godot.bytes) { throw 'PINNED_GODOT_EXECUTABLE_HASH_OR_SIZE_MISMATCH' }
$SupportSet = @(
    'tools/c11d/d9/c11e_e6_challenge_drill_next_gate_prepare_v1.py',
    'tools/c11d/d9/c11e_e6_challenge_runtime_readback_execute_v1.py',
    'tools/c11d/d9/RUN_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1',
    'tools/c11d/d9/APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1'
)
if ($Manifest.runtime_support.Count -ne 4) { throw 'RUNTIME_SUPPORT_PIN_CARDINALITY_MISMATCH' }
foreach ($Rel in $SupportSet) {
    $Pin = @($Manifest.runtime_support | Where-Object { $_.path -ceq $Rel })
    if ($Pin.Count -ne 1) { throw ('RUNTIME_SUPPORT_PIN_MISSING_OR_DUPLICATE:' + $Rel) }
    $SupportPath = Join-Path $ProjectRoot ($Rel -replace '/', '\')
    if ((Get-Sha $SupportPath) -cne $Pin[0].sha256 -or (Get-Item -LiteralPath $SupportPath).Length -ne $Pin[0].bytes) { throw ('RUNTIME_SUPPORT_PIN_MISMATCH:' + $Rel) }
}
Write-Output ('POLICY_SHA256=' + $PolicySha)
Write-Output ('MANIFEST_SHA256=' + $ManifestSha)
Write-Output ('C11C_SHA256=' + $C11CSha)
Write-Output ('D4_8_V2_SHA256=' + $D48Sha)
Write-Output 'CHALLENGE_SCOPE=1_EDITOR_IMPORT_PLUS_18_SEQUENTIAL_GODOT; 19_TOTAL_PROCESSES; 10800_FRAMES; NO_MEDIA'
$PolicyApproval = Read-Host 'Introduce exactamente APPROVE_SUCCESSOR_POLICY_SHA256:<SHA256>'
if ($PolicyApproval -cne ('APPROVE_SUCCESSOR_POLICY_SHA256:' + $PolicySha)) { throw 'POLICY_HASH_APPROVAL_MISMATCH' }
$ManifestApproval = Read-Host 'Introduce exactamente APPROVE_EXECUTION_MANIFEST_SHA256:<SHA256>'
if ($ManifestApproval -cne ('APPROVE_EXECUTION_MANIFEST_SHA256:' + $ManifestSha)) { throw 'MANIFEST_HASH_APPROVAL_MISMATCH' }
$Operator = Read-Host 'Identidad del operador (Vicente)'
if ($Operator -cne 'Vicente') { throw 'OPERATOR_IDENTITY_MISMATCH' }
$GovToken = 'APPROVE_D4_8_SUCCESSOR_FOR_CHALLENGE_ONE_IMPORT_PLUS_18_RUNTIME_READBACK_ONLY_NO_MEDIA_TEST_ONLY'
$GovApproval = Read-Host 'Aprobación de gobernanza D4.8 successor (token exacto mostrado en el overlay)'
if ($GovApproval -cne $GovToken) { throw 'D4_8_SUCCESSOR_GOVERNANCE_APPROVAL_MISMATCH' }
$Consent = 'AUTHORIZE_E6_CHALLENGE_ONE_EDITOR_IMPORT_PLUS_18_NESTED_HEADLESS_D_CONSUMER_READBACK_NO_MEDIA_TEST_ONLY'
$FinalConsent = Read-Host 'Consentimiento final one-shot (token exacto mostrado en el overlay)'
if ($FinalConsent -cne $Consent) { throw 'FINAL_CONSENT_MISMATCH' }
$AuthRoot = Join-Path $ProjectRoot 'artifacts\tests\c11e\e6_challenge_runtime_readback_authorization'
if (-not (Test-Path -LiteralPath $AuthRoot)) { New-Item -ItemType Directory -Path $AuthRoot -ErrorAction Stop | Out-Null }
$script:AlreadyIssued = $false
Get-ChildItem -LiteralPath $AuthRoot -Filter 'authorization_record.json' -File -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
    $Old = Get-Content -LiteralPath $_.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($Old.approvals.policy_sha256 -ceq $PolicySha -and $Old.approvals.manifest_sha256 -ceq $ManifestSha) { $script:AlreadyIssued = $true }
}
if ($script:AlreadyIssued) { throw 'AUTHORIZATION_ALREADY_ISSUED_FOR_EXACT_HASH_PAIR' }
# Recheck immutable authorities, source dependency closure, all 18 input pins, runtime support and draft bytes immediately before issuing the record.
Assert-ArtifactsScanExclusion
if ((Get-Sha $C11C) -cne $C11CSha -or (Get-Sha $D48) -cne $D48Sha -or (Get-Sha $PolicyPath) -cne $PolicySha -or (Get-Sha $ManifestPath) -cne $ManifestSha) { throw 'PRE_AUTHORIZATION_HASH_DRIFT' }
Assert-Sidecar -Path $PolicyPath -Digest $PolicySha
Assert-Sidecar -Path $ManifestPath -Digest $ManifestSha
$ProtectedBeforeRecord = Get-ProtectedPathState $ProjectRoot
if ((ConvertTo-Json -InputObject $ProtectedBeforeRecord -Depth 8 -Compress) -cne (ConvertTo-Json -InputObject $ProtectedBeforeApproval -Depth 8 -Compress)) { throw 'PROTECTED_BASELINE_FILES_DRIFT_DURING_APPROVAL' }
foreach ($Pin in $Manifest.source_dependency_pins) {
    $PinPath = Join-Path $ProjectRoot ($Pin.path -replace '/', '\')
    if ((Get-Sha $PinPath) -cne $Pin.sha256 -or (Get-Item -LiteralPath $PinPath).Length -ne $Pin.bytes) { throw ('PRE_AUTHORIZATION_SOURCE_DEPENDENCY_DRIFT:' + $Pin.path) }
}
if ((Get-Sha $GodotPath) -cne $Manifest.godot.sha256 -or (Get-Item -LiteralPath $GodotPath).Length -ne $Manifest.godot.bytes) { throw 'PRE_AUTHORIZATION_GODOT_BINARY_DRIFT' }
foreach ($Pin in $Manifest.runtime_support) {
    $SupportPath = Join-Path $ProjectRoot ($Pin.path -replace '/', '\')
    if ((Get-Sha $SupportPath) -cne $Pin.sha256 -or (Get-Item -LiteralPath $SupportPath).Length -ne $Pin.bytes) { throw ('PRE_AUTHORIZATION_RUNTIME_SUPPORT_DRIFT:' + $Pin.path) }
}
for ($i = 0; $i -lt 18; $i++) {
    $Inv = $Manifest.invocations[$i]
    $ConfigPath = Join-Path $ProjectRoot ($Inv.canonical_config.path -replace '/', '\')
    $EnvelopePath = Join-Path $ProjectRoot ($Inv.envelope.path -replace '/', '\')
    if ((Get-Sha $ConfigPath) -cne $Inv.canonical_config.sha256 -or (Get-Item -LiteralPath $ConfigPath).Length -ne $Inv.canonical_config.bytes) { throw ('PRE_AUTHORIZATION_CONFIG_DRIFT:' + $Inv.smoke18_parent_row) }
    if ((Get-Sha $EnvelopePath) -cne $Inv.envelope.sha256 -or (Get-Item -LiteralPath $EnvelopePath).Length -ne $Inv.envelope.bytes) { throw ('PRE_AUTHORIZATION_ENVELOPE_DRIFT:' + $Inv.ordinal) }
    Assert-Sidecar -Path $EnvelopePath -Digest $Inv.envelope.sha256
}
$AuthId = 'CHALAUTH_' + [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssZ') + '_' + ([Guid]::NewGuid().ToString('N').Substring(0,8).ToUpperInvariant())
$AuthDir = Join-Path $AuthRoot $AuthId
New-Item -ItemType Directory -Path $AuthDir -ErrorAction Stop | Out-Null
$RecordPath = Join-Path $AuthDir 'authorization_record.json'
$Record = [ordered]@{
    schema = 'C11E-E6-CHALLENGE-RUNTIME-READBACK-AUTHORIZATION-V1'
    authorization_id = $AuthId
    status = 'APPROVED_ONE_SHOT_TEST_ONLY'
    execution_authorized = $true
    operator_identity = $Operator
    approvals = [ordered]@{ policy_sha256 = $PolicySha; manifest_sha256 = $ManifestSha; d4_8_successor_governance = $GovToken }
    governance_approval = $GovToken
    final_consent = $Consent
    scope = [ordered]@{
        selectors = $ExpectedSelectors
        variants = $ExpectedVariants
        godot_processes_total = 19
        editor_import_processes = 1
        challenge_runtime_invocations = 18
        max_processes_per_attempt = 19
        max_concurrent_godot_processes = 1
        artifact_scan_exclusion = $Manifest.artifact_scan_exclusion
        media_output = $false; audio = $false; ffmpeg = $false; ffprobe = $false; mux = $false
        production_dispatch = $false; smoke18 = $false; batch_id = $false; release_authority = 'NONE'
    }
    policy_sha256 = $PolicySha
    manifest_sha256 = $ManifestSha
    protected_baseline_path_snapshot = $ProtectedBeforeRecord
    issued_utc = [DateTime]::UtcNow.ToString('o')
    one_shot = $true
}
$Json = ($Record | ConvertTo-Json -Depth 30) + "`n"
if (Test-Path -LiteralPath $RecordPath) { throw 'AUTHORIZATION_RECORD_COLLISION' }
[IO.File]::WriteAllText($RecordPath, $Json, [System.Text.UTF8Encoding]::new($false))
$RecordSha = Get-Sha $RecordPath
$AuthSidecar = $RecordPath + '.sha256'
[IO.File]::WriteAllText($AuthSidecar, ($RecordSha + '  authorization_record.json' + "`n"), [Text.Encoding]::ASCII)
if ((Get-Sha $RecordPath) -cne $RecordSha -or (Get-Content -LiteralPath $AuthSidecar -Raw -Encoding ASCII).Trim() -cne ($RecordSha + '  authorization_record.json')) { throw 'AUTHORIZATION_POSTIMAGE_MISMATCH' }
$ProtectedAfterRecord = Get-ProtectedPathState $ProjectRoot
if ((ConvertTo-Json -InputObject $ProtectedAfterRecord -Depth 8 -Compress) -cne (ConvertTo-Json -InputObject $ProtectedBeforeApproval -Depth 8 -Compress)) { throw 'PROTECTED_BASELINE_FILES_CHANGED_DURING_AUTHORIZATION' }
Write-Output ('AUTHORIZATION_RECORD=' + $RecordPath)
Write-Output ('AUTHORIZATION_SHA256=' + $RecordSha)
Write-Output 'AUTHORIZATION_RECORD=CREATED_ONE_SHOT_TEST_ONLY; NO_PROCESS_EXECUTED'
