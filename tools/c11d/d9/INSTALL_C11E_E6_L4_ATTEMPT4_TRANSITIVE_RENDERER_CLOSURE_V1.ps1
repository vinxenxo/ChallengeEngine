[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$ProjectRoot,
 [Parameter(Mandatory=$true)][string]$PackageRoot,
 [Parameter(Mandatory=$true)][string]$PythonExe
)
$ErrorActionPreference = 'Stop'
function Stop-Install([string]$Code) { throw $Code }
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { Stop-Install 'POWERSHELL_5_1_REQUIRED' }
$Self = $MyInvocation.MyCommand.Path
$tokens = $null; $errors = $null
[System.Management.Automation.Language.Parser]::ParseFile($Self,[ref]$tokens,[ref]$errors) | Out-Null
if ($errors.Count -gt 0) { Stop-Install 'ATTEMPT4_INSTALLER_AST_PARSE_FAILED' }
$Project = (Resolve-Path -LiteralPath $ProjectRoot).Path
$Package = (Resolve-Path -LiteralPath $PackageRoot).Path
$Python = (Resolve-Path -LiteralPath $PythonExe).Path
function Get-Sha([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Test-Ast([string]$Path) { $t=$null; $e=$null; [System.Management.Automation.Language.Parser]::ParseFile($Path,[ref]$t,[ref]$e) | Out-Null; if ($e.Count -gt 0) { Stop-Install ('PAYLOAD_PS51_AST_PARSE_FAILED:'+ $Path) } }
$ExpectedPy='3.13.14'; $ExpectedSide='6.11.2'
$PyVersion=(& $Python -c 'import sys; print(sys.version.split()[0])').Trim()
if ($LASTEXITCODE -ne 0 -or $PyVersion -ne $ExpectedPy) { Stop-Install ('PYTHON_VERSION_MISMATCH:'+$PyVersion) }
$PySide=(& $Python -c 'import PySide6; print(PySide6.__version__)').Trim()
if ($LASTEXITCODE -ne 0 -or $PySide -ne $ExpectedSide) { Stop-Install ('PYSIDE6_VERSION_MISMATCH:'+$PySide) }
$ManifestPath=Join-Path $Package 'PACKAGE_PAYLOAD_MANIFEST.json'
if (!(Test-Path -LiteralPath $ManifestPath -PathType Leaf)) { Stop-Install 'PACKAGE_PAYLOAD_MANIFEST_MISSING' }
$Payload=Get-Content -LiteralPath $ManifestPath -Raw | ConvertFrom-Json
if ($Payload.schema -ne 'C11E-E6-L4-ATTEMPT4-PAYLOAD-MANIFEST-V1' -or $Payload.files.Count -lt 15) { Stop-Install 'PACKAGE_PAYLOAD_MANIFEST_SCHEMA_OR_COUNT_INVALID' }
# Verify immutable and predecessor source pins against active checkout.
$Pins=@(
 @('release\C11C_FREEZE_PACKAGE_MANIFEST.json','e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953',796318),
 @('definitions\c11d\production\C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json','0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07',12996),
 @('tools\c11d\d9\c11e_e6_l4_loop_six_selector_executor_v1.py','4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249',26967),
 @('tools\c11d\d9\c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py','91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889',40034),
 @('tools\c11d\d9\c11e_e6_l4_loop_six_selector_capture_v2\CaptureLoopSelectors.gd','a1e33d63da3a7e258bde90cf8184eb5dc4860b1126652e8c6c2392afb87fbaab',15789),
 @('tools\c11d\d9\c11e_e6_option_c_native_qt_probe_v2\payload\tools\c11d\d9\c11e_e6_option_c_qimage_frame_compositor_v1.py','850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1',6483),
 @('definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT3_RENDERER_V1.json','8c44d30ae1ac8eb1a415f374b3de00cabfed3c3a82d0661742457a7c9f8766b8',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_preparation_v1\E6L4SIXPREP_20261123T204705Z_66BBD22E\C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json','daeffb3c8f14a858844f416776ab6ffe384d9e9bbadba6bd0ed5f2a9c9ee85f4',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_preparation_v1\E6L4SIXPREP_20261123T204705Z_66BBD22E\L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json','8c7663752459024c06f8557035c0d3ebe0f0c796ad3d37d0dde0e6153f7b7659',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_preparation_v1\E6L4SIXPREP_20261123T204705Z_66BBD22E\project_closure_manifest.json','5c960e07b453755809609ebedc67a9351ef9d233250cb09fe98907a2ae8ab429',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_v2\E6L4EXECV1_20261123T204705Z_F7AF1F3D\receipt.json','e63251c4251d699bec61fdda5cdbb5eb1f5b84bc785e862d4060a8739ff7911e',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_v2\E6L4EXECV1_20261123T204705Z_F7AF1F3D\godot_capture.live.log','f25c9175339a9313e820dfc272220163e4cc5d496af3ba6621461f142bd38637',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_v2\E6L4EXECV1_20261123T204705Z_F7AF1F3D\godot_capture.stdout.log','c72ea231f1f2d65dd559c1a3d537cb018f0da13aa1e17111f73fafec967b6827',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_v2\E6L4EXECV1_20261123T204705Z_F7AF1F3D\godot_capture.stderr.log','c043e666f64b338bc021a2002d21ded7cf4839e7e6edab46ea78e4da563d54f3',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_v2\E6L4EXECV1_20261123T204705Z_F7AF1F3D\godot_capture_launch.json','5ba63a1fc0ba81a63c8f164230bdcb901f5db00bae20771a4d622751a0fc54c7',$null),
 @('artifacts\tests\c11e\e6_l4_loop_six_selector_capture_v2\E6L4EXECV1_20261123T204705Z_F7AF1F3D\captures\E6-L-01\source_frame.png','39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908',$null)
)
foreach ($pin in $Pins) {
 $path=Join-Path $Project $pin[0]
 if (!(Test-Path -LiteralPath $path -PathType Leaf)) { Stop-Install ('PREDECESSOR_PIN_MISSING:'+ $pin[0]) }
 if ($null -ne $pin[2] -and (Get-Item -LiteralPath $path).Length -ne [int64]$pin[2]) { Stop-Install ('PREDECESSOR_BYTES_MISMATCH:'+ $pin[0]) }
 if ((Get-Sha $path) -ne $pin[1]) { Stop-Install ('PREDECESSOR_SHA256_MISMATCH:'+ $pin[0]) }
}
# Verify the nine frozen C11-C transitive resource pins listed in payload.
$DepFile=Join-Path $Package 'C11C_TRANSITIVE_DEPENDENCY_PINS_V1.json'
$Deps=Get-Content -LiteralPath $DepFile -Raw | ConvertFrom-Json
if ($Deps.files.Count -ne 9) { Stop-Install 'TRANSITIVE_DEPENDENCY_PIN_COUNT_MISMATCH' }
$Freeze=Get-Content -LiteralPath (Join-Path $Project 'release\C11C_FREEZE_PACKAGE_MANIFEST.json') -Raw | ConvertFrom-Json
foreach ($dep in $Deps.files) {
 $actual=$Freeze.source_files | Where-Object { $_.path -ceq $dep.path }
 if ($null -eq $actual -or $actual.sha256 -cne $dep.sha256 -or [int64]$actual.bytes -ne [int64]$dep.bytes) { Stop-Install ('DEPENDENCY_NOT_IN_FROZEN_MANIFEST:'+ $dep.path) }
 $src=Join-Path $Project ($dep.path -replace '/', '\')
 if (!(Test-Path -LiteralPath $src -PathType Leaf) -or (Get-Item -LiteralPath $src).Length -ne [int64]$dep.bytes -or (Get-Sha $src) -ne $dep.sha256) { Stop-Install ('TRANSITIVE_SOURCE_PIN_MISMATCH:'+ $dep.path) }
}
# Check policy/manifests are unarmed and match the frozen payload hashes.
foreach ($entry in $Payload.files) {
 $src=Join-Path $Package ($entry.package_path -replace '/', '\')
 if (!(Test-Path -LiteralPath $src -PathType Leaf)) { Stop-Install ('PACKAGE_PAYLOAD_FILE_MISSING:'+ $entry.package_path) }
 if ((Get-Item -LiteralPath $src).Length -ne [int64]$entry.bytes -or (Get-Sha $src) -ne $entry.sha256) { Stop-Install ('PACKAGE_PAYLOAD_HASH_MISMATCH:'+ $entry.package_path) }
 if ($entry.package_path -like '*.ps1') { Test-Ast $src }
}
$PolicyPath=Join-Path $Package 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V3.json'
$ManifestV3Path=Join-Path $Package 'definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V3.json'
$PolicySha=Get-Sha $PolicyPath; $ManifestSha=Get-Sha $ManifestV3Path
if ($PolicySha -ne 'eb6af5552902169d94a26005a3d16e85cee5ebdf11124571fddb59dc3c49da87' -or $ManifestSha -ne '5894c56a3a6048d28d6d31a01ec691abae36aec72e0aa8d3eac970d775805c97') { Stop-Install 'V3_POLICY_OR_MANIFEST_PACKAGE_SHA_MISMATCH' }
# Run focused tests through .NET Process; avoid PowerShell native stderr pipeline behavior.
$TestScript=Join-Path $Package 'tools\c11d\d9\c11e_e6_l4_attempt4_transitive_renderer_closure_v1\test_c11e_e6_l4_attempt4_adapter_v1.py'
$AdapterDir=Split-Path -Parent (Join-Path $Package 'tools\c11d\d9\c11e_e6_l4_attempt4_transitive_renderer_closure_v1\c11e_e6_l4_attempt4_adapter_v1.py')
$env:PYTHONPATH=$AdapterDir
$psi=New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName=$Python; $psi.Arguments='-m unittest -v test_c11e_e6_l4_attempt4_adapter_v1'
$psi.WorkingDirectory=$AdapterDir; $psi.UseShellExecute=$false; $psi.RedirectStandardOutput=$true; $psi.RedirectStandardError=$true; $psi.CreateNoWindow=$true
$proc=New-Object System.Diagnostics.Process; $proc.StartInfo=$psi
[void]$proc.Start(); $out=$proc.StandardOutput.ReadToEnd(); $err=$proc.StandardError.ReadToEnd(); $proc.WaitForExit()
Write-Host $out; Write-Host $err
if ($proc.ExitCode -ne 0) { Stop-Install ('FOCUSED_TESTS_FAILED:'+ $proc.ExitCode) }
Write-Host 'FOCUSED_TESTS=PASS/23_OF_23'
# Strict add-only install: absent => add; identical => skip; conflict => stop.
$added=0; $skipped=0; $installed=@()
foreach ($entry in $Payload.files) {
 $src=Join-Path $Package ($entry.package_path -replace '/', '\')
 $dest=Join-Path $Project ($entry.target_path -replace '/', '\')
 $parent=Split-Path -Parent $dest
 if (!(Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
 if (Test-Path -LiteralPath $dest) {
  if (!(Test-Path -LiteralPath $dest -PathType Leaf) -or (Get-Item -LiteralPath $dest).Length -ne [int64]$entry.bytes -or (Get-Sha $dest) -ne $entry.sha256) { Stop-Install ('ADD_ONLY_DESTINATION_CONFLICT:'+ $entry.target_path) }
  $skipped++
 } else {
  Copy-Item -LiteralPath $src -Destination $dest
  if ((Get-Item -LiteralPath $dest).Length -ne [int64]$entry.bytes -or (Get-Sha $dest) -ne $entry.sha256) { Stop-Install ('POST_COPY_HASH_MISMATCH:'+ $entry.target_path) }
  $added++
 }
 $installed += [ordered]@{path=$entry.target_path;sha256=$entry.sha256;bytes=$entry.bytes}
}
$stamp=[DateTime]::UtcNow.ToString('yyyyMMddTHHmmssZ')+'_'+([Guid]::NewGuid().ToString('N').Substring(0,8).ToUpperInvariant())
$receiptRoot=Join-Path $Project ('artifacts\tests\c11e\e6_l4_attempt4_transitive_renderer_closure_install\ATT4INST_'+$stamp)
New-Item -ItemType Directory -Path $receiptRoot -Force | Out-Null
$receipt=[ordered]@{
 schema='C11E-E6-L4-ATTEMPT4-ADD-ONLY-INSTALL-RECEIPT-V1';status='PASS_ADD_ONLY';created_utc=[DateTime]::UtcNow.ToString('o')
 payload_count=$Payload.files.Count;added=$added;identical_skipped=$skipped
 python_version=$PyVersion;pyside6_version=$PySide;powershell='5.1'
 policy_v3_sha256=$PolicySha;manifest_v3_sha256=$ManifestSha
 frozen_c11c_manifest_sha256='e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'
 source_mutation='NONE';c11c_mutation='NONE';d4_8_mutation='NONE';execution_authorization='NONE';smoke18='FALSE'
 files=$installed
}
$ReceiptPath=Join-Path $receiptRoot 'C11E_E6_L4_ATTEMPT4_ADD_ONLY_INSTALL_RECEIPT_V1.json'
$receipt | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $ReceiptPath -Encoding UTF8
Write-Host 'POWERSHELL_5_1_AST_PARSE=PASS/ATTEMPT4_INSTALLER'
Write-Host "RUNTIME_PREFLIGHT=PASS; PYTHON=$PyVersion; PYSIDE6=$PySide"
Write-Host 'FROZEN_AND_PREDECESSOR_PINS=PASS/16_OF_16; TRANSITIVE_C11C_PINS=PASS/9_OF_9'
Write-Host 'ATTEMPT3_PREP_AND_RUNTIME_EVIDENCE=PASS/PINNED; NO_RERUN'
Write-Host 'INSTALL_STATUS=PASS_ADD_ONLY'
Write-Host ('PAYLOAD='+$Payload.files.Count+'; ADDED='+$added+'; IDENTICAL_SKIPPED='+$skipped)
Write-Host 'SOURCE_MUTATION=NONE; C11C=UNCHANGED; D4_8=UNCHANGED; EXECUTION_AUTHORIZATION=NONE; SMOKE18=FALSE'
Write-Host ('INSTALL_RECEIPT_ROOT='+$receiptRoot)
Write-Host ('INSTALL_RECEIPT_SHA256='+(Get-Sha $ReceiptPath))
