[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$ProjectRoot,
 [Parameter(Mandatory=$true)][string]$PythonExe,
 [Parameter(Mandatory=$false)][string]$GodotExe
)
$ErrorActionPreference='Stop'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'POWERSHELL_5_1_REQUIRED' }
$tokens=$null; $parseErrors=$null
[System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path,[ref]$tokens,[ref]$parseErrors) | Out-Null
if ($parseErrors.Count -gt 0) { throw ('POWERSHELL_5_1_AST_PARSE_FAILED:' + (($parseErrors | ForEach-Object { $_.Message }) -join ';')) }
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/L4_SIX_SELECTOR_PREPARATION_V1_6'
$ProjectRoot=[System.IO.Path]::GetFullPath($ProjectRoot)
$PythonExe=[System.IO.Path]::GetFullPath($PythonExe)
if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) { throw 'PYTHON_EXE_MISSING' }
$PythonHash=(Get-FileHash -LiteralPath $PythonExe -Algorithm SHA256).Hash.ToLowerInvariant()
Write-Host ('PYTHON_EXE_PATH=PASS/'+$PythonExe)
Write-Host ('PYTHON_EXE_SHA256='+$PythonHash)
$AuditArgs=@('-B',(Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_l4_loop_six_selector_capture_preparation_v1.py'),'--project-root',$ProjectRoot,'--prepare-only')
if (-not [string]::IsNullOrWhiteSpace($GodotExe)) {
    $GodotExe=[System.IO.Path]::GetFullPath($GodotExe)
    if (-not (Test-Path -LiteralPath $GodotExe -PathType Leaf)) { throw 'GODOT_EXE_MISSING' }
    $GodotHash=(Get-FileHash -LiteralPath $GodotExe -Algorithm SHA256).Hash.ToLowerInvariant()
    Write-Host ('GODOT_EXE_PATH=PASS/'+$GodotExe)
    Write-Host ('GODOT_EXE_SHA256='+$GodotHash)
    $AuditArgs += @('--godot-exe',$GodotExe)
} else {
    Write-Host 'GODOT_BINARY=NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION'
}
$Runner=Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_l4_loop_six_selector_capture_preparation_v1.py'
if (-not (Test-Path -LiteralPath $Runner -PathType Leaf)) { throw 'L4_SIX_SELECTOR_AUDITOR_MISSING' }
& $PythonExe @AuditArgs
$RunnerExit=$LASTEXITCODE
if ($RunnerExit -ne 0) { throw ("L4_SIX_SELECTOR_PREPARATION_BLOCKED:{0}; preserve report and receipt" -f $RunnerExit) }
