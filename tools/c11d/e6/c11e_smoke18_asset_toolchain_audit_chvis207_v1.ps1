[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$ProjectRoot)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2.0
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'WINDOWS_POWERSHELL_51_REQUIRED' }
$Root = [System.IO.Path]::GetFullPath($ProjectRoot)
if (-not (Test-Path -LiteralPath $Root -PathType Container)) { throw 'PROJECT_ROOT_MISSING' }
function Get-FileSha256([string]$Path) {
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $stream = [System.IO.File]::OpenRead($Path)
  try { return ([System.BitConverter]::ToString($sha.ComputeHash($stream))).Replace('-','').ToLowerInvariant() }
  finally { $stream.Dispose(); $sha.Dispose() }
}
function Get-ProjectPath([string]$Relative) {
  $full = [System.IO.Path]::GetFullPath((Join-Path $Root ($Relative -replace '/','\')))
  $rootPrefix = $Root.TrimEnd('\') + '\'
  if (-not $full.StartsWith($rootPrefix,[System.StringComparison]::OrdinalIgnoreCase)) { throw ('PATH_OUTSIDE_PROJECT: '+$Relative) }
  return $full
}
$BindingRel = 'docs/current/e/smoke18/20261218/C11E_SMOKE18_LOOP_AUDIO_SOURCE_PATH_BINDINGS_CHVIS207_V1.json'
$V5Rel = 'docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json'
$BindingPath = Get-ProjectPath $BindingRel
$V5Path = Get-ProjectPath $V5Rel
if (-not (Test-Path -LiteralPath $BindingPath -PathType Leaf)) { throw 'CHVIS207_LOOP_BINDING_REGISTER_MISSING' }
if (-not (Test-Path -LiteralPath $V5Path -PathType Leaf)) { throw 'V5_ROW_IDENTITY_SOURCE_MISSING' }
$Binding = Get-Content -LiteralPath $BindingPath -Raw -Encoding UTF8 | ConvertFrom-Json
$V5Sha = Get-FileSha256 $V5Path
if ($V5Sha -ne [string]$Binding.authority.source_matrix_sha256) { throw 'V5_ROW_IDENTITY_SOURCE_SHA_MISMATCH' }
Write-Host 'CHVIS207_V5_SOURCE_PIN=PASS'
$LoopExpected = 12
$LoopPassed = 0
$LoopFailed = New-Object System.Collections.Generic.List[string]
foreach ($Row in $Binding.rows) {
  foreach ($Asset in $Row.assets) {
    $Path = Get-ProjectPath ([string]$Asset.path)
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { $LoopFailed.Add($Row.row_id+'/'+$Asset.variant+':MISSING'); continue }
    $Info = Get-Item -LiteralPath $Path
    if ([int64]$Info.Length -ne [int64]$Asset.bytes) { $LoopFailed.Add($Row.row_id+'/'+$Asset.variant+':SIZE_MISMATCH'); continue }
    $Actual = Get-FileSha256 $Path
    if ($Actual -ne [string]$Asset.sha256) { $LoopFailed.Add($Row.row_id+'/'+$Asset.variant+':SHA_MISMATCH'); continue }
    $LoopPassed++
    Write-Host ('CHVIS207_LOOP_ASSET=PASS {0} {1} {2}' -f $Row.row_id,$Asset.variant,$Actual)
  }
}
if ($LoopPassed -eq $LoopExpected -and $LoopFailed.Count -eq 0) { Write-Host 'CHVIS207_LOOP_WAV_PATH_BINDINGS=PASS_12/12' }
else { Write-Host ('CHVIS207_LOOP_WAV_PATH_BINDINGS=BLOCKED {0}/12' -f $LoopPassed); foreach($f in $LoopFailed){Write-Host ('LOOP_BLOCKER='+$f)} }
# Revalidate the G4 record only; do not rerun or reopen any accepted review.
$G4Rel = 'artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json'
$G4Path = Get-ProjectPath $G4Rel
$G4Expected = 'bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74'
if (-not (Test-Path -LiteralPath $G4Path -PathType Leaf) -or (Get-FileSha256 $G4Path) -ne $G4Expected) { throw 'G4_RECEIPT_PIN_MISMATCH' }
$G4 = Get-Content -LiteralPath $G4Path -Raw -Encoding UTF8 | ConvertFrom-Json
$G4Challenge = @($G4.challenge_invocation_results)
$G4PngOnly = ($G4.video_encode_invoked -eq $false -and $G4Challenge.Count -eq 18)
foreach ($Invocation in $G4Challenge) {
  if (@($Invocation.png_records).Count -lt 1) { $G4PngOnly = $false }
  if ($Invocation.PSObject.Properties.Name -contains 'mp4_path' -or $Invocation.PSObject.Properties.Name -contains 'video_output_path') { $G4PngOnly = $false }
}
if ($G4PngOnly) { Write-Host 'CHVIS207_G4_CHALLENGE_OUTPUT_TYPE=PNG_CAPTURE_ONLY_VIDEO_ENCODE_FALSE' }
else { Write-Host 'CHVIS207_G4_CHALLENGE_OUTPUT_TYPE=REQUIRES_MANUAL_RECEIPT_REVIEW' }
# Known E4A6/7 CH004 silent anchor: verify identity, but never promote it to current E6 authority.
$Ch004Rel = 'artifacts/tests/c11e/e4a6_reserved_bands_black/RECOVERY_V1_2/CHALLENGE_004_D_BLACK_BANDS_720x1280_30FPS_SILENT.mp4'
$Ch004Expected = '841b03531301c7e70c0e09ce3e9f536241d2072a87792e099ed7a955bef8c52f'
$Ch004Path = Get-ProjectPath $Ch004Rel
if (Test-Path -LiteralPath $Ch004Path -PathType Leaf) {
  $Ch004Sha = Get-FileSha256 $Ch004Path
  if ($Ch004Sha -eq $Ch004Expected) { Write-Host 'CHVIS207_CH004_SILENT_ANCHOR=PASS_HASH_CONDITIONAL_ONLY' }
  else { Write-Host 'CHVIS207_CH004_SILENT_ANCHOR=FAIL_SHA_MISMATCH' }
} else { Write-Host 'CHVIS207_CH004_SILENT_ANCHOR=NOT_PRESENT_IN_ACTIVE_CHECKOUT' }
# Inventory selector-named MP4s without probing stream contents. This is discovery only.
$ArtifactRoot = Join-Path $Root 'artifacts'
$Selectors = @('CHALLENGE_001','CHALLENGE_002','CHALLENGE_004','CHALLENGE_005','CHALLENGE_006','CHALLENGE_007')
$Mp4Candidates = @()
if (Test-Path -LiteralPath $ArtifactRoot -PathType Container) {
  $AllMp4 = Get-ChildItem -LiteralPath $ArtifactRoot -Recurse -File -Filter '*.mp4' -ErrorAction SilentlyContinue
  foreach ($File in $AllMp4) {
    foreach ($Selector in $Selectors) {
      if ($File.FullName.IndexOf($Selector,[System.StringComparison]::OrdinalIgnoreCase) -ge 0) {
        $Mp4Candidates += [pscustomobject]@{Selector=$Selector;Path=$File.FullName.Substring($Root.TrimEnd('\').Length+1);Bytes=$File.Length;Sha256=(Get-FileSha256 $File.FullName)}
      }
    }
  }
}
foreach ($Candidate in $Mp4Candidates) { Write-Host ('CHVIS207_MP4_CANDIDATE={0}|{1}|{2}|{3}' -f $Candidate.Selector,$Candidate.Path,$Candidate.Bytes,$Candidate.Sha256) }
Write-Host ('CHVIS207_CHALLENGE_MP4_CANDIDATE_COUNT={0}' -f $Mp4Candidates.Count)
Write-Host 'CHVIS207_CHALLENGE_SILENT_STREAM_AUTHORITY=BLOCKED_UNTIL_PER_FILE_SILENT_STREAM_RECEIPT'
# Resolve FFprobe as a sibling of the already pinned FFmpeg binary. Never invoke either executable.
$FfmpegRelative = 'C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin\ffmpeg.exe'
$ExpectedFfmpegSha = '05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740'
$FfmpegPath = $FfmpegRelative
if (Test-Path -LiteralPath $FfmpegPath -PathType Leaf) {
  $FfmpegSha = Get-FileSha256 $FfmpegPath
  if ($FfmpegSha -eq $ExpectedFfmpegSha) { Write-Host 'CHVIS207_FFMPEG_BINARY=PASS_PATH_SHA' }
  else { Write-Host ('CHVIS207_FFMPEG_BINARY=FAIL_SHA {0}' -f $FfmpegSha) }
  $FfprobePath = Join-Path (Split-Path -Parent $FfmpegPath) 'ffprobe.exe'
  if (Test-Path -LiteralPath $FfprobePath -PathType Leaf) {
    $FfprobeSha = Get-FileSha256 $FfprobePath
    $FfprobeInfo = [System.Diagnostics.FileVersionInfo]::GetVersionInfo($FfprobePath)
    Write-Host ('CHVIS207_FFPROBE_PATH={0}' -f $FfprobePath)
    Write-Host ('CHVIS207_FFPROBE_BYTES={0}' -f (Get-Item -LiteralPath $FfprobePath).Length)
    Write-Host ('CHVIS207_FFPROBE_SHA256={0}' -f $FfprobeSha)
    Write-Host ('CHVIS207_FFPROBE_FILEVERSION={0}' -f $FfprobeInfo.FileVersion)
    Write-Host ('CHVIS207_FFPROBE_PRODUCTVERSION={0}' -f $FfprobeInfo.ProductVersion)
    Write-Host 'CHVIS207_FFPROBE_BINARY=FOUND_NOT_INVOKED_VERSION_ATTESTATION_PENDING'
  } else { Write-Host 'CHVIS207_FFPROBE_BINARY=MISSING' }
} else { Write-Host 'CHVIS207_FFMPEG_BINARY=NOT_FOUND_AT_HISTORICAL_PINNED_PATH' }
# Output-root check only; no directory is created.
$OutputRootRel = 'artifacts/tests/c11e/e6_g5_smoke18/SMOKE18_G5_CHVIS207_HISTORICAL_D_FIXTURE_20261218_V2'
$OutputRootPath = Get-ProjectPath $OutputRootRel
if (Test-Path -LiteralPath $OutputRootPath) { Write-Host 'CHVIS207_OUTPUT_ROOT=BLOCKED_ALREADY_EXISTS' }
else { Write-Host 'CHVIS207_OUTPUT_ROOT=PASS_ABSENT' }
Write-Host 'G5_EXECUTION=NOT_AUTHORIZED_NOT_RUN'
Write-Host 'PROJECT_WRITES=0'
Write-Host 'RUNTIME_INVOCATIONS=D3=0; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; VIDEO_ENCODE=0; GODOT=0; DISPATCH=0'
