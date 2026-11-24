[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$ProjectRoot,
 [Parameter(Mandatory=$true)][string]$PythonExe,
 [Parameter(Mandatory=$true)][string]$GodotExe
)
$ErrorActionPreference = 'Stop'
function Stop-Run([string]$Code) { throw $Code }
function Get-Sha([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Read-Token([string]$Prompt) { (Read-Host $Prompt).Trim() }
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { Stop-Run 'POWERSHELL_5_1_REQUIRED' }
$Self = $MyInvocation.MyCommand.Path
$tokens=$null; $parseErrors=$null
[System.Management.Automation.Language.Parser]::ParseFile($Self,[ref]$tokens,[ref]$parseErrors) | Out-Null
if ($parseErrors.Count -gt 0) { Stop-Run 'ATTEMPT5_EXECUTION_LAUNCH_V5_RUNNER_AST_PARSE_FAILED' }
$Root=(Resolve-Path -LiteralPath $ProjectRoot).Path
$Python=(Resolve-Path -LiteralPath $PythonExe).Path
$Godot=(Resolve-Path -LiteralPath $GodotExe).Path
$Adapter=Join-Path $Root 'tools\c11d\d9\c11e_e6_l4_attempt5_execution_launch_v5\c11e_e6_l4_attempt5_execution_launch_v5.py'
$ExpectedAdapterSha='347cf71303e178ec40af0762c4dcabd28aa51ca5e4e0b49380c135c00bd8ae5a'
$ExpectedAdapterBytes=39216
$Policy=Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V4.json'
$Manifest=Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json'
$ExpectedPolicySha='1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535'
$ExpectedManifestSha='9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e'
$GodotSha='8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d'
$GodotBytes=[int64]179589128
$Auth=Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EXECUTION_LAUNCH_V5.json'
$V4Auth=Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EVIDENCE_CONTRACT_V4.json'
if (!(Test-Path -LiteralPath $Adapter -PathType Leaf)) { Stop-Run 'ATTEMPT5_V5_ADAPTER_MISSING' }
if ((Get-Item -LiteralPath $Adapter).Length -ne $ExpectedAdapterBytes -or (Get-Sha $Adapter) -ne $ExpectedAdapterSha) { Stop-Run 'ATTEMPT5_V5_ADAPTER_PIN_MISMATCH' }
if ((Get-Sha $Policy) -ne $ExpectedPolicySha) { Stop-Run 'POLICY_V4_SHA256_MISMATCH' }
if ((Get-Sha $Manifest) -ne $ExpectedManifestSha) { Stop-Run 'MANIFEST_V4_SHA256_MISMATCH' }
if ((Get-Item -LiteralPath $Godot).Length -ne $GodotBytes -or (Get-Sha $Godot) -ne $GodotSha) { Stop-Run 'GODOT_BINARY_PIN_MISMATCH' }
$RootPrefix=$Root.TrimEnd('\')+'\'
if ($Godot.StartsWith($RootPrefix,[StringComparison]::OrdinalIgnoreCase)) { Stop-Run 'GODOT_MUST_BE_OUTSIDE_CHECKOUT' }
if (Test-Path -LiteralPath $Auth) { Stop-Run 'ATTEMPT5_V5_AUTH_RECORD_ALREADY_EXISTS_NO_OVERWRITE' }
if (Test-Path -LiteralPath $V4Auth) { Stop-Run 'ATTEMPT5_V4_AUTH_RECORD_EXISTS_REVIEW_BEFORE_V5' }
$PyVersion=(& $Python -c 'import sys; print(sys.version.split()[0])').Trim()
if ($LASTEXITCODE -ne 0 -or $PyVersion -ne '3.13.14') { Stop-Run ('PYTHON_VERSION_MISMATCH:'+ $PyVersion) }
$PySide=(& $Python -c 'import PySide6; print(PySide6.__version__)').Trim()
if ($LASTEXITCODE -ne 0 -or $PySide -ne '6.11.2') { Stop-Run ('PYSIDE6_VERSION_MISMATCH:'+ $PySide) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/ATTEMPT5_EXECUTION_LAUNCH_V5_RUNNER'
Write-Host "RUNTIME_PREFLIGHT=PASS; PYTHON=$PyVersion; PYSIDE6=$PySide"
Write-Host "ADAPTER_V5_PIN=PASS; SHA256=$ExpectedAdapterSha; BYTES=$ExpectedAdapterBytes"
Write-Host "POLICY_V4_SHA256=$ExpectedPolicySha"
Write-Host "MANIFEST_V4_SHA256=$ExpectedManifestSha"
Write-Host 'SCOPE=6_LOOP_FRAME_ZERO_CAPTURES+6_QIMAGE; IMPORT_HEADLESS; CAPTURE_WINDOWED_GL_COMPATIBILITY; AUDIO_DUMMY'
Write-Host 'SMOKE18=FALSE; FULL_DURATION=FALSE; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; DISPATCH=0; BATCH_ID=0'
Write-Host 'READ_ONLY_EVIDENCE_PREFLIGHT=START; GODOT=0; AUTHORIZATION=0'
& $Python -B $Adapter --mode audit-evidence --project-root $Root
$AuditExit=$LASTEXITCODE
if ($AuditExit -ne 0) { Stop-Run "ATTEMPT5_V5_READ_ONLY_EVIDENCE_AUDIT_FAILED: exit=$AuditExit; NO_AUTHORIZATION; NO_GODOT" }
Write-Host 'READ_ONLY_EVIDENCE_PREFLIGHT=PASS; PREPARATION_17_OF_17_REUSED_NOT_RERUN'
$Ack=Read-Token 'Acknowledge V4 installer repair corrected the bad V3 predecessor runner pin; no Attempt 5 Godot launch occurred. Type ACKNOWLEDGE_ATTEMPT5_V4_REPAIR_FOUND_AND_FIXED_V3_PREDECESSOR_RUNNER_PIN_MISMATCH_NO_GODOT_LAUNCH_OCCURRED'
if ($Ack -cne 'ACKNOWLEDGE_ATTEMPT5_V4_REPAIR_FOUND_AND_FIXED_V3_PREDECESSOR_RUNNER_PIN_MISMATCH_NO_GODOT_LAUNCH_OCCURRED') { Stop-Run 'ATTEMPT5_V5_ACKNOWLEDGEMENT_MISMATCH' }
$Operator=Read-Token 'Enter your actual operator identity'
if ([string]::IsNullOrWhiteSpace($Operator)) { Stop-Run 'OPERATOR_IDENTITY_REQUIRED' }
$PolicyApproval=Read-Token "Approve policy V4; type APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:$ExpectedPolicySha"
if ($PolicyApproval -cne "APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:$ExpectedPolicySha") { Stop-Run 'POLICY_V4_EXACT_HASH_APPROVAL_MISMATCH' }
$ManifestApproval=Read-Token "Approve manifest V4; type APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:$ExpectedManifestSha"
if ($ManifestApproval -cne "APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:$ExpectedManifestSha") { Stop-Run 'MANIFEST_V4_EXACT_HASH_APPROVAL_MISMATCH' }
$Consent=Read-Token 'Fresh consent; type AUTHORIZE_ATTEMPT5_EXECUTION_LAUNCH_V5_L4_SIX_LOOP_FRAME_ZERO_QIMAGE_ONLY'
if ($Consent -cne 'AUTHORIZE_ATTEMPT5_EXECUTION_LAUNCH_V5_L4_SIX_LOOP_FRAME_ZERO_QIMAGE_ONLY') { Stop-Run 'ATTEMPT5_EXECUTION_LAUNCH_V5_FRESH_CONSENT_MISMATCH' }
Write-Host 'EXACT_POLICY_APPROVAL=RECORDED; EXACT_MANIFEST_APPROVAL=RECORDED; FRESH_SCOPE_CONSENT=RECORDED'
Write-Host 'ATTEMPT5_V5_ADAPTER=PINNED_EVIDENCE_CONTRACT_V4_ENGINE_WITH_V5_AUTH_BOUNDARY'
& $Python -B $Adapter --mode execute --project-root $Root --python-exe $Python --godot-exe $Godot --operator $Operator --policy-approval $PolicyApproval --manifest-approval $ManifestApproval --consent $Consent
$RunExit=$LASTEXITCODE
if ($RunExit -ne 0) { Stop-Run "ATTEMPT5_EXECUTION_LAUNCH_V5_FAILED: exit=$RunExit; PRESERVE AUTHORIZATION AND EVIDENCE; NO RETRY" }
Write-Host 'ATTEMPT5_EXECUTION_LAUNCH_V5=PASS; SIX_SELECTORS=6/6; QIMAGE=6/6; HUMAN_VISUAL_REVIEW=PENDING; SMOKE18=FALSE'
