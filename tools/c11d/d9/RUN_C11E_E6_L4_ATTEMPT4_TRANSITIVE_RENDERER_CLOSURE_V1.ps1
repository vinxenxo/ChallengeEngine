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
if ($errors.Count -gt 0) { Stop-Run 'ATTEMPT4_RUNNER_AST_PARSE_FAILED' }
$Root = (Resolve-Path -LiteralPath $ProjectRoot).Path
$Python = (Resolve-Path -LiteralPath $PythonExe).Path
$Godot = (Resolve-Path -LiteralPath $GodotExe).Path
$Adapter = Join-Path $Root 'tools\c11d\d9\c11e_e6_l4_attempt4_transitive_renderer_closure_v1\c11e_e6_l4_attempt4_adapter_v1.py'
$Policy = Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V3.json'
$Manifest = Join-Path $Root 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V3.json'
$ExpectedPolicySha = 'eb6af5552902169d94a26005a3d16e85cee5ebdf11124571fddb59dc3c49da87'
$ExpectedManifestSha = '5894c56a3a6048d28d6d31a01ec691abae36aec72e0aa8d3eac970d775805c97'
$ExpectedPython = '3.13.14'
$ExpectedPySide = '6.11.2'
function Get-Sha([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
if ((Get-Sha $Policy) -ne $ExpectedPolicySha) { Stop-Run 'POLICY_V3_SHA256_MISMATCH' }
if ((Get-Sha $Manifest) -ne $ExpectedManifestSha) { Stop-Run 'MANIFEST_V3_SHA256_MISMATCH' }
$PyVersion = (& $Python -c 'import sys; print(sys.version.split()[0])').Trim()
if ($LASTEXITCODE -ne 0 -or $PyVersion -ne $ExpectedPython) { Stop-Run ('PYTHON_VERSION_MISMATCH:'+$PyVersion) }
$PySideVersion = (& $Python -c 'import PySide6; print(PySide6.__version__)').Trim()
if ($LASTEXITCODE -ne 0 -or $PySideVersion -ne $ExpectedPySide) { Stop-Run ('PYSIDE6_VERSION_MISMATCH:'+$PySideVersion) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/ATTEMPT4_RUNNER'
Write-Host "RUNTIME_PREFLIGHT=PASS; PYTHON=$PyVersion; PYSIDE6=$PySideVersion"
Write-Host "POLICY_V3_SHA256=$ExpectedPolicySha"
Write-Host "MANIFEST_V3_SHA256=$ExpectedManifestSha"
Write-Host 'SCOPE=6_LOOP_FRAME_ZERO_CAPTURES+6_QIMAGE; IMPORT_HEADLESS; CAPTURE_WINDOWED_GL_COMPATIBILITY; AUDIO_DUMMY'
Write-Host 'SMOKE18=FALSE; FULL_DURATION=FALSE; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; DISPATCH=0; BATCH_ID=0'
$Ack = Read-Host 'Acknowledge Attempt 3 grey host-window observation and L02 missing preload failure; type ACKNOWLEDGE_ATTEMPT_3_GREY_WINDOW_AND_L02_SCRIPT_LOAD_FAILURE'
if ($Ack -cne 'ACKNOWLEDGE_ATTEMPT_3_GREY_WINDOW_AND_L02_SCRIPT_LOAD_FAILURE') { Stop-Run 'ATTEMPT3_ACKNOWLEDGEMENT_MISMATCH' }
$Operator = Read-Host 'Enter your actual operator identity'
if ([string]::IsNullOrWhiteSpace($Operator)) { Stop-Run 'OPERATOR_IDENTITY_REQUIRED' }
$PolicyApproval = Read-Host "To approve policy V3 type APPROVE_L4_SUCCESSOR_POLICY_V3_SHA256:$ExpectedPolicySha"
if ($PolicyApproval -cne "APPROVE_L4_SUCCESSOR_POLICY_V3_SHA256:$ExpectedPolicySha") { Stop-Run 'POLICY_V3_EXACT_HASH_APPROVAL_MISMATCH' }
$ManifestApproval = Read-Host "To approve manifest V3 type APPROVE_L4_EXECUTION_MANIFEST_V3_SHA256:$ExpectedManifestSha"
if ($ManifestApproval -cne "APPROVE_L4_EXECUTION_MANIFEST_V3_SHA256:$ExpectedManifestSha") { Stop-Run 'MANIFEST_V3_EXACT_HASH_APPROVAL_MISMATCH' }
$Consent = Read-Host 'Fresh consent; type AUTHORIZE_ATTEMPT_4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY'
if ($Consent -cne 'AUTHORIZE_ATTEMPT_4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY') { Stop-Run 'ATTEMPT4_FRESH_CONSENT_MISMATCH' }
Write-Host 'EXACT_POLICY_APPROVAL=RECORDED; EXACT_MANIFEST_APPROVAL=RECORDED; FRESH_SCOPE_CONSENT=RECORDED'
& $Python $Adapter --mode execute --project-root $Root --python-exe $Python --godot-exe $Godot --operator $Operator --policy-approval $PolicyApproval --manifest-approval $ManifestApproval --consent $Consent
$Exit = $LASTEXITCODE
if ($Exit -ne 0) { Stop-Run "ATTEMPT4_EXECUTION_FAILED: exit=$Exit; PRESERVE EVIDENCE; NO RETRY" }
Write-Host 'ATTEMPT4=PASS; SIX_SELECTORS=6/6; QIMAGE=6/6; HUMAN_VISUAL_REVIEW=PENDING; SMOKE18=FALSE'
