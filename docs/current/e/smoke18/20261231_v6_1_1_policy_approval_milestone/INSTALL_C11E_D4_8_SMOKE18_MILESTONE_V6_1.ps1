[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][ValidateSet('Prepare','Apply')][string]$Mode,
    [Parameter(Mandatory=$true)][string]$ProjectRoot,
    [Parameter(Mandatory=$true)][string]$PackageRoot
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2.0

function Get-Sha256([string]$Path) {
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Assert-Equal([string]$Actual, [string]$Expected, [string]$Name) {
    if ($Actual -cne $Expected) { throw "$Name mismatch: expected $Expected; got $Actual" }
}

$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
$PackageRoot = [IO.Path]::GetFullPath($PackageRoot)
if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) { throw 'PROJECT_ROOT_MISSING' }
if (-not (Test-Path -LiteralPath $PackageRoot -PathType Container)) { throw 'PACKAGE_ROOT_MISSING' }
$manifestPath = Join-Path $PackageRoot 'PACKAGE_MANIFEST_V1.json'
if (-not (Test-Path -LiteralPath $manifestPath -PathType Leaf)) { throw 'PACKAGE_MANIFEST_MISSING' }
$manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($manifest.schema -cne 'C11E-D4-8-SMOKE18-MILESTONE-V6-1-PACKAGE-MANIFEST-V1') { throw 'MANIFEST_SCHEMA_MISMATCH' }
if ($manifest.status -cne 'DOCUMENTATION_ONLY_ADD_ONLY_NO_RUNNER') { throw 'MANIFEST_STATUS_MISMATCH' }
$installRelative = [string]$manifest.install_root
if ([IO.Path]::IsPathRooted($installRelative) -or $installRelative.Contains('..')) { throw 'UNSAFE_INSTALL_ROOT' }
$destinationRoot = [IO.Path]::GetFullPath((Join-Path $ProjectRoot $installRelative))
if (-not $destinationRoot.StartsWith($ProjectRoot.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'DESTINATION_ESCAPES_PROJECT' }

# Protected source pins: read-only verification only.
$d48 = Join-Path $ProjectRoot 'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'
$c11c = Join-Path $ProjectRoot 'release/C11C_FREEZE_PACKAGE_MANIFEST.json'
if (-not (Test-Path -LiteralPath $d48 -PathType Leaf)) { throw 'D4_8_V2_MISSING' }
if (-not (Test-Path -LiteralPath $c11c -PathType Leaf)) { throw 'C11C_FREEZE_MANIFEST_MISSING' }
Assert-Equal (Get-Sha256 $d48) '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07' 'D4_8_V2_SHA256'
Assert-Equal (Get-Sha256 $c11c) 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953' 'C11C_FREEZE_SHA256'

$created = 0; $reused = 0; $planned = @()
foreach ($entry in $manifest.files) {
    $name = [string]$entry.path
    if ([IO.Path]::IsPathRooted($name) -or $name.Contains('..') -or $name.Contains('\') -or $name.Contains('/')) { throw "UNSAFE_PACKAGE_MEMBER: $name" }
    $source = Join-Path $PackageRoot $name
    if (-not (Test-Path -LiteralPath $source -PathType Leaf)) { throw "PACKAGE_MEMBER_MISSING: $name" }
    $sourceHash = Get-Sha256 $source
    Assert-Equal $sourceHash ([string]$entry.sha256) "PACKAGE_MEMBER_SHA256:$name"
    $bytes = (Get-Item -LiteralPath $source).Length
    if ($bytes -ne [int64]$entry.bytes) { throw "PACKAGE_MEMBER_SIZE:$name" }
    if ($name.EndsWith('.json')) { Get-Content -LiteralPath $source -Raw -Encoding UTF8 | ConvertFrom-Json | Out-Null }
    $destination = Join-Path $destinationRoot $name
    if (Test-Path -LiteralPath $destination -PathType Leaf) {
        Assert-Equal (Get-Sha256 $destination) $sourceHash "ADD_ONLY_COLLISION:$name"
        $reused++
        $state = 'IDENTICAL_REUSE'
    } elseif (Test-Path -LiteralPath $destination) {
        throw "DESTINATION_NOT_FILE:$name"
    } else {
        $created++
        $state = 'ADD_ONLY_NEW'
    }
    $planned += [pscustomobject]@{ path=$name; state=$state; sha256=$sourceHash; bytes=$bytes }
}
if ($Mode -eq 'Prepare') {
    Write-Output "MILESTONE_V6_1_PREPARE=PASS_NO_PROJECT_WRITES;FILES=$($manifest.files.Count);ADD_ONLY_NEW=$created;IDENTICAL_REUSE=$reused;D4_8_V2=PASS;C11C_FREEZE=PASS;PROJECT_WRITES=0;PROCESS_ATTEMPTS=0;RUNTIME=0;MEDIA=FALSE;RELEASE_AUTHORITY=NONE"
    $planned | Format-Table -AutoSize | Out-String | Write-Output
    exit 0
}

if (-not (Test-Path -LiteralPath $destinationRoot -PathType Container)) {
    New-Item -ItemType Directory -Path $destinationRoot -Force | Out-Null
}
foreach ($item in $planned) {
    if ($item.state -eq 'ADD_ONLY_NEW') {
        $src = Join-Path $PackageRoot $item.path
        $dst = Join-Path $destinationRoot $item.path
        if (Test-Path -LiteralPath $dst) { throw "RACE_COLLISION:$($item.path)" }
        [IO.File]::WriteAllBytes($dst, [IO.File]::ReadAllBytes($src))
        Assert-Equal (Get-Sha256 $dst) $item.sha256 "POSTWRITE_SHA256:$($item.path)"
    }
}
Write-Output "MILESTONE_V6_1_APPLY=PASS_DOCUMENTATION_ONLY;FILES=$($manifest.files.Count);ADD_ONLY_CREATED=$created;ADD_ONLY_REUSED=$reused;REPLACEMENTS=0;PROJECT_SOURCE_MUTATIONS=0;PROCESS_ATTEMPTS=0;RUNTIME=0;GODOT=0;FFMPEG=0;FFPROBE=0;MEDIA_FOUNDATION=0;AUDIO=0;PCM=0;MUX=0;MEDIA=FALSE;G5=NOT_AUTHORIZED;E6=0/18;RELEASE_AUTHORITY=NONE"
Write-Output "DESTINATION=$destinationRoot"
