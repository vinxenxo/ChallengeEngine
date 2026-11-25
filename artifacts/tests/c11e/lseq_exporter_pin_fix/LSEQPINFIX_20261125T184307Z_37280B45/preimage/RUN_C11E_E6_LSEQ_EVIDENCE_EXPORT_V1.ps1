[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$PythonExe,
    [string]$OutputZip = ''
)
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'WINDOWS_POWERSHELL_5_1_REQUIRED' }
$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
$PythonExe = [IO.Path]::GetFullPath($PythonExe)
$Script = Join-Path $ProjectRoot 'tools\c11d\d9\export_c11e_e6_loop_sequence_evidence_v1.py'
$ExpectedScriptSha = '19cd9b24562e6f0fe4c1fa70db5fd2e7fcf7ad3d6eea78fccec5fec61008b4f9'
function Get-Sha([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { throw 'PYTHON_EXE_MISSING' }
if (-not (Test-Path -LiteralPath $Script -PathType Leaf)) { throw 'LSEQ_EVIDENCE_EXPORTER_MISSING' }
if ((Get-Sha $Script) -cne $ExpectedScriptSha) { throw 'LSEQ_EVIDENCE_EXPORTER_SHA_MISMATCH' }
$Version = (& $PythonExe --version 2>&1 | Out-String).Trim()
if ($Version -ne 'Python 3.13.14') { throw ('PYTHON_VERSION_MISMATCH:' + $Version) }
$RunRoot = Join-Path $ProjectRoot 'artifacts\tests\c11e\e6_loop_full_timebase_sequence_v1\LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF'
$Args = @($Script,'--run-root',$RunRoot)
if (-not [string]::IsNullOrWhiteSpace($OutputZip)) { $Args += @('--output',[IO.Path]::GetFullPath($OutputZip)) }
& $PythonExe @Args
$Exit = $LASTEXITCODE
if ($Exit -ne 0) { throw ('LSEQ_EVIDENCE_EXPORT_FAILED:' + $Exit) }
Write-Output 'LSEQ_EVIDENCE_EXPORT=PASS; PNG_COPIES=0; SOURCE_MUTATION=NONE'
