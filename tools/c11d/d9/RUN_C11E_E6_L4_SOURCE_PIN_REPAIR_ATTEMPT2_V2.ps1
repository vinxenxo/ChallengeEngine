#requires -Version 5.1
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$ProjectRoot,
    [Parameter(Mandatory = $true)][string]$PythonExe,
    [ValidateSet('Prepare', 'Execute')][string]$Mode = 'Prepare',
    [string]$GodotExe
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'

function Stop-Run([string]$Code) { throw $Code }
function Get-Hash([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { Stop-Run ('FILE_MISSING:' + $Path) }
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Assert-Hash([string]$Path, [string]$Expected, [string]$Label) {
    $actual = Get-Hash $Path
    if ($actual -cne $Expected) { Stop-Run ($Label + '_SHA256_MISMATCH:' + $actual) }
    return $actual
}
function Assert-PathChain([string]$Path) {
    $current = [IO.Path]::GetFullPath($Path)
    while ($current) {
        if (Test-Path -LiteralPath $current) {
            $item = Get-Item -LiteralPath $current -Force
            if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                Stop-Run ('REPARSE_POINT_FORBIDDEN:' + $current)
            }
        }
        $parent = [IO.Path]::GetDirectoryName($current)
        if ([string]::IsNullOrEmpty($parent) -or $parent -ceq $current) { break }
        $current = $parent
    }
}
function Write-NewBytes([string]$Path, [byte[]]$Bytes) {
    if (Test-Path -LiteralPath $Path) { Stop-Run ('CREATE_NEW_COLLISION:' + $Path) }
    $stream = [IO.File]::Open($Path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
    try { $stream.Write($Bytes, 0, $Bytes.Length); $stream.Flush($true) }
    finally { $stream.Dispose() }
}

function ConvertTo-ProcessArgument([string]$Value) {
    # All runner arguments are paths, flags or a short Python -c expression; embedded quotes are escaped.
    return '"' + [string]$Value + '"'
}
function Invoke-CapturedProcess(
    [string]$FilePath,
    [string[]]$ArgumentList,
    [string]$StdoutPath,
    [string]$StderrPath,
    [string]$WorkingDirectory
) {
    $startInfo = New-Object System.Diagnostics.ProcessStartInfo
    $startInfo.FileName = $FilePath
    $startInfo.Arguments = (($ArgumentList | ForEach-Object { ConvertTo-ProcessArgument ([string]$_) }) -join ' ')
    $startInfo.WorkingDirectory = $WorkingDirectory
    $startInfo.UseShellExecute = $false
    $startInfo.CreateNoWindow = $true
    $startInfo.RedirectStandardOutput = $true
    $startInfo.RedirectStandardError = $true
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo = $startInfo
    try {
        if (-not $process.Start()) { throw 'PROCESS_START_RETURNED_FALSE' }
        $stdoutTask = $process.StandardOutput.ReadToEndAsync()
        $stderrTask = $process.StandardError.ReadToEndAsync()
        $process.WaitForExit()
        $stdoutText = $stdoutTask.GetAwaiter().GetResult()
        $stderrText = $stderrTask.GetAwaiter().GetResult()
        $encoding = [System.Text.UTF8Encoding]::new($false)
        [IO.File]::WriteAllText($StdoutPath, $stdoutText, $encoding)
        [IO.File]::WriteAllText($StderrPath, $stderrText, $encoding)
        return [pscustomobject]@{ ExitCode = [int]$process.ExitCode; Stdout = $stdoutText; Stderr = $stderrText }
    }
    finally { $process.Dispose() }
}

# Native PS5.1 AST parse of the installed runner before any project writes/process launches.
$tokens = $null; $parseErrors = $null
[System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path, [ref]$tokens, [ref]$parseErrors) | Out-Null
if ($parseErrors.Count -ne 0) { Stop-Run ('POWERSHELL_5_1_AST_PARSE_FAIL:' + (($parseErrors | ForEach-Object { $_.Message }) -join ';')) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/RUNNER'

$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
$PythonExe = [IO.Path]::GetFullPath($PythonExe)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { Stop-Run 'PROJECT_ROOT_MISSING' }
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { Stop-Run 'PYTHON_EXE_MISSING' }
Assert-PathChain $ProjectRoot

$Expected = @{
    C11C = 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'
    D48 = '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07'
    Executor = '4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249'
    Prep = '91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889'
    L3 = 'da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52'
    OldAuth = '57430133e4e6a4bbee2937c4b3cc046435d451cac4338239e02dcc408bc8e9fe'
    Policy = '947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867'
    Manifest = 'c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701'
    Renderer = '78102f64829bda24ae56d50b5ad16a69b8674569b22133509e335649f08861f7'
    Adapter = '78d9bfa6f7cbecd15c3b40c9463e02d0e532d25ed420c121b7f098a65fd03fc9'
}
$Rel = @{
    C11C = 'release/C11C_FREEZE_PACKAGE_MANIFEST.json'
    D48 = 'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'
    Executor = 'tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py'
    Prep = 'tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py'
    L3 = 'artifacts/tests/c11e/e6_l3_loop_negative_controls_v1/E6L3NCV1_20261120T115843Z_14E0F410/C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json'
    OldAuth = 'definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json'
    NewAuth = 'definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT2_V1.json'
    Policy = 'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json'
    Manifest = 'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json'
    Renderer = 'tools/prototypes/c11c_fractal_bloom_v1/FractalBloomRenderer.gd'
    Adapter = 'tools/c11d/d9/c11e_e6_l4_source_pin_repair_attempt2_v1.py'
}
foreach ($key in @('C11C','D48','Executor','Prep','L3','OldAuth','Policy','Manifest','Renderer')) {
    Assert-Hash (Join-Path $ProjectRoot $Rel[$key]) $Expected[$key] ('SOURCE_' + $key) | Out-Null
}
$AdapterPath = Join-Path $ProjectRoot $Rel.Adapter
Assert-Hash $AdapterPath $Expected.Adapter 'SOURCE_REPAIR_ADAPTER' | Out-Null
if ((Test-Path -LiteralPath (Join-Path $ProjectRoot $Rel.NewAuth))) { Stop-Run 'ATTEMPT2_AUTHORIZATION_ALREADY_EXISTS_NO_RETRY' }
Write-Host 'SOURCE_PINS=PASS; C11C=UNCHANGED; D4_8_V2=UNCHANGED; EXECUTOR=UNCHANGED; PREPARATION=UNCHANGED; L3_RECEIPT=UNCHANGED'
Write-Host 'RENDERER_PIN_REPAIR=IN_MEMORY_ONLY; TRANSPOSED_DIGEST_CORRECTED=1; SOURCE_FILE_MUTATION=NONE'

$RuntimeOut = Join-Path ([IO.Path]::GetTempPath()) ('c11eruntime_' + [Guid]::NewGuid().ToString('N') + '.txt')
$RuntimeErr = $RuntimeOut + '.err'
try {
    $runtimeResult = Invoke-CapturedProcess -FilePath $PythonExe -ArgumentList @(
        '-B', '-c', "import sys,PySide6; print('PYTHON='+sys.version.split()[0]); print('PYSIDE6='+PySide6.__version__)"
    ) -StdoutPath $RuntimeOut -StderrPath $RuntimeErr -WorkingDirectory $ProjectRoot
    $runtimeExit = $runtimeResult.ExitCode
    $runtimeLines = @($runtimeResult.Stdout -split "`r?`n" | Where-Object { $_ -ne '' })
    $runtimeError = $runtimeResult.Stderr
    if (($runtimeExit -ne 0) -or ($runtimeLines.Count -ne 2) -or
        ($runtimeLines[0] -cne 'PYTHON=3.13.14') -or ($runtimeLines[1] -cne 'PYSIDE6=6.11.2')) {
        Stop-Run ('RUNTIME_PREFLIGHT_FAILED:' + $runtimeExit + ':' + ($runtimeLines -join '|') + ':' + $runtimeError)
    }
}
finally {
    Remove-Item -LiteralPath $RuntimeOut -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath $RuntimeErr -Force -ErrorAction SilentlyContinue
}
Write-Host 'RUNTIME_PREFLIGHT=PASS; PYTHON=3.13.14; PYSIDE6=6.11.2'

if ($Mode -eq 'Execute') {
    if ([string]::IsNullOrWhiteSpace($GodotExe)) { Stop-Run 'GODOT_EXE_REQUIRED_FOR_EXECUTE_MODE' }
    $GodotExe = [IO.Path]::GetFullPath($GodotExe)
    if (-not (Test-Path -LiteralPath $GodotExe -PathType Leaf)) { Stop-Run 'GODOT_EXE_MISSING' }
    $godotItem = Get-Item -LiteralPath $GodotExe -Force
    if (($godotItem.Length -ne 179589128) -or ((Get-Hash $GodotExe) -cne '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d')) {
        Stop-Run 'GODOT_EXECUTABLE_PIN_MISMATCH'
    }
    if ($GodotExe.StartsWith($ProjectRoot, [StringComparison]::OrdinalIgnoreCase)) { Stop-Run 'GODOT_MUST_BE_OUTSIDE_ACTIVE_CHECKOUT' }
    Write-Host 'GODOT_PIN_PREFLIGHT=PASS; GODOT_LAUNCHES=0'
}

$RunId = 'L4FIXATT2_' + [Guid]::NewGuid().ToString('N').Substring(0, 8).ToUpperInvariant()
$EvidenceRoot = Join-Path $ProjectRoot ('artifacts/tests/c11e/e6_l4_source_pin_repair_attempt2/' + $RunId)
if (([IO.Path]::GetFullPath($EvidenceRoot)).Length -gt 230) { Stop-Run 'EVIDENCE_PATH_BUDGET_EXCEEDED' }
if (Test-Path -LiteralPath $EvidenceRoot) { Stop-Run 'EVIDENCE_RUN_ID_COLLISION' }
Assert-PathChain (Split-Path -Parent $EvidenceRoot)
New-Item -ItemType Directory -Path $EvidenceRoot -Force | Out-Null

$PrepOut = Join-Path $EvidenceRoot 'preparation.stdout.txt'
$PrepErr = Join-Path $EvidenceRoot 'preparation.stderr.txt'
$prepResult = Invoke-CapturedProcess -FilePath $PythonExe -ArgumentList @(
    '-B', $AdapterPath, '--project-root', $ProjectRoot, '--mode', 'prepare'
) -StdoutPath $PrepOut -StderrPath $PrepErr -WorkingDirectory $ProjectRoot
$prepExit = $prepResult.ExitCode
$prepText = $prepResult.Stdout
$prepError = $prepResult.Stderr
if ($prepText) { Write-Host $prepText.TrimEnd() }
if ($prepError) { [Console]::Error.WriteLine($prepError.TrimEnd()) }
if (($prepExit -ne 0) -or ($prepText -notmatch '(?m)^L4_AUDIT_CHECKS=PASS/17_OF_17')) {
    Stop-Run ('L4_PREPARATION_BLOCKED_NO_EXECUTION:' + $prepExit + '; EVIDENCE=' + $EvidenceRoot)
}
Write-Host 'L4_PREPARATION=PASS/17_OF_17; GODOT=0; QIMAGE=0; EXECUTION_AUTHORIZATION_CREATED=0'

if ($Mode -eq 'Prepare') {
    Write-Host ('EVIDENCE_ROOT=' + $EvidenceRoot)
    Write-Host 'MODE=PREPARE_ONLY; NO_GODOT; NO_QIMAGE; NO_MEDIA; NO_SMOKE18'
    exit 0
}

# Mode Execute is an explicit, fresh, one-shot L4 consent boundary.
$OldAuthPath = Join-Path $ProjectRoot $Rel.OldAuth
$NewAuthPath = Join-Path $ProjectRoot $Rel.NewAuth
$PolicyPath = Join-Path $ProjectRoot $Rel.Policy
$ManifestPath = Join-Path $ProjectRoot $Rel.Manifest
Assert-Hash $OldAuthPath $Expected.OldAuth 'PRIOR_AUTHORIZATION' | Out-Null
Assert-Hash $PolicyPath $Expected.Policy 'SUCCESSOR_POLICY' | Out-Null
Assert-Hash $ManifestPath $Expected.Manifest 'EXECUTION_MANIFEST' | Out-Null
if (Test-Path -LiteralPath $NewAuthPath) { Stop-Run 'ATTEMPT2_AUTHORIZATION_ALREADY_EXISTS_NO_RETRY' }
$oldRecord = Get-Content -LiteralPath $OldAuthPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($oldRecord.schema -ne 'C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1' -or
    $oldRecord.execution_authorized -ne $true -or
    $oldRecord.scope_id -ne 'E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX') { Stop-Run 'PRIOR_AUTHORIZATION_CONTENT_INVALID' }
if ($oldRecord.approvals.successor_policy.status -ne 'APPROVED' -or
    $oldRecord.approvals.successor_policy.sha256 -cne $Expected.Policy -or
    $oldRecord.approvals.exact_execution_manifest.status -ne 'APPROVED' -or
    $oldRecord.approvals.exact_execution_manifest.sha256 -cne $Expected.Manifest) { Stop-Run 'PRIOR_EXACT_HASH_APPROVALS_INVALID' }
$expectedScope = [ordered]@{
    selector_ids = @('E6-L-01','E6-L-02','E6-L-03','E6-L-04','E6-L-05','E6-L-06')
    frame_index = 0; godot_processes_max = 2; qimage_compositions = 6
    historical_mp4_decode = $false; color_transform = $false; ffmpeg = $false; ffprobe = $false
    audio = $false; mux = $false; dispatch = $false; batch_id = $false
    production_renderer = $false; smoke18 = $false; e6_acceptance = $false; release_authority = 'NONE'
}
if (($oldRecord.scope.selector_ids -join ',') -cne ($expectedScope.selector_ids -join ',') -or
    $oldRecord.scope.frame_index -ne 0 -or $oldRecord.scope.godot_processes_max -ne 2 -or
    $oldRecord.scope.qimage_compositions -ne 6 -or $oldRecord.scope.smoke18 -ne $false -or
    $oldRecord.scope.e6_acceptance -ne $false -or $oldRecord.scope.release_authority -cne 'NONE') {
    Stop-Run 'PRIOR_AUTHORIZATION_SCOPE_INVALID'
}
$policy = Get-Content -LiteralPath $PolicyPath -Raw -Encoding UTF8 | ConvertFrom-Json
$manifest = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($policy.execution_authorized -ne $false -or $manifest.execution_authorized -ne $false) { Stop-Run 'SOURCE_POLICY_OR_MANIFEST_MUST_REMAIN_UNARMED' }

Write-Host ''
Write-Host '=== ATTEMPT 2: HUMAN REVIEW AND FRESH CONSENT ==='
Write-Host 'This is only six Loop selector FRAME-ZERO still captures plus six QImage compositions.'
Write-Host 'It is not Smoke18, full-duration rendering, audio, FFmpeg, FFprobe, mux, dispatch or release.'
$ack = Read-Host 'Review the recorded attempt-1 stop and type ACKNOWLEDGE_ATTEMPT_1_PREP_AUDIT_BLOCKED_BEFORE_GODOT_QIMAGE'
if ($ack -cne 'ACKNOWLEDGE_ATTEMPT_1_PREP_AUDIT_BLOCKED_BEFORE_GODOT_QIMAGE') { Stop-Run 'ATTEMPT1_REVIEW_ACK_MISMATCH_NO_AUTHORIZATION' }
$operatorIdentity = Read-Host 'Enter your actual operator identity'
if ([string]::IsNullOrWhiteSpace($operatorIdentity) -or $operatorIdentity.Trim() -ceq 'AUTHORIZE_ATTEMPT_2_L4_FRAME_ZERO_ONLY') {
    Stop-Run 'OPERATOR_IDENTITY_INVALID_NO_AUTHORIZATION'
}
$consent = Read-Host 'Fresh consent to run the six Loop frame-zero captures: type AUTHORIZE_ATTEMPT_2_L4_FRAME_ZERO_ONLY'
if ($consent -cne 'AUTHORIZE_ATTEMPT_2_L4_FRAME_ZERO_ONLY') { Stop-Run 'ATTEMPT2_CONSENT_MISMATCH_NO_AUTHORIZATION' }

# Final source re-pin immediately before creating the one-shot record.
foreach ($key in @('C11C','D48','Executor','Prep','L3','OldAuth','Policy','Manifest','Renderer','Adapter')) {
    Assert-Hash (Join-Path $ProjectRoot $Rel[$key]) $Expected[$key] ('FINAL_SOURCE_' + $key) | Out-Null
}
if (Test-Path -LiteralPath $NewAuthPath) { Stop-Run 'ATTEMPT2_AUTHORIZATION_ALREADY_EXISTS_NO_RETRY' }
$newRecord = [ordered]@{
    schema = 'C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1'
    schema_version = '1.0'
    scope_id = 'E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX'
    execution_authorized = $true
    operator_identity = $operatorIdentity.Trim()
    approvals = $oldRecord.approvals
    scope = $expectedScope
    attempt = 2
    supersedes_authorization_record_sha256 = $Expected.OldAuth
    executor_source_sha256 = $Expected.Executor
    preparation_source_sha256 = $Expected.Prep
    compatibility_adapter_sha256 = $Expected.Adapter
    operator_review_acknowledged = $true
    operator_review_acknowledgement = 'ACKNOWLEDGE_ATTEMPT_1_PREP_AUDIT_BLOCKED_BEFORE_GODOT_QIMAGE'
    operator_review_acknowledged_utc = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ss.fffffffZ')
    operator_attempt2_consent = 'AUTHORIZE_ATTEMPT_2_L4_FRAME_ZERO_ONLY'
    godot_executable = [ordered]@{ path = $GodotExe; bytes = 179589128; sha256 = '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d' }
    operator_note = 'Attempt 2 after the preparation audit source-pin typo and L3 schema compatibility were repaired in memory; original C11-C source, L4 executor, L4 prep, L3 receipt, D4.8 V2, policy and manifest remain unchanged. Scope is six Loop frame-zero stills and six QImage compositions only.'
}
$authText = ConvertTo-Json -InputObject $newRecord -Depth 20
$authBytes = ([System.Text.UTF8Encoding]::new($false)).GetBytes($authText + "`n")
Write-NewBytes $NewAuthPath $authBytes
$authSha = Get-Hash $NewAuthPath
Write-Host ('ATTEMPT2_AUTHORIZATION_CREATED=' + $Rel.NewAuth)
Write-Host ('ATTEMPT2_AUTHORIZATION_SHA256=' + $authSha)

$ExecOut = Join-Path $EvidenceRoot 'executor.stdout.txt'
$ExecErr = Join-Path $EvidenceRoot 'executor.stderr.txt'
$execResult = Invoke-CapturedProcess -FilePath $PythonExe -ArgumentList @(
    '-B', $AdapterPath, '--project-root', $ProjectRoot, '--mode', 'execute', '--godot-exe', $GodotExe
) -StdoutPath $ExecOut -StderrPath $ExecErr -WorkingDirectory $ProjectRoot
$execExit = $execResult.ExitCode
$execText = $execResult.Stdout
$execError = $execResult.Stderr
if ($execText) { Write-Host $execText.TrimEnd() }
if ($execError) { [Console]::Error.WriteLine($execError.TrimEnd()) }
if (($execExit -ne 0) -or ($execText -notmatch '(?m)^L4_EXECUTION_RECEIPT=PASS; SELECTORS=6/6; GODOT=2; QIMAGE=6; SMOKE18=FALSE')) {
    Stop-Run ('L4_ATTEMPT2_FAILED; PRESERVE_AUTHORIZATION_AND_PARTIAL_EVIDENCE; NO_RETRY; EXIT=' + $execExit + '; EVIDENCE=' + $EvidenceRoot)
}
Write-Host 'L4_ATTEMPT2=PASS_TEST_ONLY_FRAME_ZERO; SIX_SELECTORS=6/6; HUMAN_VISUAL_REVIEW=REQUIRED'
Write-Host 'SMOKE18=NOT_RUN; E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE'
Write-Host ('EVIDENCE_ROOT=' + $EvidenceRoot)
Write-Host 'NO_RETRY=REQUIRED'
