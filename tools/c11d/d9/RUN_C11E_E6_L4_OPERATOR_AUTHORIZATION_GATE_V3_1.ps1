[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$GodotExe,
    [Parameter(Mandatory=$true)][string]$InstallReceiptPath,
    [Parameter(Mandatory=$true)][string]$ExpectedInstallReceiptSha256,
    [Parameter()][string]$PythonExe = (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe')
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2.0

function Stop-Gate([string]$Code) { throw $Code }
function Get-Sha([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { Stop-Gate "FILE_MISSING:$Path" }
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Get-ShaBytes([byte[]]$Bytes) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($sha.ComputeHash($Bytes))).Replace('-','').ToLowerInvariant() }
    finally { $sha.Dispose() }
}
function Normalize-ChildOutput([string]$Text) {
    # Start-Process redirected Windows streams may be CRLF; normalize before line-anchored regex checks.
    return $Text.Replace("`r`n","`n").Replace("`r","`n")
}
function Assert-PathChainNoReparse([string]$Path) {
    $full = [IO.Path]::GetFullPath($Path)
    $root = [IO.Path]::GetPathRoot($full)
    $cursor = $root
    $tail = $full.Substring($root.Length).Split([char[]]@('\','/'), [StringSplitOptions]::RemoveEmptyEntries)
    foreach ($part in $tail) {
        $cursor = Join-Path $cursor $part
        if (Test-Path -LiteralPath $cursor) {
            $item = Get-Item -LiteralPath $cursor -Force
            if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                Stop-Gate "REPARSE_PATH_FORBIDDEN:$cursor"
            }
        }
    }
}
function Assert-Pin([string]$Path,[string]$Sha,[long]$Bytes,[string]$Label) {
    Assert-PathChainNoReparse $Path
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { Stop-Gate "PIN_MISSING:$Label" }
    $item = Get-Item -LiteralPath $Path
    if ($Bytes -gt 0 -and [long]$item.Length -ne $Bytes) { Stop-Gate "PIN_BYTES_MISMATCH:$Label" }
    $actual = Get-Sha $Path
    if ($actual -ne $Sha) { Stop-Gate "PIN_SHA256_MISMATCH:${Label}:$actual" }
}
function Quote-WindowsArgument([string]$Value) {
    if ($Value.IndexOf([char]34) -ge 0) { Stop-Gate 'ARGUMENT_CONTAINS_QUOTE' }
    if ($Value.Length -gt 0 -and $Value -notmatch '[\s]') { return $Value }
    $sb = New-Object System.Text.StringBuilder
    [void]$sb.Append([char]34)
    $slashCount = 0
    foreach ($ch in $Value.ToCharArray()) {
        if ($ch -eq [char]92) { $slashCount++; continue }
        if ($ch -eq [char]34) {
            if ($slashCount -gt 0) { [void]$sb.Append(([string][char]92 * (2 * $slashCount + 1))) }
            else { [void]$sb.Append([char]92) }
            [void]$sb.Append([char]34)
            $slashCount = 0
            continue
        }
        if ($slashCount -gt 0) { [void]$sb.Append(([string][char]92 * $slashCount)); $slashCount = 0 }
        [void]$sb.Append($ch)
    }
    if ($slashCount -gt 0) { [void]$sb.Append(([string][char]92 * (2 * $slashCount))) }
    [void]$sb.Append([char]34)
    return $sb.ToString()
}
function Assert-Sidecar([string]$Path,[string]$ExpectedSha,[string]$Leaf) {
    $actual = Get-Sha $Path
    if ($actual -ne $ExpectedSha) { Stop-Gate "RECEIPT_SHA256_MISMATCH:$Path" }
    $side = $Path + '.sha256'
    Assert-PathChainNoReparse $side
    if (-not (Test-Path -LiteralPath $side -PathType Leaf)) { Stop-Gate "RECEIPT_SIDECAR_MISSING:$side" }
    $tokens = [regex]::Split([IO.File]::ReadAllText($side).Trim(),'\s+')
    if ($tokens.Count -lt 2 -or $tokens[0].ToLowerInvariant() -ne $actual -or $tokens[1] -cne $Leaf) { Stop-Gate "RECEIPT_SIDECAR_MISMATCH:$side" }
}
function Assert-Png720x1280([string]$Path) {
    Assert-PathChainNoReparse $Path
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { Stop-Gate "PNG_MISSING:$Path" }
    $bytes = [IO.File]::ReadAllBytes($Path)
    if ($bytes.Length -lt 24) { Stop-Gate "PNG_TOO_SHORT:$Path" }
    $signature = [byte[]](137,80,78,71,13,10,26,10)
    for ($i=0; $i -lt 8; $i++) { if ($bytes[$i] -ne $signature[$i]) { Stop-Gate "PNG_SIGNATURE_INVALID:$Path" } }
    $width = ([int]$bytes[16] * 16777216) + ([int]$bytes[17] * 65536) + ([int]$bytes[18] * 256) + [int]$bytes[19]
    $height = ([int]$bytes[20] * 16777216) + ([int]$bytes[21] * 65536) + ([int]$bytes[22] * 256) + [int]$bytes[23]
    if ($width -ne 720 -or $height -ne 1280) { Stop-Gate "PNG_DIMENSIONS_INVALID:${Path}:$width`x$height" }
}

# Native Windows PowerShell 5.1 parse gate; no authorization or execution writes precede it.
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { Stop-Gate 'WINDOWS_POWERSHELL_5_1_REQUIRED' }
$tokens = $null; $parseErrors = $null
[System.Management.Automation.Language.Parser]::ParseFile($PSCommandPath,[ref]$tokens,[ref]$parseErrors) | Out-Null
if ($parseErrors.Count -gt 0) { Stop-Gate ('POWERSHELL_5_1_AST_PARSE_FAILED:' + (($parseErrors | ForEach-Object { $_.Message }) -join ';')) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/GATE_V3_1'

$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot).TrimEnd('\')
$GodotExe = [IO.Path]::GetFullPath($GodotExe)
$PythonExe = [IO.Path]::GetFullPath($PythonExe)
$InstallReceiptPath = [IO.Path]::GetFullPath($InstallReceiptPath)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { Stop-Gate 'PROJECT_ROOT_MISSING' }
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { Stop-Gate 'PYTHON_EXECUTABLE_MISSING' }
if (-not (Test-Path -LiteralPath $GodotExe -PathType Leaf)) { Stop-Gate 'GODOT_EXECUTABLE_MISSING' }
Assert-PathChainNoReparse $ProjectRoot
Assert-PathChainNoReparse $PythonExe
Assert-PathChainNoReparse $GodotExe
$ProjectPrefix = $ProjectRoot + '\'
if ($GodotExe.StartsWith($ProjectPrefix,[StringComparison]::OrdinalIgnoreCase)) { Stop-Gate 'GODOT_MUST_BE_OUTSIDE_ACTIVE_CHECKOUT' }

# Verify the exact Gate V3 installation receipt, sidecar and installed runner postimage.
$ExpectedInstallReceiptSha256 = $ExpectedInstallReceiptSha256.ToLowerInvariant()
Assert-Sidecar $InstallReceiptPath $ExpectedInstallReceiptSha256 ([IO.Path]::GetFileName($InstallReceiptPath))
$InstallReceipt = Get-Content -LiteralPath $InstallReceiptPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($InstallReceipt.schema -cne 'C11E-L4-OPERATOR-GATE-V3_1-INSTALL-RECEIPT' -or $InstallReceipt.status -cne 'PASS_ADD_ONLY' -or [int]$InstallReceipt.payload_count -ne 16) { Stop-Gate 'GATE_V3_1_INSTALL_RECEIPT_STATUS_OR_COUNT_INVALID' }
$RunnerRel = 'tools/c11d/d9/RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3_1.ps1'
$RunnerRecord = @($InstallReceipt.payloads | Where-Object { $_.path -ceq $RunnerRel })
if ($RunnerRecord.Count -ne 1) { Stop-Gate 'GATE_V3_1_RUNNER_NOT_IN_INSTALL_RECEIPT' }
$RunnerPath = Join-Path $ProjectRoot $RunnerRel
Assert-Pin $RunnerPath ([string]$RunnerRecord[0].sha256) ([long]$RunnerRecord[0].bytes) 'GATE_V3_1_RUNNER_POSTIMAGE'

$ExecutorRel = 'tools\c11d\d9\c11e_e6_l4_loop_six_selector_executor_v1.py'
$PolicyRel = 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json'
$ManifestRel = 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json'
$TemplateRel = 'definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_TEMPLATE_V1.json'
$AuthRel = 'definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json'
$QImageRel = 'tools\c11d\d9\c11e_e6_option_c_native_qt_probe_v2\payload\tools\c11d\d9\c11e_e6_option_c_qimage_frame_compositor_v1.py'
$Executor = Join-Path $ProjectRoot $ExecutorRel
$Policy = Join-Path $ProjectRoot $PolicyRel
$Manifest = Join-Path $ProjectRoot $ManifestRel
$Template = Join-Path $ProjectRoot $TemplateRel
$AuthPath = Join-Path $ProjectRoot $AuthRel
$QImage = Join-Path $ProjectRoot $QImageRel

Assert-Pin $Executor '4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249' 26967 'L4_EXECUTOR'
Assert-Pin $Policy '947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867' 4005 'L4_SUCCESSOR_POLICY'
Assert-Pin $Manifest 'c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701' 15080 'L4_EXECUTION_MANIFEST'
Assert-Pin $Template 'd02ac24feb71399277005d8df740931cc214cf729f5b3ca0895597e8b97610b8' 1367 'L4_AUTHORIZATION_TEMPLATE'
Assert-Pin $QImage '850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1' 6483 'QIMAGE_MODULE'
$C11C = Join-Path $ProjectRoot 'release\C11C_FREEZE_PACKAGE_MANIFEST.json'
$D48 = Join-Path $ProjectRoot 'definitions\c11d\production\C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'
Assert-Pin $C11C 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953' 796318 'C11C_FROZEN_MANIFEST'
Assert-Pin $D48 '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07' 12996 'D4_8_V2_BLOCKED'

# Verify the accepted L4 executor installation evidence; never repeat its install/tests.
$L4InstallReceipt = Join-Path $ProjectRoot 'artifacts\tests\c11e\l4i\E6L4EXECINST_20261122T134431Z_505EFF7F92B64ADC8A9FBAA78ED35AAE\R.json'
Assert-Pin $L4InstallReceipt 'fdb5874c15d9d6c48c6704e5750ccf98294e9c6890aeca3c773d11b05c6505a5' 8109 'ACCEPTED_L4_INSTALL_RECEIPT'
Assert-Pin ($L4InstallReceipt + '.sha256') 'afbd929f32be974e3c199c7a8cc4ad4a3f949b250983cb9fd5b18608c10c5915' 74 'ACCEPTED_L4_INSTALL_RECEIPT_SIDECAR'

if (Test-Path -LiteralPath $AuthPath) { Stop-Gate 'AUTHORIZATION_RECORD_ALREADY_EXISTS; preserve it and do not overwrite' }
Assert-PathChainNoReparse (Split-Path -Parent $AuthPath)
if (-not (Test-Path -LiteralPath (Split-Path -Parent $AuthPath) -PathType Container)) { Stop-Gate 'AUTHORIZATION_DIRECTORY_MISSING' }
$AuthTemp = Join-Path (Split-Path -Parent $AuthPath) ('.AUTH.L4G3.' + [Guid]::NewGuid().ToString('N') + '.tmp')
if ($AuthTemp.Length -gt 220 -or $AuthPath.Length -gt 220 -or (Test-Path -LiteralPath $AuthTemp)) { Stop-Gate 'AUTHORIZATION_PATH_BUDGET_OR_COLLISION' }

# Runtime preflight: simple, separate process captures; no Godot launch during version/pin checks.
$PythonProbe = Join-Path $env:TEMP ('C11E_L4G3_PYTHON_PROBE_' + [Guid]::NewGuid().ToString('N') + '.py')
$ProbeOut = Join-Path $env:TEMP ('C11E_L4G3_PROBE_' + [Guid]::NewGuid().ToString('N') + '.stdout.txt')
$ProbeErr = Join-Path $env:TEMP ('C11E_L4G3_PROBE_' + [Guid]::NewGuid().ToString('N') + '.stderr.txt')
$ProbeText = "import sys`nimport PySide6`nprint('PYTHON=' + '.'.join(map(str, sys.version_info[:3])))`nprint('PYSIDE6=' + PySide6.__version__)`n"
foreach ($probePath in @($PythonProbe,$ProbeOut,$ProbeErr)) { if ($probePath.Length -gt 220 -or (Test-Path -LiteralPath $probePath)) { Stop-Gate 'RUNTIME_PROBE_PATH_BUDGET_OR_COLLISION' } }
$ProbeBytes = [Text.Encoding]::UTF8.GetBytes($ProbeText)
$probeStream = [IO.FileStream]::new($PythonProbe,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try { $probeStream.Write($ProbeBytes,0,$ProbeBytes.Length); $probeStream.Flush($true) } finally { $probeStream.Dispose() }
$ProbeArgs = '-B ' + (Quote-WindowsArgument $PythonProbe)
$ProbeProcess = Start-Process -FilePath $PythonExe -ArgumentList $ProbeArgs -WorkingDirectory $env:TEMP -Wait -PassThru -RedirectStandardOutput $ProbeOut -RedirectStandardError $ProbeErr
$ProbeExitCode = [int]$ProbeProcess.ExitCode
if (-not (Test-Path -LiteralPath $ProbeOut -PathType Leaf) -or -not (Test-Path -LiteralPath $ProbeErr -PathType Leaf)) { Stop-Gate 'RUNTIME_PROBE_LOG_MISSING' }
$ProbeOutSha=Get-Sha $ProbeOut; $ProbeErrSha=Get-Sha $ProbeErr
Write-Host "RUNTIME_PROBE_STDOUT_SHA256=$ProbeOutSha"; Write-Host "RUNTIME_PROBE_STDERR_SHA256=$ProbeErrSha"
$ProbeOutTextRaw = if (Test-Path -LiteralPath $ProbeOut) { [IO.File]::ReadAllText($ProbeOut) } else { '' }
$ProbeErrTextRaw = if (Test-Path -LiteralPath $ProbeErr) { [IO.File]::ReadAllText($ProbeErr) } else { '' }
$ProbeOutText = Normalize-ChildOutput $ProbeOutTextRaw
$ProbeErrText = Normalize-ChildOutput $ProbeErrTextRaw
if ($ProbeOutText) { Write-Host $ProbeOutText.TrimEnd() }
if ($ProbeErrText) { Write-Host $ProbeErrText.TrimEnd() }
if ($ProbeExitCode -ne 0 -or $ProbeOutText -notmatch '(?m)^PYTHON=3\.13\.14$' -or $ProbeOutText -notmatch '(?m)^PYSIDE6=6\.11\.2$') { Stop-Gate "RUNTIME_PREFLIGHT_FAILED:$ProbeExitCode" }

$GodotItem = Get-Item -LiteralPath $GodotExe
if ([long]$GodotItem.Length -ne 179589128) { Stop-Gate 'GODOT_BYTES_MISMATCH' }
$GodotSha = Get-Sha $GodotExe
if ($GodotSha -ne '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d') { Stop-Gate 'GODOT_SHA256_MISMATCH' }

$PolicySha = '947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867'
$ManifestSha = 'c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701'
Assert-Pin $Policy $PolicySha 4005 'L4_SUCCESSOR_POLICY_PRE_PROMPT'
Assert-Pin $Manifest $ManifestSha 15080 'L4_EXECUTION_MANIFEST_PRE_PROMPT'
$PolicyBytes = [IO.File]::ReadAllBytes($Policy); Assert-PathChainNoReparse $Policy
$ManifestBytes = [IO.File]::ReadAllBytes($Manifest); Assert-PathChainNoReparse $Manifest
if ((Get-ShaBytes $PolicyBytes) -ne $PolicySha -or (Get-ShaBytes $ManifestBytes) -ne $ManifestSha) { Stop-Gate 'POLICY_OR_MANIFEST_CHANGED_DURING_PRE_PROMPT_SNAPSHOT' }
$PolicyDoc = [Text.Encoding]::UTF8.GetString($PolicyBytes) | ConvertFrom-Json
$ManifestDoc = [Text.Encoding]::UTF8.GetString($ManifestBytes) | ConvertFrom-Json
if ($PolicyDoc.execution_authorized -ne $false -or $ManifestDoc.execution_authorized -ne $false) { Stop-Gate 'SOURCE_POLICY_AND_MANIFEST_MUST_REMAIN_UNARMED' }

Write-Host ''
Write-Host '=== C11-E L4 OPERATOR APPROVAL GATE V3.1 ==='
Write-Host "POLICY_PATH=$PolicyRel"
Write-Host "POLICY_SHA256=$PolicySha"
Write-Host "MANIFEST_PATH=$ManifestRel"
Write-Host "MANIFEST_SHA256=$ManifestSha"
Write-Host 'SCOPE_ID=E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX'
Write-Host 'SELECTORS=E6-L-01,E6-L-02,E6-L-03,E6-L-04,E6-L-05,E6-L-06; FRAME_INDEX=0'
Write-Host 'GODOT_MAX_PROCESSES=2; QIMAGE_COMPOSITIONS=6'
Write-Host 'NO_HISTORICAL_MP4_DECODE; NO_COLOR_TRANSFORM; NO_FFMPEG; NO_FFPROBE; NO_AUDIO; NO_MUX; NO_DISPATCH; NO_BATCHID'
Write-Host 'SMOKE18=FALSE; PRODUCTION_RENDERER=FALSE; E6_ACCEPTANCE=FALSE; RELEASE_AUTHORITY=NONE'
Write-Host ''
# Ensure the invocation log directory and all child redirection paths are available before any approval record can be created.
Assert-PathChainNoReparse $env:TEMP
if (-not (Test-Path -LiteralPath $env:TEMP -PathType Container)) { Stop-Gate 'EXECUTION_TEMP_ROOT_MISSING' }
$TempRun = Join-Path $env:TEMP ('C11E_L4G3_EXEC_' + [Guid]::NewGuid().ToString('N'))
if ($TempRun.Length -gt 200 -or (Test-Path -LiteralPath $TempRun)) { Stop-Gate 'EXECUTION_LOG_ROOT_INVALID_OR_EXISTS' }
[IO.Directory]::CreateDirectory($TempRun) | Out-Null
$Stdout = Join-Path $TempRun 'executor.stdout.txt'
$Stderr = Join-Path $TempRun 'executor.stderr.txt'
if ($Stdout.Length -gt 220 -or $Stderr.Length -gt 220 -or (Test-Path -LiteralPath $Stdout) -or (Test-Path -LiteralPath $Stderr)) { Stop-Gate 'EXECUTION_LOG_PATH_PREFLIGHT_FAILED' }
Write-Host 'EXECUTION_LOG_ROOT_PREFLIGHT=PASS'
Write-Host 'Review both exact JSON documents in the checkout before entering either approval token.'
$PolicyToken = 'APPROVE_POLICY_' + $PolicySha
$ManifestToken = 'APPROVE_MANIFEST_' + $ManifestSha
$TypedPolicy = Read-Host 'Separate approval 1/2: type the exact policy token'
if ($TypedPolicy -cne $PolicyToken) { Stop-Gate 'SUCCESSOR_POLICY_APPROVAL_NOT_GIVEN_OR_TOKEN_MISMATCH' }
$PolicyApprovedAt = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ss.fffffffZ',[Globalization.CultureInfo]::InvariantCulture)
$TypedManifest = Read-Host 'Separate approval 2/2: type the exact manifest token'
if ($TypedManifest -cne $ManifestToken) { Stop-Gate 'EXECUTION_MANIFEST_APPROVAL_NOT_GIVEN_OR_TOKEN_MISMATCH' }
$ManifestApprovedAt = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ss.fffffffZ',[Globalization.CultureInfo]::InvariantCulture)
$OperatorIdentity = (Read-Host 'Operator identity to record').Trim()
if ([string]::IsNullOrWhiteSpace($OperatorIdentity) -or $OperatorIdentity.Length -gt 200) { Stop-Gate 'OPERATOR_IDENTITY_INVALID' }
$FinalToken = Read-Host 'Final consent: type CREATE_AND_RUN_L4_FRAME_ZERO_ONLY'
if ($FinalToken -cne 'CREATE_AND_RUN_L4_FRAME_ZERO_ONLY') { Stop-Gate 'FINAL_L4_EXECUTION_CONSENT_NOT_GIVEN' }

# Revalidate the approved source bytes after all interactive prompts and before authorization write.
Assert-Pin $Policy $PolicySha 4005 'L4_SUCCESSOR_POLICY_PRE_AUTH_RECORD'
Assert-Pin $Manifest $ManifestSha 15080 'L4_EXECUTION_MANIFEST_PRE_AUTH_RECORD'
Assert-PathChainNoReparse $AuthTemp
if (Test-Path -LiteralPath $AuthPath) { Stop-Gate 'AUTHORIZATION_RECORD_APPEARED_BEFORE_COMMIT; preserve it' }
$Record = [ordered]@{
    schema = 'C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1'
    schema_version = '1.0'
    scope_id = 'E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX'
    execution_authorized = $true
    operator_identity = $OperatorIdentity
    approvals = [ordered]@{
        successor_policy = [ordered]@{ status='APPROVED'; sha256=$PolicySha; approved_at_utc=$PolicyApprovedAt }
        exact_execution_manifest = [ordered]@{ status='APPROVED'; sha256=$ManifestSha; approved_at_utc=$ManifestApprovedAt }
    }
    scope = [ordered]@{
        selector_ids = @('E6-L-01','E6-L-02','E6-L-03','E6-L-04','E6-L-05','E6-L-06')
        frame_index = 0
        godot_processes_max = 2
        qimage_compositions = 6
        historical_mp4_decode = $false
        color_transform = $false
        ffmpeg = $false
        ffprobe = $false
        audio = $false
        mux = $false
        dispatch = $false
        batch_id = $false
        production_renderer = $false
        smoke18 = $false
        e6_acceptance = $false
        release_authority = 'NONE'
    }
    operator_note = 'Two separate exact-hash approvals were entered interactively; this record authorizes only six Loop frame-zero QImage TEST_ONLY captures.'
}
$Json = ($Record | ConvertTo-Json -Depth 12) + "`n"
$Bytes = [Text.Encoding]::UTF8.GetBytes($Json)
$AuthStream = $null
try {
    Assert-PathChainNoReparse $AuthTemp
    $AuthStream = [IO.FileStream]::new($AuthTemp,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
    $AuthStream.Write($Bytes,0,$Bytes.Length)
    $AuthStream.Flush($true)
    $AuthStream.Dispose(); $AuthStream = $null
    Assert-PathChainNoReparse $AuthTemp
    if ((Get-Item -LiteralPath $AuthTemp).Length -ne $Bytes.Length -or (Get-Sha $AuthTemp) -ne (Get-ShaBytes $Bytes)) { Stop-Gate 'AUTHORIZATION_TEMP_POSTIMAGE_MISMATCH' }
    Assert-PathChainNoReparse (Split-Path -Parent $AuthPath)
    if (Test-Path -LiteralPath $AuthPath) { Stop-Gate 'AUTHORIZATION_RECORD_APPEARED_BEFORE_MOVE; preserve it' }
    [IO.File]::Move($AuthTemp,$AuthPath)
    Assert-PathChainNoReparse $AuthPath
}
catch {
    if ($AuthStream) { $AuthStream.Dispose() }
    throw
}
$AuthSha = Get-Sha $AuthPath
Write-Host "AUTHORIZATION_RECORD_CREATED=$AuthRel"
Write-Host "AUTHORIZATION_RECORD_SHA256=$AuthSha"
Write-Host 'SOURCE_POLICY=UNCHANGED_UNARMED; SOURCE_MANIFEST=UNCHANGED_UNARMED'
Write-Host 'L4_EXECUTOR_BEGIN=ONE_SHOT_NO_RETRY'

# Keep redirected streams separate and capture the actual child exit immediately.
$ArgumentLine = '-B ' + (Quote-WindowsArgument $Executor) + ' --project-root ' + (Quote-WindowsArgument $ProjectRoot) + ' --godot-exe ' + (Quote-WindowsArgument $GodotExe) + ' --execute'
$Process = Start-Process -FilePath $PythonExe -ArgumentList $ArgumentLine -WorkingDirectory $ProjectRoot -Wait -PassThru -RedirectStandardOutput $Stdout -RedirectStandardError $Stderr
$ExecutorExitCode = [int]$Process.ExitCode
if (-not (Test-Path -LiteralPath $Stdout -PathType Leaf) -or -not (Test-Path -LiteralPath $Stderr -PathType Leaf)) { Stop-Gate 'L4_EXECUTOR_LOG_MISSING' }
$ExecutorStdoutSha=Get-Sha $Stdout; $ExecutorStderrSha=Get-Sha $Stderr
Write-Host "L4_EXECUTOR_STDOUT_SHA256=$ExecutorStdoutSha"; Write-Host "L4_EXECUTOR_STDERR_SHA256=$ExecutorStderrSha"
$ExecutorOutTextRaw = if (Test-Path -LiteralPath $Stdout) { [IO.File]::ReadAllText($Stdout) } else { '' }
$ExecutorErrTextRaw = if (Test-Path -LiteralPath $Stderr) { [IO.File]::ReadAllText($Stderr) } else { '' }
$ExecutorOutText = Normalize-ChildOutput $ExecutorOutTextRaw
$ExecutorErrText = Normalize-ChildOutput $ExecutorErrTextRaw
if ($ExecutorOutText) { Write-Host $ExecutorOutText.TrimEnd() }
if ($ExecutorErrText) { Write-Host $ExecutorErrText.TrimEnd() }
Write-Host "L4_EXECUTOR_LOG_ROOT=$TempRun"
if ($ExecutorExitCode -ne 0) { Stop-Gate "L4_EXECUTOR_FAILED:$ExecutorExitCode; preserve authorization, output root and logs; do not retry" }
if ($ExecutorOutText -notmatch '(?m)^L4_EXECUTOR_STATUS=PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW$') { Stop-Gate 'L4_EXECUTOR_SUCCESS_STATUS_MARKER_MISSING' }
$outputMatch = [regex]::Match($ExecutorOutText,'(?m)^OUTPUT_ROOT=(.+)$')
if (-not $outputMatch.Success) { Stop-Gate 'L4_EXECUTOR_OUTPUT_ROOT_MARKER_MISSING' }
$OutputRoot = [IO.Path]::GetFullPath($outputMatch.Groups[1].Value.Trim())
$ArtifactsPrefix = Join-Path $ProjectRoot 'artifacts\tests\c11e\e6_l4_loop_six_selector_capture_v2'
$ArtifactsPrefix = [IO.Path]::GetFullPath($ArtifactsPrefix).TrimEnd('\') + '\'
if (-not $OutputRoot.StartsWith($ArtifactsPrefix,[StringComparison]::OrdinalIgnoreCase)) { Stop-Gate 'L4_OUTPUT_ROOT_OUTSIDE_EXPECTED_EVIDENCE_AREA' }
Assert-PathChainNoReparse $OutputRoot
$ReceiptPath = Join-Path $OutputRoot 'receipt.json'
$ReceiptSidecar = $ReceiptPath + '.sha256'
$ReportPath = Join-Path $OutputRoot 'report.json'
Assert-PathChainNoReparse $ReceiptPath; Assert-PathChainNoReparse $ReceiptSidecar; Assert-PathChainNoReparse $ReportPath
if (-not (Test-Path -LiteralPath $ReceiptPath -PathType Leaf) -or -not (Test-Path -LiteralPath $ReportPath -PathType Leaf)) { Stop-Gate 'L4_FINAL_RECEIPT_OR_REPORT_MISSING' }
$ReceiptSha = Get-Sha $ReceiptPath
$SideTokens = [regex]::Split([IO.File]::ReadAllText($ReceiptSidecar).Trim(),'\s+')
if ($SideTokens.Count -lt 2 -or $SideTokens[0].ToLowerInvariant() -ne $ReceiptSha -or $SideTokens[1] -cne 'receipt.json') { Stop-Gate 'L4_FINAL_RECEIPT_SIDECAR_INVALID' }
$Receipt = Get-Content -LiteralPath $ReceiptPath -Raw -Encoding UTF8 | ConvertFrom-Json
$Report = Get-Content -LiteralPath $ReportPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($Receipt.status -ne 'PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW' -or $Report.status -ne $Receipt.status -or $null -ne $Report.failure) { Stop-Gate 'L4_RECEIPT_OR_REPORT_STATUS_INVALID' }
$ExpectedIds = @('E6-L-01','E6-L-02','E6-L-03','E6-L-04','E6-L-05','E6-L-06')
if (($Receipt.completed_selector_ids -join '|') -cne ($ExpectedIds -join '|') -or [int]$Receipt.selector_count -ne 6) { Stop-Gate 'L4_COMPLETED_SELECTOR_ORDER_OR_COUNT_INVALID' }
if ([int]$Receipt.godot_processes -ne 2 -or [int]$Receipt.qimage_compositions -ne 6 -or [int]$Receipt.qimage_composition_attempts -ne 6) { Stop-Gate 'L4_PROCESS_OR_QIMAGE_COUNT_INVALID' }
if ($Receipt.smoke18 -ne $false -or $Receipt.e6_accepted -ne 0 -or $Receipt.release_authority -ne 'NONE') { Stop-Gate 'L4_GOVERNANCE_SCOPE_ESCALATION' }
if ((Get-Sha $ReportPath) -ne $Receipt.report_sha256) { Stop-Gate 'L4_REPORT_SHA_MISMATCH' }
if (@($Report.selector_receipts).Count -ne 6 -or @($Receipt.selector_receipts).Count -ne 6) { Stop-Gate 'L4_SELECTOR_RECEIPTS_COUNT_INVALID' }
if (($Report.selector_ids -join '|') -cne ($ExpectedIds -join '|') -or ($Report.completed_selectors -join '|') -cne ($ExpectedIds -join '|')) { Stop-Gate 'L4_REPORT_SELECTOR_ORDER_INVALID' }
if ([int]$Report.godot_processes -ne 2 -or [int]$Report.qimage_composition_attempts -ne 6 -or [int]$Report.qimage_compositions -ne 6) { Stop-Gate 'L4_REPORT_PROCESS_OR_QIMAGE_COUNT_INVALID' }
if ([int]$Receipt.selectors_composited -ne 6 -or [int]$Receipt.qimage_compositions -ne 6 -or [int]$Receipt.qimage_composition_attempts -ne 6 -or $Receipt.temporary_project_cleanup -ne 'PASS_REMOVED_INVOCATION_OWNED_TEMP_PROJECT') { Stop-Gate 'L4_FINAL_RECEIPT_EXECUTION_DETAILS_INVALID' }
for ($i=0; $i -lt $ExpectedIds.Count; $i++) {
    $sid = $ExpectedIds[$i]
    $selectorDir = Join-Path (Join-Path $OutputRoot 'captures') $sid
    foreach ($leaf in @('source_frame.png','composited_frame.png','source_frame.rgb24','composited_frame.rgb24','selector_receipt.json')) {
        $file = Join-Path $selectorDir $leaf
        Assert-PathChainNoReparse $file
        if (-not (Test-Path -LiteralPath $file -PathType Leaf)) { Stop-Gate "L4_SELECTOR_OUTPUT_MISSING:${sid}:${leaf}" }
    }
    $sourceRgb = Join-Path $selectorDir 'source_frame.rgb24'
    $compositeRgb = Join-Path $selectorDir 'composited_frame.rgb24'
    if ([long](Get-Item -LiteralPath $sourceRgb).Length -ne 2764800 -or [long](Get-Item -LiteralPath $compositeRgb).Length -ne 2764800) { Stop-Gate "L4_RGB24_BYTES_OR_SHA_MISMATCH:$sid" }
    Assert-Png720x1280 (Join-Path $selectorDir 'source_frame.png')
    Assert-Png720x1280 (Join-Path $selectorDir 'composited_frame.png')
    $selectorReceiptPath = Join-Path $selectorDir 'selector_receipt.json'
    $selectorReceipt = Get-Content -LiteralPath $selectorReceiptPath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($selectorReceipt.status -ne 'PASS_FRAME_ZERO_CAPTURE_AND_QIMAGE_COMPOSITION_PENDING_OPERATOR_VISUAL_REVIEW' -or $selectorReceipt.selector.selector_id -ne $sid) { Stop-Gate "L4_SELECTOR_RECEIPT_STATUS_INVALID:$sid" }
    $reportSelector = $Report.selector_receipts[$i]
    $globalSelector = $Receipt.selector_receipts[$i]
    $relativeReceipt = [string]$reportSelector.path
    $expectedRelativeReceipt = 'captures/' + $sid + '/selector_receipt.json'
    if ($reportSelector.selector_id -ne $sid -or $globalSelector.selector_id -ne $sid -or $relativeReceipt -cne $expectedRelativeReceipt -or $globalSelector.path -cne $relativeReceipt -or $reportSelector.sha256 -ne $globalSelector.sha256) { Stop-Gate "L4_SELECTOR_RECEIPT_REFERENCE_INVALID:$sid" }
    if ((Get-Sha $selectorReceiptPath) -ne [string]$reportSelector.sha256) { Stop-Gate "L4_SELECTOR_RECEIPT_SHA_MISMATCH:$sid" }
    if ((Get-Sha $sourceRgb) -ne [string]$selectorReceipt.source.sha256 -or (Get-Sha $compositeRgb) -ne [string]$selectorReceipt.composite.sha256) { Stop-Gate "L4_RGB24_BYTES_OR_SHA_MISMATCH:$sid" }
    if ((Get-Sha (Join-Path $selectorDir 'source_frame.png')) -ne [string]$selectorReceipt.source.png_sha256) { Stop-Gate "SOURCE_PNG_SHA_MISMATCH:$sid" }
    if ((Get-Sha (Join-Path $selectorDir 'composited_frame.png')) -ne [string]$selectorReceipt.composite.png_sha256) { Stop-Gate "COMPOSITE_PNG_SHA_MISMATCH:$sid" }
    if ([long]$selectorReceipt.source.bytes -ne 2764800 -or [long]$selectorReceipt.composite.bytes -ne 2764800 -or $selectorReceipt.geometry.canvas.Count -ne 2 -or $selectorReceipt.geometry.canvas[0] -ne 720 -or $selectorReceipt.geometry.canvas[1] -ne 1280 -or (($selectorReceipt.geometry.content_rect -join '|') -cne '108|192|504|896') -or $selectorReceipt.color_transform -ne $false -or $selectorReceipt.colorimetry -ne 'UNDECLARED' -or $selectorReceipt.resampler -ne 'QImage_SmoothTransformation') { Stop-Gate "L4_SELECTOR_RECEIPT_PIXEL_CONTRACT_INVALID:$sid" }
}
Write-Host "L4_CAPTURE_RECEIPT_VERIFIED=PASS; SELECTORS=6; PNGS=12; RGB24=12; GODOT=2; QIMAGE=6"
Write-Host "L4_EXECUTOR_RECEIPT=$ReceiptPath"
Write-Host "L4_EXECUTOR_RECEIPT_SHA256=$ReceiptSha"
Write-Host 'L4_OPERATOR_GATE_V3_1_AND_EXECUTOR=PASS_PENDING_HUMAN_VISUAL_REVIEW'
