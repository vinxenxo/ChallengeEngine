[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectRoot
)

$ErrorActionPreference = 'Stop'

$parseTokens = $null
$parseErrors = $null
[void][System.Management.Automation.Language.Parser]::ParseFile(
    $PSCommandPath,
    [ref]$parseTokens,
    [ref]$parseErrors
)
if ($parseErrors.Count -ne 0) {
    throw 'POWERSHELL_5_1_AST_PARSE_FAILED/APPROVAL_GATE'
}
Write-Output 'POWERSHELL_5_1_AST_PARSE=PASS/APPROVAL_GATE'

if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) {
    throw 'WINDOWS_POWERSHELL_5_1_REQUIRED'
}

$ProjectRoot = [System.IO.Path]::GetFullPath($ProjectRoot)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) {
    throw 'PROJECT_ROOT_MISSING'
}

$PolicyRel = 'definitions\c11e\test_only\C11E_E6_LOOP_FULL_TIMEBASE_SUCCESSOR_POLICY_DRAFT_V1.json'
$ManifestRel = 'definitions\c11e\test_only\C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_MANIFEST_DRAFT_V1.json'
$TemplateRel = 'definitions\c11e\test_only\C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_AUTHORIZATION_TEMPLATE_V1.json'
$RecordRel = 'artifacts\tests\c11e\e6_loop_full_timebase_sequence_v1\authorization_record.json'

$PolicyPath = Join-Path $ProjectRoot $PolicyRel
$ManifestPath = Join-Path $ProjectRoot $ManifestRel
$TemplatePath = Join-Path $ProjectRoot $TemplateRel
$RecordPath = Join-Path $ProjectRoot $RecordRel
$SidecarPath = $RecordPath + '.sha256'

foreach ($requiredPath in @($PolicyPath, $ManifestPath, $TemplatePath)) {
    if (-not (Test-Path -LiteralPath $requiredPath -PathType Leaf)) {
        throw ('APPROVAL_INPUT_MISSING:' + $requiredPath)
    }
}

if (Test-Path -LiteralPath $RecordPath) { throw 'AUTHORIZATION_RECORD_ALREADY_EXISTS_NO_OVERWRITE' }
if (Test-Path -LiteralPath $SidecarPath) { throw 'AUTHORIZATION_SIDECAR_ALREADY_EXISTS_NO_OVERWRITE' }

$Policy = Get-Content -LiteralPath $PolicyPath -Raw -Encoding UTF8 | ConvertFrom-Json
$Manifest = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
$Template = Get-Content -LiteralPath $TemplatePath -Raw -Encoding UTF8 | ConvertFrom-Json

if ($Policy.schema -ne 'C11E-E6-LOOP-FULL-TIMEBASE-SUCCESSOR-POLICY-V1' -or $Policy.status -ne 'DRAFT_UNAPPROVED_NOT_AUTHORIZED' -or $Policy.execution_authorized -ne $false) {
    throw 'SUCCESSOR_POLICY_NOT_UNARMED_DRAFT'
}
if ($Manifest.schema -ne 'C11E-E6-LOOP-FULL-TIMEBASE-EXECUTION-MANIFEST-V1' -or $Manifest.status -ne 'DRAFT_UNARMED_EXACT_HASH_APPROVALS_PENDING' -or $Manifest.execution_authorized -ne $false) {
    throw 'EXECUTION_MANIFEST_NOT_UNARMED_DRAFT'
}
if ($Template.schema -ne 'C11E-E6-LOOP-FULL-TIMEBASE-AUTHORIZATION-TEMPLATE-V1' -or $Template.execution_authorized -ne $false) {
    throw 'AUTHORIZATION_TEMPLATE_SCHEMA_OR_STATE_INVALID'
}
if ($Policy.scope_id -ne $Manifest.scope_id -or $Policy.scope_id -ne 'E6_LOOP_SIX_SELECTORS_FULL_TIMEBASE_3990_DIRECT_SCENE_QIMAGE_PNG_TEST_ONLY') {
    throw 'APPROVAL_SCOPE_ID_MISMATCH'
}
if ($Manifest.one_shot_authorization.record_path -ne $RecordRel.Replace('\', '/') -or $Manifest.one_shot_authorization.template_path -ne $TemplateRel.Replace('\', '/')) {
    throw 'APPROVAL_RECORD_PATH_NOT_BOUND_BY_MANIFEST'
}
if ([int]$Manifest.execution_processes.godot_invocation_limit -ne 3) { throw 'APPROVAL_GODOT_PROCESS_LIMIT_MISMATCH' }
$InvocationIds = @($Manifest.execution_processes.invocations | ForEach-Object { [string]$_.id })
if (($InvocationIds -join ',') -cne 'godot_import,godot_script_check,godot_capture') { throw 'APPROVAL_GODOT_INVOCATION_ORDER_MISMATCH' }
if ($Manifest.one_shot_authorization.consumption_point -ne 'AFTER_GODOT_IMPORT_AND_GDSCRIPT_PARSE_CHECK_BEFORE_CAPTURE' -or $Manifest.one_shot_authorization.preconsumption_preflight_retry_allowed -ne $true) { throw 'APPROVAL_AUTHORIZATION_CONSUMPTION_POLICY_MISMATCH' }

$PolicySha = (Get-FileHash -LiteralPath $PolicyPath -Algorithm SHA256).Hash.ToLowerInvariant()
$ManifestSha = (Get-FileHash -LiteralPath $ManifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
$TemplateSha = (Get-FileHash -LiteralPath $TemplatePath -Algorithm SHA256).Hash.ToLowerInvariant()
$ManifestTemplateSha = [string]$Manifest.authorization_template.sha256
if ($TemplateSha -ne $ManifestTemplateSha) { throw 'AUTHORIZATION_TEMPLATE_PIN_MISMATCH' }
if ([string]$Policy.execution_manifest_sha256 -ne $ManifestSha) { throw 'POLICY_EXECUTION_MANIFEST_PIN_MISMATCH' }

Write-Output ('SUCCESSOR_POLICY_SHA256=' + $PolicySha)
Write-Output ('EXECUTION_MANIFEST_SHA256=' + $ManifestSha)
Write-Output ('AUTHORIZATION_TEMPLATE_SHA256=' + $TemplateSha)
Write-Output 'SCOPE=6_LOOP_SELECTORS; 3990_SOURCE_PNG + 3990_COMPOSITED_PNG; GODOT<=3_IMPORT+PARSE_CHECK+CAPTURE; QIMAGE=3990; PNG_ONLY'
Write-Output 'EXCLUDED=MP4_DECODE; FFMPEG; FFPROBE; AUDIO; MUX; DISPATCH; BATCHID; SMOKE18; E6_ACCEPTANCE; RELEASE'

$PolicyApproval = Read-Host ('Type APPROVE_SUCCESSOR_POLICY_SHA256:' + $PolicySha)
if ($PolicyApproval -cne ('APPROVE_SUCCESSOR_POLICY_SHA256:' + $PolicySha)) {
    throw 'SUCCESSOR_POLICY_EXACT_HASH_APPROVAL_NOT_ENTERED'
}
$ManifestApproval = Read-Host ('Type APPROVE_EXECUTION_MANIFEST_SHA256:' + $ManifestSha)
if ($ManifestApproval -cne ('APPROVE_EXECUTION_MANIFEST_SHA256:' + $ManifestSha)) {
    throw 'EXECUTION_MANIFEST_EXACT_HASH_APPROVAL_NOT_ENTERED'
}
$OperatorIdentity = Read-Host 'Enter operator identity'
if ([string]::IsNullOrWhiteSpace($OperatorIdentity) -or $OperatorIdentity.Trim().ToUpperInvariant() -in @('REQUIRED', 'TBD', 'TODO')) {
    throw 'OPERATOR_IDENTITY_REQUIRED'
}
$FinalConsent = Read-Host ('Type final consent exactly: ' + [string]$Manifest.one_shot_authorization.final_consent)
if ($FinalConsent -cne [string]$Manifest.one_shot_authorization.final_consent) {
    throw 'FINAL_SCOPE_CONSENT_NOT_ENTERED'
}

$Now = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
$AuthorizationId = 'C11E_E6_LOOP_FULL_TIMEBASE_' + [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssZ')
$Record = [ordered]@{
    schema = 'C11E-E6-LOOP-FULL-TIMEBASE-EXECUTION-AUTHORIZATION-RECORD-V1'
    status = 'APPROVED_ONE_SHOT_TEST_ONLY'
    execution_authorized = $true
    authorization_id = $AuthorizationId
    scope_id = [string]$Manifest.scope_id
    operator_identity = $OperatorIdentity.Trim()
    approvals = [ordered]@{
        successor_policy = [ordered]@{
            status = 'APPROVED'
            path = $PolicyRel.Replace('\', '/')
            sha256 = $PolicySha
            approved_at_utc = $Now
        }
        exact_execution_manifest = [ordered]@{
            status = 'APPROVED'
            path = $ManifestRel.Replace('\', '/')
            sha256 = $ManifestSha
            approved_at_utc = $Now
        }
    }
    final_consent = $FinalConsent
    scope = $Template.scope
}
$Json = ConvertTo-Json -InputObject $Record -Depth 20
$Utf8 = New-Object System.Text.UTF8Encoding($false)
$RecordBytes = $Utf8.GetBytes($Json + "`n")
$RecordSha = [System.Security.Cryptography.SHA256]::Create()
try {
    $RecordHash = ([BitConverter]::ToString($RecordSha.ComputeHash($RecordBytes))).Replace('-', '').ToLowerInvariant()
}
finally {
    $RecordSha.Dispose()
}
$SidecarText = $RecordHash + '  authorization_record.json' + "`n"

$Parent = Split-Path -Parent $RecordPath
$ParentPath = $Parent
if (-not (Test-Path -LiteralPath $ParentPath -PathType Container)) {
    New-Item -ItemType Directory -Path $ParentPath -Force | Out-Null
}
if (Test-Path -LiteralPath $RecordPath) { throw 'AUTHORIZATION_RECORD_COLLISION_BEFORE_CREATE' }
if (Test-Path -LiteralPath $SidecarPath) { throw 'AUTHORIZATION_SIDECAR_COLLISION_BEFORE_CREATE' }

$RecordStream = [System.IO.File]::Open($RecordPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
try {
    $RecordStream.Write($RecordBytes, 0, $RecordBytes.Length)
    $RecordStream.Flush()
}
finally {
    $RecordStream.Dispose()
}
try {
    $SidecarStream = [System.IO.File]::Open($SidecarPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
    try {
        $SidecarBytes = $Utf8.GetBytes($SidecarText)
        $SidecarStream.Write($SidecarBytes, 0, $SidecarBytes.Length)
        $SidecarStream.Flush()
    }
    finally {
        $SidecarStream.Dispose()
    }
}
catch {
    Remove-Item -LiteralPath $RecordPath -Force -ErrorAction SilentlyContinue
    throw
}

Write-Output 'AUTHORIZATION_RECORD=CREATED_ONE_SHOT_TEST_ONLY'
Write-Output ('AUTHORIZATION_SHA256=' + $RecordHash)
Write-Output 'GODOT=NOT_RUN; QIMAGE=NOT_RUN; MEDIA=NOT_CREATED'
