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
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/L4_MANIFEST_PREPARATION_V1'
$ProjectRoot=[System.IO.Path]::GetFullPath($ProjectRoot)
$PythonExe=[System.IO.Path]::GetFullPath($PythonExe)
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { throw 'PYTHON_EXE_MISSING' }
$version=& $PythonExe --version 2>&1
if ($LASTEXITCODE -ne 0 -or [string]$version -notmatch 'Python 3\.13\.14') { throw "PYTHON_VERSION_MISMATCH:$version" }
$Runner=Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_l4_manifest_preparation_v1.py'
$Expected='d0c9b40f94d5070c367a646a08fd526d802ecae91dc9e88dda51f49eadd3336a'
$sha=(Get-FileHash -LiteralPath $Runner -Algorithm SHA256).Hash.ToLowerInvariant()
if ($sha -ne $Expected) { throw "L4_MANIFEST_PREPARATION_SOURCE_PIN_MISMATCH:$sha" }
Write-Host "L4_MANIFEST_PREPARATION_SOURCE_PIN=PASS/$sha"
& $PythonExe -B $Runner --project-root $ProjectRoot
$ExitCode=$LASTEXITCODE
if ($ExitCode -ne 0) { throw "L4_MANIFEST_PREPARATION_BLOCKED:$ExitCode; preserve output and receipt" }
