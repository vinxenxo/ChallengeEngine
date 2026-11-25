[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$PythonExe
)
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'WINDOWS_POWERSHELL_5_1_REQUIRED' }
$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
$PythonExe = [IO.Path]::GetFullPath($PythonExe)
$ExpectedProject = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
if ($ProjectRoot.TrimEnd('\') -ine $ExpectedProject) { throw 'ACTIVE_CHECKOUT_PATH_MISMATCH' }
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { throw 'PROJECT_ROOT_MISSING' }
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { throw 'PYTHON_EXE_MISSING' }

function Get-Sha([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Get-SidecarSha([string]$Path) {
    $Sidecar = $Path + '.sha256'
    if (-not (Test-Path -LiteralPath $Sidecar -PathType Leaf)) { throw ('SOURCE_SIDECAR_MISSING:' + $Sidecar) }
    $SidecarText = [IO.File]::ReadAllText($Sidecar).Trim()
    if ($SidecarText -notmatch '^([0-9a-f]{64})\s+(.+)$') { throw ('SOURCE_SIDECAR_FORMAT:' + $Sidecar) }
    if ($Matches[2].Trim() -cne [IO.Path]::GetFileName($Path)) { throw ('SOURCE_SIDECAR_FILENAME_MISMATCH:' + $Sidecar) }
    return $Matches[1].ToLowerInvariant()
}
function Quote-Arg([string]$Value) { return '"' + $Value.Replace('"','\"') + '"' }
function Read-ProcessText([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { return '' }
    return [IO.File]::ReadAllText($Path)
}

$RunnerPath = $MyInvocation.MyCommand.Path
$RunnerShaSide = Get-SidecarSha $RunnerPath
if ((Get-Sha $RunnerPath) -cne $RunnerShaSide) { throw 'AUDIT_RUNNER_SELF_HASH_MISMATCH' }
$AuditPy = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_challenge_drill_readback_audit_v1.py'
$AuditPyShaSide = Get-SidecarSha $AuditPy
if ((Get-Sha $AuditPy) -cne $AuditPyShaSide) { throw 'AUDIT_PYTHON_SOURCE_HASH_MISMATCH' }

$TempRoot = Join-Path $env:TEMP ('C11E_E6_CDRB_PROCESS_' + [Guid]::NewGuid().ToString('N'))
if (Test-Path -LiteralPath $TempRoot) { throw 'PROCESS_TEMP_COLLISION' }
New-Item -ItemType Directory -Path $TempRoot | Out-Null
try {
    $VersionOut = Join-Path $TempRoot 'python_version.stdout.txt'
    $VersionErr = Join-Path $TempRoot 'python_version.stderr.txt'
    $VersionProc = Start-Process -FilePath $PythonExe -ArgumentList '--version' -PassThru -Wait -NoNewWindow `
        -RedirectStandardOutput $VersionOut -RedirectStandardError $VersionErr
    $VersionText = ((Read-ProcessText $VersionOut) + "`n" + (Read-ProcessText $VersionErr)).Trim()
    if ($VersionProc.ExitCode -ne 0 -or $VersionText -ne 'Python 3.13.14') { throw ('PYTHON_VERSION_OR_EXIT_MISMATCH:' + $VersionText + ':' + $VersionProc.ExitCode) }
    Write-Output 'PYTHON_RUNTIME=PASS/3.13.14'

    $RunId = 'E6CDREADBACK_' + (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ') + '_' + ([Guid]::NewGuid().ToString('N').Substring(0,8).ToUpperInvariant())
    $BaseOut = Join-Path $ProjectRoot 'artifacts\tests\c11e\e6_challenge_drill_readback_audit'
    $RunRoot = Join-Path $BaseOut $RunId
    if (Test-Path -LiteralPath $RunRoot) { throw 'AUDIT_OUTPUT_RUN_ID_COLLISION' }
    $ResultRoot = Join-Path $RunRoot 'result'
    $OutputZip = Join-Path $RunRoot 'C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT.zip'
    New-Item -ItemType Directory -Path $RunRoot -Force | Out-Null
    $StdOut = Join-Path $RunRoot 'audit.stdout.log'
    $StdErr = Join-Path $RunRoot 'audit.stderr.log'

    $ArgumentLine = (Quote-Arg $AuditPy) + ' --project-root ' + (Quote-Arg $ProjectRoot) +
        ' --output-dir ' + (Quote-Arg $ResultRoot) + ' --output-zip ' + (Quote-Arg $OutputZip)
    Write-Output ('AUDIT_RUN_ID=' + $RunId)
    $Proc = Start-Process -FilePath $PythonExe -ArgumentList $ArgumentLine -PassThru -Wait -NoNewWindow `
        -RedirectStandardOutput $StdOut -RedirectStandardError $StdErr
    $StdOutText = Read-ProcessText $StdOut
    $StdErrText = Read-ProcessText $StdErr
    if (-not [string]::IsNullOrWhiteSpace($StdOutText)) { Write-Output $StdOutText.TrimEnd() }
    if (-not [string]::IsNullOrWhiteSpace($StdErrText)) { Write-Output 'PYTHON_STDERR_CAPTURED_BEGIN'; Write-Output $StdErrText.TrimEnd(); Write-Output 'PYTHON_STDERR_CAPTURED_END' }
    if ($Proc.ExitCode -ne 0) { throw ('CHALLENGE_DRILL_AUDIT_EXIT:' + $Proc.ExitCode + '; LOGS_PRESERVED=' + $RunRoot) }
    if (-not (Test-Path -LiteralPath $OutputZip -PathType Leaf)) { throw ('AUDIT_ZIP_MISSING:' + $RunRoot) }
    if (-not (Test-Path -LiteralPath (Join-Path $ResultRoot 'C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_RECEIPT_V1.json') -PathType Leaf)) { throw 'AUDIT_RECEIPT_MISSING' }
    $ZipBytes = (Get-Item -LiteralPath $OutputZip).Length
    $ZipSha = Get-Sha $OutputZip
    Write-Output ('AUDIT_ZIP=' + $OutputZip)
    Write-Output ('AUDIT_ZIP_BYTES=' + $ZipBytes)
    Write-Output ('AUDIT_ZIP_SHA256=' + $ZipSha)
    Write-Output ('AUDIT_LOG_ROOT=' + $RunRoot)
    Write-Output 'CHALLENGE_DRILL_READBACK_AUDIT=PASS_STATIC_EVIDENCE_RECONCILED_RUNTIME_HELD'
}
finally {
    if (Test-Path -LiteralPath $TempRoot) { Remove-Item -LiteralPath $TempRoot -Recurse -Force }
}
