[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$PythonExe
)
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'POWERSHELL_5_1_REQUIRED' }
$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
$PythonExe = [IO.Path]::GetFullPath($PythonExe)
$ExpectedProject = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
if ($ProjectRoot -cne $ExpectedProject) { throw 'ACTIVE_CHECKOUT_PATH_MISMATCH' }
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { throw 'PYTHON_EXECUTABLE_MISSING' }
$ScriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Prepare = Join-Path $ScriptRoot 'c11e_e6_challenge_drill_next_gate_prepare_v1.py'
$Tokens = $null; $ParseErrors = $null
[System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path, [ref]$Tokens, [ref]$ParseErrors) | Out-Null
if ($ParseErrors.Count -gt 0) { throw 'PREPARE_RUNNER_AST_PARSE_FAILED' }
Write-Output 'POWERSHELL_5_1_AST_PARSE=PASS/PREPARE_RUNNER'
if (-not (Test-Path -LiteralPath $Prepare -PathType Leaf)) { throw 'PREPARE_HELPER_MISSING' }
function Quote-Arg([string]$Value) { return '"' + ($Value -replace '"','\"') + '"' }
function Invoke-NativeCaptured([string]$FilePath, [string[]]$Arguments, [string]$Label) {
    $TempRoot = Join-Path $env:TEMP ('C11E_CDRB_PREP_' + [Guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $TempRoot -ErrorAction Stop | Out-Null
    $StdOut = Join-Path $TempRoot 'stdout.log'
    $StdErr = Join-Path $TempRoot 'stderr.log'
    $ArgLine = (($Arguments | ForEach-Object { Quote-Arg $_ }) -join ' ')
    $Proc = Start-Process -FilePath $FilePath -ArgumentList $ArgLine -WorkingDirectory $ProjectRoot -Wait -PassThru -NoNewWindow -RedirectStandardOutput $StdOut -RedirectStandardError $StdErr
    $OutText = if (Test-Path -LiteralPath $StdOut) { Get-Content -LiteralPath $StdOut -Raw -ErrorAction SilentlyContinue } else { '' }
    $ErrText = if (Test-Path -LiteralPath $StdErr) { Get-Content -LiteralPath $StdErr -Raw -ErrorAction SilentlyContinue } else { '' }
    if ($OutText) { Write-Host $OutText.TrimEnd() }
    if ($ErrText) { Write-Host ($Label + '_STDERR_BEGIN'); Write-Host $ErrText.TrimEnd(); Write-Host ($Label + '_STDERR_END') }
    if ($Proc.ExitCode -ne 0) {
        Write-Host ($Label + '_EXIT_CODE=' + $Proc.ExitCode)
        Write-Host ('PRESERVED_LOG_ROOT=' + $TempRoot)
        throw ($Label + '_FAILED')
    }
    Remove-Item -LiteralPath $TempRoot -Recurse -Force
    return [int]$Proc.ExitCode
}
$VersionRoot = Join-Path $env:TEMP ('C11E_CDRB_PYTHON_VERSION_' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $VersionRoot -ErrorAction Stop | Out-Null
$VersionOut = Join-Path $VersionRoot 'stdout.log'; $VersionErr = Join-Path $VersionRoot 'stderr.log'
$VersionProc = Start-Process -FilePath $PythonExe -ArgumentList '--version' -Wait -PassThru -NoNewWindow -RedirectStandardOutput $VersionOut -RedirectStandardError $VersionErr
$VersionText = ''
if (Test-Path -LiteralPath $VersionOut) { $VersionText += Get-Content -LiteralPath $VersionOut -Raw -ErrorAction SilentlyContinue }
if (Test-Path -LiteralPath $VersionErr) { $VersionText += Get-Content -LiteralPath $VersionErr -Raw -ErrorAction SilentlyContinue }
if ($VersionProc.ExitCode -ne 0 -or $VersionText -notmatch 'Python 3\.13\.14') { Write-Output $VersionText; Write-Output ('PRESERVED_LOG_ROOT=' + $VersionRoot); throw 'PYTHON_3_13_14_REQUIRED' }
Write-Output 'PYTHON_RUNTIME=PASS/3.13.14'
Remove-Item -LiteralPath $VersionRoot -Recurse -Force
$PrepareSha = (Get-FileHash -LiteralPath $Prepare -Algorithm SHA256).Hash.ToLowerInvariant()
Write-Output ('PREPARE_HELPER_SHA256=' + $PrepareSha)
$PrepareExit = Invoke-NativeCaptured -FilePath $PythonExe -Arguments @($Prepare, '--project-root', $ProjectRoot) -Label 'CHALLENGE_DRILL_PREPARE'
if ($PrepareExit -ne 0) { throw 'CHALLENGE_DRILL_PREPARE_FAILED' }
Write-Output 'CHALLENGE_DRILL_NEXT_GATE_PREPARE=PASS; GODOT=0; MEDIA=0; SOURCE_MUTATION=NONE'
