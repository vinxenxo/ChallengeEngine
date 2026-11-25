[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)] [string]$ProjectRoot,
    [Parameter(Mandatory = $true)] [string]$PythonExe,
    [Parameter(Mandatory = $true)] [string]$GodotExe
)

$ErrorActionPreference = 'Stop'
$parseTokens = $null
$parseErrors = $null
[void][System.Management.Automation.Language.Parser]::ParseFile($PSCommandPath, [ref]$parseTokens, [ref]$parseErrors)
if ($parseErrors.Count -ne 0) { throw 'POWERSHELL_5_1_AST_PARSE_FAILED/SEQUENCE_RUNNER' }
Write-Output 'POWERSHELL_5_1_AST_PARSE=PASS/SEQUENCE_RUNNER'
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'WINDOWS_POWERSHELL_5_1_REQUIRED' }

$ProjectRoot = [System.IO.Path]::GetFullPath($ProjectRoot)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { throw 'PROJECT_ROOT_MISSING' }
$Runner = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_loop_full_timebase_sequence_v1.py'
$Auth = Join-Path $ProjectRoot 'artifacts\tests\c11e\e6_loop_full_timebase_sequence_v1\authorization_record.json'
$Policy = Join-Path $ProjectRoot 'definitions\c11e\test_only\C11E_E6_LOOP_FULL_TIMEBASE_SUCCESSOR_POLICY_DRAFT_V1.json'
$Manifest = Join-Path $ProjectRoot 'definitions\c11e\test_only\C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_MANIFEST_DRAFT_V1.json'

foreach ($path in @($Runner, $Auth, $Policy, $Manifest, $PythonExe, $GodotExe)) {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw ('REQUIRED_FILE_MISSING:' + $path) }
}

$PolicySha = (Get-FileHash -LiteralPath $Policy -Algorithm SHA256).Hash.ToLowerInvariant()
$ManifestSha = (Get-FileHash -LiteralPath $Manifest -Algorithm SHA256).Hash.ToLowerInvariant()
$AuthObject = Get-Content -LiteralPath $Auth -Raw -Encoding UTF8 | ConvertFrom-Json
if ($AuthObject.execution_authorized -ne $true -or $AuthObject.status -ne 'APPROVED_ONE_SHOT_TEST_ONLY') { throw 'ONE_SHOT_OPERATOR_AUTHORIZATION_NOT_APPROVED' }
if ($AuthObject.approvals.successor_policy.sha256 -ne $PolicySha -or $AuthObject.approvals.exact_execution_manifest.sha256 -ne $ManifestSha) { throw 'ONE_SHOT_OPERATOR_APPROVAL_HASHES_NO_LONGER_MATCH' }

Write-Output 'AUTHORIZATION=PASS/EXACT_POLICY_AND_MANIFEST_SHA256'
Write-Output 'SCOPE=3990_SOURCE_PNG; 3990_QIMAGE_PNG; SIX_LOOP_SELECTORS; TEST_ONLY'
Write-Output 'GODOT_INVOCATIONS_MAX=2; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; DISPATCH=0; BATCHID=0'

& $PythonExe -B $Runner --project-root $ProjectRoot --godot-exe $GodotExe --execute
$PythonExit = $LASTEXITCODE
if ($PythonExit -ne 0) { throw ('LOOP_FULL_TIMEBASE_RUNNER_FAILED_EXIT_' + $PythonExit) }
Write-Output 'LOOP_FULL_TIMEBASE_RUNNER=PASS_TEST_ONLY_PENDING_OPERATOR_FULL_SEQUENCE_REVIEW'
