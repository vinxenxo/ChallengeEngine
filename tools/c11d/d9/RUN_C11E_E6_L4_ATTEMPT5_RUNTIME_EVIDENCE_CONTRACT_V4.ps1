[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$ProjectRoot,
 [Parameter(Mandatory=$true)][string]$PythonExe,
 [Parameter(Mandatory=$true)][string]$GodotExe
)
$ErrorActionPreference = 'Stop'
function Stop-Run([string]$Code) { throw $Code }
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { Stop-Run 'POWERSHELL_5_1_REQUIRED' }
$Self = $MyInvocation.MyCommand.Path
$tokens = $null; $errors = $null
[System.Management.Automation.Language.Parser]::ParseFile($Self,[ref]$tokens,[ref]$errors) | Out-Null
if ($errors.Count -gt 0) { Stop-Run 'ATTEMPT5_PIN_CORRECTION_RUNNER_AST_PARSE_FAILED' }
$Root = (Resolve-Path -LiteralPath $ProjectRoot).Path
$Python = (Resolve-Path -LiteralPath $PythonExe).Path
$Godot = (Resolve-Path -LiteralPath $GodotExe).Path
$Adapter = Join-Path $Root 'tools\c11d\d9\c11e_e6_l4_attempt5_runtime_evidence_contract_v4\c11e_e6_l4_attempt5_runtime_evidence_contract_v4.py'
$Policy = Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V4.json'
$Manifest = Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json'
$ExpectedPolicySha = '1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535'
$ExpectedManifestSha = '9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e'
$ExpectedPython = '3.13.14'
$ExpectedPySide = '6.11.2'
function Get-Sha([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
if ((Get-Sha $Policy) -ne $ExpectedPolicySha) { Stop-Run 'POLICY_V4_SHA256_MISMATCH' }
if ((Get-Sha $Manifest) -ne $ExpectedManifestSha) { Stop-Run 'MANIFEST_V4_SHA256_MISMATCH' }
$PyVersion = (& $Python -c 'import sys; print(sys.version.split()[0])').Trim()
if ($LASTEXITCODE -ne 0 -or $PyVersion -ne $ExpectedPython) { Stop-Run ('PYTHON_VERSION_MISMATCH:'+$PyVersion) }
$PySideVersion = (& $Python -c 'import PySide6; print(PySide6.__version__)').Trim()
if ($LASTEXITCODE -ne 0 -or $PySideVersion -ne $ExpectedPySide) { Stop-Run ('PYSIDE6_VERSION_MISMATCH:'+$PySideVersion) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/ATTEMPT5_RUNTIME_EVIDENCE_CONTRACT_V4_RUNNER'
Write-Host "RUNTIME_PREFLIGHT=PASS; PYTHON=$PyVersion; PYSIDE6=$PySideVersion"
Write-Host "POLICY_V4_SHA256=$ExpectedPolicySha"
Write-Host "MANIFEST_V4_SHA256=$ExpectedManifestSha"
Write-Host 'SCOPE=6_LOOP_FRAME_ZERO_CAPTURES+6_QIMAGE; IMPORT_HEADLESS; CAPTURE_WINDOWED_GL_COMPATIBILITY; AUDIO_DUMMY'
Write-Host 'SMOKE18=FALSE; FULL_DURATION=FALSE; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; DISPATCH=0; BATCH_ID=0'
$Ack = Read-Host 'Acknowledge Attempt 5 V3 adapter still raw-pinned mutable runtime logs and stopped before Godot; type ACKNOWLEDGE_ATTEMPT_5_V3_ADAPTER_RAW_RUNTIME_LOG_HASH_MISMATCH_NO_GODOT_LAUNCH'
if ($Ack -cne 'ACKNOWLEDGE_ATTEMPT_5_V3_ADAPTER_RAW_RUNTIME_LOG_HASH_MISMATCH_NO_GODOT_LAUNCH') { Stop-Run 'ATTEMPT5_EVIDENCE_CONTRACT_V4_ACKNOWLEDGEMENT_MISMATCH' }
$Operator = Read-Host 'Enter your actual operator identity'
if ([string]::IsNullOrWhiteSpace($Operator)) { Stop-Run 'OPERATOR_IDENTITY_REQUIRED' }
$PolicyApproval = Read-Host "To approve policy V4 type APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:$ExpectedPolicySha"
if ($PolicyApproval -cne "APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:$ExpectedPolicySha") { Stop-Run 'POLICY_V4_EXACT_HASH_APPROVAL_MISMATCH' }
$ManifestApproval = Read-Host "To approve manifest V4 type APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:$ExpectedManifestSha"
if ($ManifestApproval -cne "APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:$ExpectedManifestSha") { Stop-Run 'MANIFEST_V4_EXACT_HASH_APPROVAL_MISMATCH' }
$Consent = Read-Host 'Fresh consent; type AUTHORIZE_ATTEMPT_5_RUNTIME_EVIDENCE_CONTRACT_V4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY'
if ($Consent -cne 'AUTHORIZE_ATTEMPT_5_RUNTIME_EVIDENCE_CONTRACT_V4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY') { Stop-Run 'ATTEMPT5_RUNTIME_EVIDENCE_CONTRACT_V4_FRESH_CONSENT_MISMATCH' }
Write-Host 'EXACT_POLICY_APPROVAL=RECORDED; EXACT_MANIFEST_APPROVAL=RECORDED; FRESH_SCOPE_CONSENT=RECORDED'
& $Python $Adapter --mode execute --project-root $Root --python-exe $Python --godot-exe $Godot --operator $Operator --policy-approval $PolicyApproval --manifest-approval $ManifestApproval --consent $Consent
$Exit = $LASTEXITCODE
if ($Exit -ne 0) { Stop-Run "ATTEMPT5_RUNTIME_EVIDENCE_CONTRACT_V4_EXECUTION_FAILED: exit=$Exit; PRESERVE EVIDENCE; NO RETRY" }
Write-Host 'ATTEMPT5_RUNTIME_EVIDENCE_CONTRACT_V4=PASS; SIX_SELECTORS=6/6; QIMAGE=6/6; HUMAN_VISUAL_REVIEW=PENDING; SMOKE18=FALSE'
