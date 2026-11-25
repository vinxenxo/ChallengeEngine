[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$PythonExe,
    [Parameter(Mandatory=$true)][string]$PolicyPath,
    [Parameter(Mandatory=$true)][string]$ManifestPath,
    [Parameter(Mandatory=$true)][string]$AuthorizationPath,
    [string]$GodotExe = 'C:\Users\vinxe\AppData\Local\Microsoft\Winget\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe'
)
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'POWERSHELL_5_1_REQUIRED' }
$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
if ($ProjectRoot -cne 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS') { throw 'ACTIVE_CHECKOUT_PATH_MISMATCH' }
$PythonExe = [IO.Path]::GetFullPath($PythonExe); $GodotExe = [IO.Path]::GetFullPath($GodotExe)
$PolicyPath = [IO.Path]::GetFullPath($PolicyPath); $ManifestPath = [IO.Path]::GetFullPath($ManifestPath); $AuthorizationPath = [IO.Path]::GetFullPath($AuthorizationPath)
$ScriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Executor = Join-Path $ScriptRoot 'c11e_e6_challenge_runtime_readback_execute_v1.py'
$Gate = Join-Path $ScriptRoot 'APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1'
$ParseErrors = @()
foreach ($File in @($MyInvocation.MyCommand.Path, $Gate)) {
    $Tokens = $null; $Errors = $null
    [System.Management.Automation.Language.Parser]::ParseFile($File, [ref]$Tokens, [ref]$Errors) | Out-Null
    if ($Errors.Count -gt 0) { $ParseErrors += $File }
}
if ($ParseErrors.Count -gt 0) { throw ('POWERSHELL_5_1_AST_PARSE_FAILED:' + ($ParseErrors -join ';')) }
Write-Output 'POWERSHELL_5_1_AST_PARSE=PASS/RUNTIME_RUNNER_AND_GATE'
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf) -or -not (Test-Path -LiteralPath $GodotExe -PathType Leaf) -or -not (Test-Path -LiteralPath $Executor -PathType Leaf)) { throw 'PYTHON_GODOT_OR_EXECUTOR_MISSING' }
$PythonVersionRoot = Join-Path $env:TEMP ('C11E_CHALLENGE_PYTHON_VERSION_' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $PythonVersionRoot -ErrorAction Stop | Out-Null
$PythonVersionOut = Join-Path $PythonVersionRoot 'stdout.log'; $PythonVersionErr = Join-Path $PythonVersionRoot 'stderr.log'
$PythonVersionProc = Start-Process -FilePath $PythonExe -ArgumentList '--version' -Wait -PassThru -NoNewWindow -RedirectStandardOutput $PythonVersionOut -RedirectStandardError $PythonVersionErr
$PythonVersionText = ''
if (Test-Path -LiteralPath $PythonVersionOut) { $PythonVersionText += Get-Content -LiteralPath $PythonVersionOut -Raw -ErrorAction SilentlyContinue }
if (Test-Path -LiteralPath $PythonVersionErr) { $PythonVersionText += Get-Content -LiteralPath $PythonVersionErr -Raw -ErrorAction SilentlyContinue }
if ($PythonVersionProc.ExitCode -ne 0 -or $PythonVersionText -notmatch 'Python 3\.13\.14') { Write-Output $PythonVersionText; Write-Output ('PRESERVED_LOG_ROOT=' + $PythonVersionRoot); throw 'PYTHON_3_13_14_REQUIRED' }
Remove-Item -LiteralPath $PythonVersionRoot -Recurse -Force
Write-Output 'PYTHON_RUNTIME=PASS/3.13.14'
function Get-Sha([string]$Path) { return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
$GodotSha = Get-Sha $GodotExe; $GodotBytes = (Get-Item -LiteralPath $GodotExe).Length
if ($GodotSha -cne '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d' -or $GodotBytes -ne 179589128) { throw 'PINNED_GODOT_HASH_OR_SIZE_MISMATCH' }
$Manifest = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($Manifest.godot.sha256 -cne $GodotSha -or $Manifest.godot.bytes -ne $GodotBytes -or $Manifest.godot.version -cne '4.7.1.stable.mono.official.a13da4feb') { throw 'GODOT_MANIFEST_PIN_OR_VERSION_MISMATCH' }
Write-Output ('GODOT_BINARY_PIN=PASS/' + $GodotSha + '; VERSION=PINNED_BY_EXACT_BINARY_HASH; NO_EXTRA_GODOT_PROCESS')
$PolicySha = Get-Sha $PolicyPath; $ManifestSha = Get-Sha $ManifestPath
if ($Manifest.policy_sha256 -cne $PolicySha -or $Manifest.authorization.policy_sha256 -cne $PolicySha) { throw 'MANIFEST_POLICY_PIN_MISMATCH' }
if (-not (Test-Path -LiteralPath $AuthorizationPath -PathType Leaf)) { throw 'AUTHORIZATION_RECORD_MISSING' }
if (Test-Path -LiteralPath (Join-Path (Split-Path -Parent $AuthorizationPath) 'AUTHORIZATION_CONSUMED_ONCE.json')) { throw 'AUTHORIZATION_ALREADY_CONSUMED_DO_NOT_RETRY' }
$Auth = Get-Content -LiteralPath $AuthorizationPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($Auth.policy_sha256 -cne $PolicySha -or $Auth.manifest_sha256 -cne $ManifestSha -or $Auth.execution_authorized -ne $true -or $Auth.one_shot -ne $true) { throw 'AUTHORIZATION_BINDING_MISMATCH' }
$ExpectedAuthSidecar = (Get-Sha $AuthorizationPath) + '  ' + (Split-Path -Leaf $AuthorizationPath)
if ((Get-Content -LiteralPath ($AuthorizationPath + '.sha256') -Raw -Encoding ASCII).Trim() -cne $ExpectedAuthSidecar) { throw 'AUTHORIZATION_SIDECAR_MISMATCH' }
function Quote-Arg([string]$Value) { return '"' + ($Value -replace '"','\"') + '"' }
$TempRoot = Join-Path $env:TEMP ('C11E_CHALLENGE_RUNTIME_WRAPPER_' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $TempRoot -ErrorAction Stop | Out-Null
$StdOut = Join-Path $TempRoot 'stdout.log'; $StdErr = Join-Path $TempRoot 'stderr.log'
$PythonArgs = @($Executor, '--project-root', $ProjectRoot, '--policy', $PolicyPath, '--manifest', $ManifestPath, '--authorization', $AuthorizationPath, '--godot', $GodotExe)
$ArgLine = (($PythonArgs | ForEach-Object { Quote-Arg $_ }) -join ' ')
$Proc = Start-Process -FilePath $PythonExe -ArgumentList $ArgLine -WorkingDirectory $ProjectRoot -Wait -PassThru -NoNewWindow -RedirectStandardOutput $StdOut -RedirectStandardError $StdErr
if (Test-Path -LiteralPath $StdOut) { $OutText = Get-Content -LiteralPath $StdOut -Raw -ErrorAction SilentlyContinue; if ($OutText) { Write-Output $OutText.TrimEnd() } }
if (Test-Path -LiteralPath $StdErr) { $ErrText = Get-Content -LiteralPath $StdErr -Raw -ErrorAction SilentlyContinue; if ($ErrText) { Write-Output 'CHALLENGE_RUNTIME_STDERR_BEGIN'; Write-Output $ErrText.TrimEnd(); Write-Output 'CHALLENGE_RUNTIME_STDERR_END' } }
if ($Proc.ExitCode -ne 0) { Write-Output ('CHALLENGE_RUNTIME_EXECUTOR_EXIT=' + $Proc.ExitCode); Write-Output ('PRESERVED_LOG_ROOT=' + $TempRoot); throw 'CHALLENGE_RUNTIME_READBACK_EXECUTOR_FAILED; DO_NOT_RETRY_ONE_SHOT_AUTHORIZATION' }
Remove-Item -LiteralPath $TempRoot -Recurse -Force
Write-Output 'CHALLENGE_RUNTIME_READBACK_WRAPPER=PASS; PROCESS_EXIT=0'
