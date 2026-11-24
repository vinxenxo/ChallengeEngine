#requires -Version 5.1
[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$PythonExe,
    [Parameter(Mandatory=$true)][string]$GodotExe,
    [ValidateSet('Prepare','Execute')][string]$Mode='Prepare'
)
Set-StrictMode -Version 2.0
$ErrorActionPreference='Stop'

function Stop-Run([string]$Code) { throw $Code }
function Get-Hash([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { Stop-Run ('FILE_MISSING:' + $Path) }
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Assert-Hash([string]$Path,[string]$Expected,[long]$Bytes,[string]$Label) {
    $item=Get-Item -LiteralPath $Path -Force
    if (($Bytes -ge 0) -and ($item.Length -ne $Bytes)) { Stop-Run ($Label+'_BYTES_MISMATCH:'+ $item.Length) }
    $actual=Get-Hash $Path
    if ($actual -cne $Expected) { Stop-Run ($Label+'_SHA256_MISMATCH:'+ $actual) }
    return $actual
}
function Assert-NoReparseChain([string]$Path) {
    $current=[IO.Path]::GetFullPath($Path)
    while ($current) {
        if (Test-Path -LiteralPath $current) {
            $item=Get-Item -LiteralPath $current -Force
            if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { Stop-Run ('REPARSE_POINT_FORBIDDEN:'+ $current) }
        }
        $parent=[IO.Path]::GetDirectoryName($current)
        if ([string]::IsNullOrEmpty($parent) -or $parent -ceq $current) { break }
        $current=$parent
    }
}
function ConvertTo-ProcessArgument([string]$Value) { return '"'+[string]$Value+'"' }
function Invoke-CapturedProcess([string]$FilePath,[string[]]$ArgumentList,[string]$StdoutPath,[string]$StderrPath,[string]$WorkingDirectory) {
    $startInfo=New-Object System.Diagnostics.ProcessStartInfo
    $startInfo.FileName=$FilePath
    $startInfo.Arguments=(($ArgumentList | ForEach-Object { ConvertTo-ProcessArgument ([string]$_) }) -join ' ')
    $startInfo.WorkingDirectory=$WorkingDirectory
    $startInfo.UseShellExecute=$false
    $startInfo.CreateNoWindow=$true
    $startInfo.RedirectStandardOutput=$true
    $startInfo.RedirectStandardError=$true
    $process=New-Object System.Diagnostics.Process
    $process.StartInfo=$startInfo
    try {
        if (-not $process.Start()) { throw 'PROCESS_START_RETURNED_FALSE' }
        $stdoutTask=$process.StandardOutput.ReadToEndAsync()
        $stderrTask=$process.StandardError.ReadToEndAsync()
        $process.WaitForExit()
        $stdoutText=$stdoutTask.GetAwaiter().GetResult()
        $stderrText=$stderrTask.GetAwaiter().GetResult()
        $encoding=[System.Text.UTF8Encoding]::new($false)
        [IO.File]::WriteAllText($StdoutPath,$stdoutText,$encoding)
        [IO.File]::WriteAllText($StderrPath,$stderrText,$encoding)
        return [pscustomobject]@{ExitCode=[int]$process.ExitCode;Stdout=$stdoutText;Stderr=$stderrText}
    }
    finally { $process.Dispose() }
}

$tokens=$null; $parseErrors=$null
[System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path,[ref]$tokens,[ref]$parseErrors) | Out-Null
if ($parseErrors.Count -ne 0) { Stop-Run ('POWERSHELL_5_1_AST_PARSE_FAIL:'+ (($parseErrors | ForEach-Object {$_.Message}) -join ';')) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/ATTEMPT3_RUNNER'
$ProjectRoot=[IO.Path]::GetFullPath($ProjectRoot); $PythonExe=[IO.Path]::GetFullPath($PythonExe); $GodotExe=[IO.Path]::GetFullPath($GodotExe)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { Stop-Run 'PROJECT_ROOT_MISSING' }
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { Stop-Run 'PYTHON_EXE_MISSING' }
Assert-NoReparseChain $ProjectRoot

$Rel=@{
 C11C='release/C11C_FREEZE_PACKAGE_MANIFEST.json'
 D48='definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'
 Executor='tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py'
 Prep='tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py'
 Capture='tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd'
 QImage='tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py'
 L3='artifacts/tests/c11e/e6_l3_loop_negative_controls_v1/E6L3NCV1_20261120T115843Z_14E0F410/C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json'
 OldAuth='definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json'
 Attempt2Auth='definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT2_V1.json'
 Policy='definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json'
 Manifest='definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json'
 Renderer='tools/prototypes/c11c_fractal_bloom_v1/FractalBloomRenderer.gd'
 OldAdapter='tools/c11d/d9/c11e_e6_l4_source_pin_repair_attempt2_v1.py'
 NewAdapter='tools/c11d/d9/c11e_e6_l4_attempt3_live_renderer_adapter_v1.py'
 NewAuth='definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT3_RENDERER_V1.json'
}
$Expected=@{
 C11C='e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'
 D48='0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07'
 Executor='4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249'
 Prep='91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889'
 Capture='a1e33d63da3a7e258bde90cf8184eb5dc4860b1126652e8c6c2392afb87fbaab'
 QImage='850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1'
 L3='da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52'
 OldAuth='57430133e4e6a4bbee2937c4b3cc046435d451cac4338239e02dcc408bc8e9fe'
 Attempt2Auth='f8c1f2e0932f38072a0fe09be035125cd5db5203e11cfd93d91a6e906b1769e7'
 Policy='947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867'
 Manifest='c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701'
 Renderer='78102f64829bda24ae56d50b5ad16a69b8674569b22133509e335649f08861f7'
 OldAdapter='78d9bfa6f7cbecd15c3b40c9463e02d0e532d25ed420c121b7f098a65fd03fc9'
}
$Bytes=@{C11C=796318;D48=12996;Executor=26967;Prep=40034;Capture=15789;QImage=6483;L3=-1;OldAuth=-1;Attempt2Auth=-1;Policy=-1;Manifest=-1;Renderer=3478;OldAdapter=22674}
foreach ($key in @('C11C','D48','Executor','Prep','Capture','QImage','L3','OldAuth','Attempt2Auth','Policy','Manifest','Renderer','OldAdapter')) {
    Assert-Hash (Join-Path $ProjectRoot $Rel[$key]) $Expected[$key] ([long]$Bytes[$key]) ('PIN_'+$key) | Out-Null
}
if (Test-Path -LiteralPath (Join-Path $ProjectRoot $Rel.NewAuth)) { Stop-Run 'ATTEMPT3_AUTHORIZATION_ALREADY_EXISTS_NO_RETRY' }
Write-Host 'ATTEMPT2_PREDECESSOR_AND_EXECUTION_SOURCE_PINS=PASS/13_OF_13'

# Verify the exact successful Attempt 2 preparation artifacts instead of rerunning accepted tests.
$PrepRoot=Join-Path $ProjectRoot 'artifacts/tests/c11e/e6_l4_loop_six_selector_capture_preparation_v1/E6L4SIXPREP_20261123T202155Z_4CC6766A'
$PrepReport=Join-Path $PrepRoot 'L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json'
$PrepReceipt=Join-Path $PrepRoot 'C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json'
Assert-Hash $PrepReport 'bece95c6e12ebb3f482d58dda6d3c52c82b0c88f64e1554702db3c11a1062958' -1 'ATTEMPT2_PREPARATION_REPORT' | Out-Null
Assert-Hash $PrepReceipt '4de40f95a0eaa98a23ed5f64da10997a83086031f78f91f7102540fd077c9c5e' -1 'ATTEMPT2_PREPARATION_RECEIPT' | Out-Null
$prepObj=Get-Content -LiteralPath $PrepReport -Raw -Encoding UTF8 | ConvertFrom-Json
$receiptObj=Get-Content -LiteralPath $PrepReceipt -Raw -Encoding UTF8 | ConvertFrom-Json
if ($prepObj.status -cne 'PASS_SIX_SELECTOR_CAPTURE_SOURCE_CLOSURE_PREPARED_NOT_EXECUTION_AUTHORIZED' -or $prepObj.checks_passed -ne 17 -or $prepObj.checks_failed -ne 0 -or $receiptObj.execution_authorized -ne $false -or $receiptObj.godot_invocations -ne 0 -or $receiptObj.qimage_compositions -ne 0) { Stop-Run 'ATTEMPT2_PREPARATION_EVIDENCE_SEMANTIC_MISMATCH' }
Write-Host 'ATTEMPT2_PREPARATION_EVIDENCE=PASS/17_OF_17; REUSED_NOT_RERUN'

$attempt2=Get-Content -LiteralPath (Join-Path $ProjectRoot $Rel.Attempt2Auth) -Raw -Encoding UTF8 | ConvertFrom-Json
if ($attempt2.schema -cne 'C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1' -or $attempt2.execution_authorized -ne $true -or $attempt2.attempt -ne 2 -or $attempt2.supersedes_authorization_record_sha256 -cne $Expected.OldAuth -or [string]::IsNullOrWhiteSpace([string]$attempt2.operator_identity)) { Stop-Run 'ATTEMPT2_AUTHORIZATION_CONTENT_INVALID' }
if ($attempt2.approvals.successor_policy.status -cne 'APPROVED' -or $attempt2.approvals.successor_policy.sha256 -cne $Expected.Policy -or $attempt2.approvals.exact_execution_manifest.status -cne 'APPROVED' -or $attempt2.approvals.exact_execution_manifest.sha256 -cne $Expected.Manifest) { Stop-Run 'ATTEMPT2_EXACT_HASH_APPROVALS_INVALID' }

$runtimeOut=Join-Path ([IO.Path]::GetTempPath()) ('c11eatt3rt_'+[Guid]::NewGuid().ToString('N')+'.stdout.txt')
$runtimeErr=$runtimeOut+'.stderr.txt'
try {
 $runtime=Invoke-CapturedProcess -FilePath $PythonExe -ArgumentList @('-B','-c',"import sys,PySide6; print('PYTHON='+sys.version.split()[0]); print('PYSIDE6='+PySide6.__version__)") -StdoutPath $runtimeOut -StderrPath $runtimeErr -WorkingDirectory $ProjectRoot
 $lines=@($runtime.Stdout -split "`r?`n" | Where-Object {$_ -ne ''})
 if ($runtime.ExitCode -ne 0 -or $lines.Count -ne 2 -or $lines[0] -cne 'PYTHON=3.13.14' -or $lines[1] -cne 'PYSIDE6=6.11.2') { Stop-Run ('RUNTIME_PREFLIGHT_FAILED:'+ $runtime.ExitCode+':'+($lines -join '|')+':'+$runtime.Stderr) }
}
finally { Remove-Item -LiteralPath $runtimeOut -Force -ErrorAction SilentlyContinue; Remove-Item -LiteralPath $runtimeErr -Force -ErrorAction SilentlyContinue }
Write-Host 'RUNTIME_PREFLIGHT=PASS; PYTHON=3.13.14; PYSIDE6=6.11.2'
$godotItem=Get-Item -LiteralPath $GodotExe -Force
if ($godotItem.Length -ne 179589128 -or (Get-Hash $GodotExe) -cne '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d') { Stop-Run 'GODOT_EXECUTABLE_PIN_MISMATCH' }
if ($GodotExe.StartsWith($ProjectRoot,[StringComparison]::OrdinalIgnoreCase)) { Stop-Run 'GODOT_MUST_BE_OUTSIDE_ACTIVE_CHECKOUT' }
Write-Host 'GODOT_PIN_PREFLIGHT=PASS; VERSION_PROBE_WILL_OCCUR_IN_APPROVED_IMPORT_PROCESS'

if ($Mode -eq 'Prepare') {
 Write-Host 'MODE=PREPARE_ONLY; SOURCE_AND_ATTEMPT2_EVIDENCE_REUSED; NO_GODOT; NO_QIMAGE; NO_AUTHORIZATION'
 exit 0
}

Write-Host ''
Write-Host '=== ATTEMPT 3: HEADLESS CAPTURE MODE CORRECTION ==='
Write-Host 'Import remains headless. Capture uses Windows DisplayServer + GL Compatibility + Dummy audio.'
Write-Host 'Scope remains six Loop frame-zero captures and six QImage compositions; not Smoke18.'
$ack=Read-Host 'Acknowledge the Attempt 2 headless capture timeout; type ACKNOWLEDGE_ATTEMPT_2_GODOT_CAPTURE_TIMED_OUT_IN_HEADLESS_MODE_PARTIAL_EVIDENCE_PRESERVED'
if ($ack -cne 'ACKNOWLEDGE_ATTEMPT_2_GODOT_CAPTURE_TIMED_OUT_IN_HEADLESS_MODE_PARTIAL_EVIDENCE_PRESERVED') { Stop-Run 'ATTEMPT2_FAILURE_ACK_MISMATCH_NO_AUTHORIZATION' }
$operatorIdentity=Read-Host 'Enter your actual operator identity'
if ([string]::IsNullOrWhiteSpace($operatorIdentity)) { Stop-Run 'OPERATOR_IDENTITY_REQUIRED' }
$consent=Read-Host 'Fresh consent; type AUTHORIZE_ATTEMPT_3_L4_FRAME_ZERO_WINDOWED_RENDERER_ONLY'
if ($consent -cne 'AUTHORIZE_ATTEMPT_3_L4_FRAME_ZERO_WINDOWED_RENDERER_ONLY') { Stop-Run 'ATTEMPT3_CONSENT_MISMATCH_NO_AUTHORIZATION' }

# Rehash all source inputs immediately before the one-shot authorization write.
foreach ($key in @('C11C','D48','Executor','Prep','Capture','QImage','L3','OldAuth','Attempt2Auth','Policy','Manifest','Renderer','OldAdapter')) {
 Assert-Hash (Join-Path $ProjectRoot $Rel[$key]) $Expected[$key] ([long]$Bytes[$key]) ('FINAL_'+$key) | Out-Null
}
if (Test-Path -LiteralPath (Join-Path $ProjectRoot $Rel.NewAuth)) { Stop-Run 'ATTEMPT3_AUTHORIZATION_ALREADY_EXISTS_NO_RETRY' }

$RunId='L4ATT3LIVE_'+[Guid]::NewGuid().ToString('N').Substring(0,8).ToUpperInvariant()
$EvidenceRoot=Join-Path $ProjectRoot ('artifacts/tests/c11e/e6_l4_attempt3_live_renderer_v1/'+$RunId)
if ($EvidenceRoot.Length -gt 225 -or (Test-Path -LiteralPath $EvidenceRoot)) { Stop-Run 'ATTEMPT3_EVIDENCE_ROOT_INVALID_OR_COLLISION' }
$evidenceParent=Split-Path -Parent $EvidenceRoot
if (-not (Test-Path -LiteralPath $evidenceParent -PathType Container)) { New-Item -ItemType Directory -Path $evidenceParent -ErrorAction Stop | Out-Null }
Assert-NoReparseChain $evidenceParent
New-Item -ItemType Directory -Path $EvidenceRoot -ErrorAction Stop | Out-Null

$scope=[ordered]@{selector_ids=@('E6-L-01','E6-L-02','E6-L-03','E6-L-04','E6-L-05','E6-L-06');frame_index=0;godot_processes_max=2;qimage_compositions=6;historical_mp4_decode=$false;color_transform=$false;ffmpeg=$false;ffprobe=$false;audio=$false;mux=$false;dispatch=$false;batch_id=$false;production_renderer=$false;smoke18=$false;e6_acceptance=$false;release_authority='NONE'}
$newRecord=[ordered]@{
 schema='C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1';schema_version='1.0';scope_id='E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX';execution_authorized=$true
 operator_identity=$operatorIdentity.Trim();approvals=$attempt2.approvals;scope=$scope;attempt=3
 supersedes_authorization_record_sha256=$Expected.Attempt2Auth;executor_source_sha256=$Expected.Executor;preparation_source_sha256=$Expected.Prep
 compatibility_adapter_sha256=(Get-Hash (Join-Path $ProjectRoot $Rel.NewAdapter));operator_review_acknowledged=$true
 operator_review_acknowledgement='ACKNOWLEDGE_ATTEMPT_2_GODOT_CAPTURE_TIMED_OUT_IN_HEADLESS_MODE_PARTIAL_EVIDENCE_PRESERVED'
 operator_review_acknowledged_utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ss.fffffffZ')
 operator_attempt3_consent='AUTHORIZE_ATTEMPT_3_L4_FRAME_ZERO_WINDOWED_RENDERER_ONLY'
 godot_executable=[ordered]@{path=$GodotExe;bytes=179589128;sha256='8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d'}
 capture_renderer=[ordered]@{display_driver='windows';rendering_method='gl_compatibility';audio_driver='Dummy';headless=$false;host_window='320x240';capture_viewport='720x1280'}
 attempt2_failure='GODOT_CAPTURE_TIMEOUT_AFTER_180S';attempt2_authorization_sha256=$Expected.Attempt2Auth
 smoke18=$false;e6_accepted=0;release_authority='NONE'
}
$authPath=Join-Path $ProjectRoot $Rel.NewAuth
$authBytes=([System.Text.UTF8Encoding]::new($false)).GetBytes((ConvertTo-Json -InputObject $newRecord -Depth 20)+"`n")
$stream=[IO.File]::Open($authPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try {$stream.Write($authBytes,0,$authBytes.Length);$stream.Flush($true)} finally {$stream.Dispose()}
$authSha=Get-Hash $authPath
Write-Host ('ATTEMPT3_AUTHORIZATION_CREATED='+$Rel.NewAuth)
Write-Host ('ATTEMPT3_AUTHORIZATION_SHA256='+$authSha)

$Adapter=Join-Path $ProjectRoot $Rel.NewAdapter
$ExecOut=Join-Path $EvidenceRoot 'adapter.stdout.txt'; $ExecErr=Join-Path $EvidenceRoot 'adapter.stderr.txt'
$result=Invoke-CapturedProcess -FilePath $PythonExe -ArgumentList @('-B',$Adapter,'--project-root',$ProjectRoot,'--mode','execute','--godot-exe',$GodotExe) -StdoutPath $ExecOut -StderrPath $ExecErr -WorkingDirectory $ProjectRoot
if ($result.Stdout) { Write-Host $result.Stdout.TrimEnd() }
if ($result.Stderr) { [Console]::Error.WriteLine($result.Stderr.TrimEnd()) }
if ($result.ExitCode -ne 0 -or $result.Stdout -notmatch '(?m)^L4_EXECUTION_RECEIPT=PASS; SELECTORS=6/6; GODOT=2; QIMAGE=6; SMOKE18=FALSE') {
 Write-Host ('ATTEMPT3=BLOCKED; EXIT='+$result.ExitCode+'; EVIDENCE_ROOT='+$EvidenceRoot)
 Write-Host 'PRESERVE_AUTHORIZATION_AND_PARTIAL_EVIDENCE=TRUE; NO_RETRY=TRUE'
 exit 3
}
Write-Host 'L4_ATTEMPT3_EXECUTION_RECEIPT=PASS; SELECTORS=6/6; GODOT=2; QIMAGE=6; SMOKE18=FALSE'
Write-Host 'HUMAN_VISUAL_REVIEW=REQUIRED; REVIEW_ALL_12_PNGS'
Write-Host ('EVIDENCE_ROOT='+$EvidenceRoot)
Write-Host 'E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE'
exit 0
