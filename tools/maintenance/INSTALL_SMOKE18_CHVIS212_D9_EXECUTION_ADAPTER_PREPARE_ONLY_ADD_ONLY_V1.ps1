[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$PackageZip,
 [Parameter(Mandatory=$true)][string]$ProjectRoot,
 [Parameter(Mandatory=$true)][ValidateSet('ValidateOnly','Apply')][string]$Mode
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version 2.0
if($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1){throw 'WINDOWS_POWERSHELL_51_REQUIRED'}
Add-Type -AssemblyName System.IO.Compression.FileSystem
function Get-Sha256Bytes([byte[]]$Bytes){$s=[Security.Cryptography.SHA256]::Create();try{return ([BitConverter]::ToString($s.ComputeHash($Bytes))).Replace('-','').ToLowerInvariant()}finally{$s.Dispose()}}
function Get-Sha256File([string]$Path){$s=[Security.Cryptography.SHA256]::Create();$f=[IO.File]::OpenRead($Path);try{return ([BitConverter]::ToString($s.ComputeHash($f))).Replace('-','').ToLowerInvariant()}finally{$f.Dispose();$s.Dispose()}}
function Assert-WithinRoot([string]$Root,[string]$Path){$r=[IO.Path]::GetFullPath($Root).TrimEnd('\')+'\';$p=[IO.Path]::GetFullPath($Path);if(-not $p.StartsWith($r,[StringComparison]::OrdinalIgnoreCase)){throw ('DESTINATION_OUTSIDE_PROJECT_ROOT: '+$p)};return $p}
$Tokens=$null;$ParseErrors=$null
[void][System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path,[ref]$Tokens,[ref]$ParseErrors)
if($ParseErrors.Count -gt 0){$ParseErrors|Format-List;throw 'CHVIS212_EXTERNAL_INSTALLER_AST_PARSE_FAILED'}
$ProjectRoot=[IO.Path]::GetFullPath($ProjectRoot)
$ExpectedRoot='C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
if(-not $ProjectRoot.Equals($ExpectedRoot,[StringComparison]::OrdinalIgnoreCase)){throw 'ACTIVE_CHECKOUT_PATH_MISMATCH'}
if(-not(Test-Path -LiteralPath $ProjectRoot -PathType Container)){throw 'PROJECT_ROOT_MISSING'}
if(-not(Test-Path -LiteralPath $PackageZip -PathType Leaf)){throw 'PACKAGE_ZIP_MISSING'}
$z=[IO.Compression.ZipFile]::OpenRead($PackageZip)
$added=@()
try{
 $me=$z.GetEntry('CHVIS212_PACKAGE_MANIFEST.json');if($null -eq $me){throw 'PACKAGE_MANIFEST_MISSING'}
 $ms=New-Object IO.MemoryStream;$es=$me.Open();try{$es.CopyTo($ms);$manifestBytes=$ms.ToArray()}finally{$es.Dispose();$ms.Dispose()}
 $m=([Text.Encoding]::UTF8.GetString($manifestBytes))|ConvertFrom-Json
 if($m.schema -ne 'C11E-ADD-ONLY-OVERLAY-PACKAGE-V1' -or $m.package_id -ne 'SMOKE18_CHVIS212_D9_EXECUTION_ADAPTER_PREPARE_ONLY_ADD_ONLY_V1'){throw 'PACKAGE_ID_OR_SCHEMA_MISMATCH'}
 if($m.baseline_snapshot_sha256 -ne 'ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e'){throw 'BASELINE_PIN_MISMATCH'}
 foreach($pin in $m.protected_source_pins){$p=Join-Path $ProjectRoot ($pin.path -replace '/','\');if(-not(Test-Path -LiteralPath $p -PathType Leaf)){throw ('PROTECTED_SOURCE_MISSING: '+$pin.path)};if((Get-Sha256File $p) -ne $pin.sha256){throw ('PROTECTED_SOURCE_PIN_MISMATCH: '+$pin.path)}}
 $missing=0;$identical=0;$payloads=@()
 foreach($item in $m.payloads){
  if(-not($item.path -is [string]) -or [string]::IsNullOrWhiteSpace($item.path)){throw 'INVALID_PAYLOAD_PATH'}
  if($item.path.Contains(':') -or $item.path.StartsWith('/') -or ($item.path -split '/') -contains '..' -or $item.path.Contains('\')){throw ('UNSAFE_RELATIVE_PATH: '+$item.path)}
  $entry=$z.GetEntry('payload/'+$item.path);if($null -eq $entry){throw ('PAYLOAD_ENTRY_MISSING: '+$item.path)}
  $stream=$entry.Open();$buffer=New-Object IO.MemoryStream;try{$stream.CopyTo($buffer);$bytes=$buffer.ToArray()}finally{$stream.Dispose();$buffer.Dispose()}
  if($bytes.Length -ne [int64]$item.bytes -or (Get-Sha256Bytes $bytes) -ne $item.sha256){throw ('PAYLOAD_INTEGRITY_MISMATCH: '+$item.path)}
  $dest=Assert-WithinRoot $ProjectRoot (Join-Path $ProjectRoot ($item.path -replace '/','\'))
  if($dest.Length -gt [int]$m.max_destination_path_chars){throw ('PATH_BUDGET_EXCEEDED: '+$item.path)}
  if(Test-Path -LiteralPath $dest -PathType Leaf){if((Get-Sha256File $dest) -ne $item.sha256){throw ('ADD_ONLY_COLLISION_DIFFERENT_CONTENT: '+$item.path)};$identical++}
  elseif(Test-Path -LiteralPath $dest){throw ('DESTINATION_EXISTS_NOT_FILE: '+$item.path)}else{$missing++}
  $payloads+= [pscustomobject]@{Path=$item.path;Destination=$dest;Bytes=$bytes;Sha256=$item.sha256}
 }
 if($payloads.Count -ne [int]$m.payload_count){throw 'PAYLOAD_COUNT_MISMATCH'}
 # Verify the packaged installer parses as PowerShell 5.1 source without executing it.
 $packaged=$payloads|Where-Object{$_.Path -eq 'tools/maintenance/INSTALL_SMOKE18_CHVIS212_D9_EXECUTION_ADAPTER_PREPARE_ONLY_ADD_ONLY_V1.ps1'}|Select-Object -First 1
 if($null -eq $packaged){throw 'PACKAGED_INSTALLER_MISSING'}
 $packagedText=[Text.Encoding]::UTF8.GetString($packaged.Bytes)
 $pt=$null;$pe=$null
 [void][System.Management.Automation.Language.Parser]::ParseInput($packagedText,[ref]$pt,[ref]$pe)
 if($pe.Count -gt 0){$pe|Format-List;throw 'CHVIS212_PACKAGED_INSTALLER_AST_PARSE_FAILED'}
 if((Get-Sha256Bytes ([Text.Encoding]::UTF8.GetBytes([IO.File]::ReadAllText($MyInvocation.MyCommand.Path)))) -ne $packaged.Sha256){throw 'EXTERNAL_PACKAGED_INSTALLER_BYTES_DIFFER'}
 if($Mode -eq 'ValidateOnly'){Write-Host ('CHVIS212_VALIDATE_ONLY=PASS_READY_TO_ADD {0} missing; {1} identical; WRITES=0' -f $missing,$identical);Write-Host 'CHVIS212_RUNTIME=NOT_INVOKED';return}
 foreach($p in $payloads){
  if(Test-Path -LiteralPath $p.Destination -PathType Leaf){continue}
  $parent=[IO.Path]::GetDirectoryName($p.Destination)
  if(-not(Test-Path -LiteralPath $parent -PathType Container)){[void][IO.Directory]::CreateDirectory($parent)}
  if(Test-Path -LiteralPath $p.Destination){throw ('RACE_COLLISION_STOP: '+$p.Path)}
  [IO.File]::WriteAllBytes($p.Destination,$p.Bytes)
  $added+=,$p.Destination
  if((Get-Sha256File $p.Destination) -ne $p.Sha256){throw ('POSTWRITE_SHA256_MISMATCH: '+$p.Path)}
 }
 $newCount=$added.Count
 if($newCount -gt 0){Write-Host ('CHVIS212_APPLY=PASS_ADDED {0}; IDENTICAL_BEFORE={1}' -f $newCount,$identical)}else{Write-Host ('CHVIS212_APPLY=PASS_ALREADY_INSTALLED_IDENTICAL {0}/{0} new=0' -f $payloads.Count)}
 Write-Host 'CHVIS212_RUNTIME=NOT_INVOKED'
}catch{
 foreach($p in $added){if(Test-Path -LiteralPath $p -PathType Leaf){Remove-Item -LiteralPath $p -Force}}
 throw
}finally{$z.Dispose()}
