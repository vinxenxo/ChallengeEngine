[CmdletBinding()]
param(
  [Parameter(Mandatory=$true)][string]$ProjectRoot,
  [Parameter(Mandatory=$true)][string]$PythonExe
)
$ErrorActionPreference='Stop'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'POWERSHELL_5_1_REQUIRED' }
$tokens=$null; $parseErrors=$null
[System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path,[ref]$tokens,[ref]$parseErrors) | Out-Null
if ($parseErrors.Count -gt 0) { throw ('POWERSHELL_5_1_AST_PARSE_FAILED:' + ($parseErrors | ForEach-Object { $_.Message } -join ';')) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/RUNNER_V1_1'
$ProjectRoot=[System.IO.Path]::GetFullPath($ProjectRoot)
$PythonExe=[System.IO.Path]::GetFullPath($PythonExe)
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { throw 'PYTHON_EXE_MISSING' }
$version=& $PythonExe --version 2>&1
if ($LASTEXITCODE -ne 0 -or [string]$version -notmatch 'Python 3\.13\.14') { throw "PYTHON_VERSION_MISMATCH:$version" }
$Runner=Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_l4_loop_selector_readiness_v1_1.py'
$Expected='0377216d81d151f28d3c8e2f9efbc137f3b1137f2343393d65b0937ac99383e7'
$sha=(Get-FileHash -LiteralPath $Runner -Algorithm SHA256).Hash.ToLowerInvariant()
if ($sha -ne $Expected) { throw "L4_V1_1_RUNNER_SOURCE_PIN_MISMATCH:$sha" }
Write-Host "L4_V1_1_RUNNER_SOURCE_PIN=PASS/$sha"
& $PythonExe $Runner --project-root $ProjectRoot
$ExitCode=$LASTEXITCODE
if ($ExitCode -ne 0) { throw "L4_V1_1_SELECTOR_READINESS_BLOCKED:$ExitCode; preserve output and receipt" }
