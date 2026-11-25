[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$ProjectRoot,
 [Parameter(Mandatory=$true)][string]$PythonExe
)
$ErrorActionPreference='Stop'
function Stop-Run([string]$Code) { throw $Code }
function Get-Sha([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Read-Token([string]$Prompt) { (Read-Host $Prompt).Trim() }
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { Stop-Run 'POWERSHELL_5_1_REQUIRED' }
$Self=$MyInvocation.MyCommand.Path; $t=$null; $e=$null
[System.Management.Automation.Language.Parser]::ParseFile($Self,[ref]$t,[ref]$e) | Out-Null
if ($e.Count -gt 0) { Stop-Run 'ATTEMPT5_QIMAGE_RECOVERY_V6_RUNNER_AST_PARSE_FAILED' }
$Root=(Resolve-Path -LiteralPath $ProjectRoot).Path
$Python=(Resolve-Path -LiteralPath $PythonExe).Path
$Adapter=Join-Path $Root 'tools\c11d\d9\c11e_e6_l4_attempt5_qimage_recovery_v6\c11e_e6_l4_attempt5_qimage_recovery_v6.py'
$ExpectedAdapterSha='a4734d9f6d9dc1cbb947db9e1bea926e3928f37827a80c7f28dfb1fb70f09a6b'; $ExpectedAdapterBytes=28615
$Policy=Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V4.json'
$Manifest=Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json'
$PolicySha='1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535'; $ManifestSha='9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e'
$Auth=Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_QIMAGE_RECOVERY_V6.json'
if (!(Test-Path -LiteralPath $Adapter -PathType Leaf)) { Stop-Run 'ATTEMPT5_QIMAGE_RECOVERY_V6_ADAPTER_MISSING' }
if ((Get-Item -LiteralPath $Adapter).Length -ne $ExpectedAdapterBytes -or (Get-Sha $Adapter) -ne $ExpectedAdapterSha) { Stop-Run 'ATTEMPT5_QIMAGE_RECOVERY_V6_ADAPTER_PIN_MISMATCH' }
if ((Get-Sha $Policy) -ne $PolicySha -or (Get-Sha $Manifest) -ne $ManifestSha) { Stop-Run 'POLICY_OR_MANIFEST_V4_PIN_MISMATCH' }
if (Test-Path -LiteralPath $Auth) { Stop-Run 'ATTEMPT5_QIMAGE_RECOVERY_V6_AUTH_ALREADY_EXISTS_NO_OVERWRITE' }
$PyVersion=(& $Python -B -c 'import sys;print(sys.version.split()[0])').Trim()
if ($LASTEXITCODE -ne 0 -or $PyVersion -ne '3.13.14') { Stop-Run ('PYTHON_VERSION_MISMATCH:'+ $PyVersion) }
$PySide=(& $Python -B -c 'import PySide6;print(PySide6.__version__)').Trim()
if ($LASTEXITCODE -ne 0 -or $PySide -ne '6.11.2') { Stop-Run ('PYSIDE6_VERSION_MISMATCH:'+ $PySide) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/ATTEMPT5_QIMAGE_RECOVERY_V6_RUNNER'
Write-Host "RUNTIME_PREFLIGHT=PASS; PYTHON=$PyVersion; PYSIDE6=$PySide"
Write-Host "ADAPTER_V6_PIN=PASS; SHA256=$ExpectedAdapterSha; BYTES=$ExpectedAdapterBytes"
Write-Host 'EXECUTION_SCOPE=QIMAGE_ONLY_REUSE_EXISTING_SIX_SUBVIEWPORT_FRAMES; GODOT=0'
Write-Host 'READ_ONLY_SOURCE_CAPTURE_AUDIT=START; GODOT=0; QIMAGE_COMPOSITIONS=0; AUTHORIZATION=0'
& $Python -B $Adapter --mode audit-capture --project-root $Root
$AuditExit=$LASTEXITCODE
if ($AuditExit -ne 0) { Stop-Run "V5_SOURCE_CAPTURE_AUDIT_FAILED: exit=$AuditExit; NO_AUTHORIZATION; NO_GODOT" }
Write-Host 'READ_ONLY_SOURCE_CAPTURE_AUDIT=PASS/6_OF_6; PREVIOUS_CAPTURE_REUSED'
$Ack=Read-Token 'Acknowledge V5 completed six SubViewport captures; QImage signature guard then rejected composition. Type ACKNOWLEDGE_ATTEMPT_5_V5_QIMAGE_SIGNATURE_GUARD_REJECTED_AFTER_SIX_SUBVIEWPORT_FRAMES_CAPTURED'
if ($Ack -cne 'ACKNOWLEDGE_ATTEMPT_5_V5_QIMAGE_SIGNATURE_GUARD_REJECTED_AFTER_SIX_SUBVIEWPORT_FRAMES_CAPTURED') { Stop-Run 'ATTEMPT5_QIMAGE_RECOVERY_V6_ACK_MISMATCH' }
$Operator=Read-Token 'Enter your actual operator identity'
if ([string]::IsNullOrWhiteSpace($Operator)) { Stop-Run 'OPERATOR_IDENTITY_REQUIRED' }
$PolicyApproval=Read-Token "Approve policy V4; type APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:$PolicySha"
if ($PolicyApproval -cne "APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:$PolicySha") { Stop-Run 'POLICY_V4_EXACT_HASH_APPROVAL_MISMATCH' }
$ManifestApproval=Read-Token "Approve manifest V4; type APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:$ManifestSha"
if ($ManifestApproval -cne "APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:$ManifestSha") { Stop-Run 'MANIFEST_V4_EXACT_HASH_APPROVAL_MISMATCH' }
$Consent=Read-Token 'Fresh consent; type AUTHORIZE_ATTEMPT5_QIMAGE_RECOVERY_V6_SIX_QIMAGE_ONLY_REUSE_EXISTING_SIX_SUBVIEWPORT_FRAMES'
if ($Consent -cne 'AUTHORIZE_ATTEMPT5_QIMAGE_RECOVERY_V6_SIX_QIMAGE_ONLY_REUSE_EXISTING_SIX_SUBVIEWPORT_FRAMES') { Stop-Run 'ATTEMPT5_QIMAGE_RECOVERY_V6_CONSENT_MISMATCH' }
Write-Host 'EXACT_POLICY_APPROVAL=RECORDED; EXACT_MANIFEST_APPROVAL=RECORDED; FRESH_QIMAGE_ONLY_CONSENT=RECORDED'
& $Python -B $Adapter --mode execute --project-root $Root --operator $Operator --policy-approval $PolicyApproval --manifest-approval $ManifestApproval --consent $Consent
$Exit=$LASTEXITCODE
if ($Exit -ne 0) { Stop-Run "ATTEMPT5_QIMAGE_RECOVERY_V6_FAILED: exit=$Exit; PRESERVE EVIDENCE; NO RETRY" }
Write-Host 'ATTEMPT5_QIMAGE_RECOVERY_V6=PASS; SOURCE_FRAMES=6/6; QIMAGE=6/6; GODOT=0; HUMAN_VISUAL_REVIEW=PENDING; SMOKE18=FALSE'
