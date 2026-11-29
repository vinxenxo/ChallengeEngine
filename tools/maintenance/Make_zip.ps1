# ============================================================================
# ChallengeEngine - AI work snapshot builder
# Version: AI_WORK_SNAPSHOT_V3 (2026-11-29)
# Replaces AI_WORK_SNAPSHOT_V2 source pinned at SHA-256:
# 1bdc5fb18adefedd3c8fe18a44624eed9581ea99d363d6b72a8bbb41e7d7ca7c
#
# Purpose:
#   Create a review-ready, hash-indexed snapshot for engineering continuity.
#   This is a snapshot builder, NOT an installer, project mutator, or renderer.
#
# Safety:
#   - Writes output only beside the checkout (or to an explicit external folder).
#   - Does not call Git, Godot, FFmpeg, FFprobe, or any external process.
#   - Does not modify project files.
#   - Preserves the C11-C freeze manifest and D4.8 V2 by exact SHA checks.
#   - Includes project text/source/docs/tests/receipts/logs/manifests.
#   - Hash-inventories all scoped C11-E artifact media, but embeds only six
#     pinned representative MP4/WAV samples by default (two per family).
#   - Full media embedding requires explicit -MediaMode AllScoped and a larger
#     explicit -MaxSnapshotSizeMB; the safe default is Representative / 256 MB.
#   - Excludes credentials, caches, Git internals, nested archives and scratch.
# ============================================================================

[CmdletBinding()]
param(
    [string]$SourceRoot = '',
    [string]$OutputDirectory = '',
    [ValidateSet('Representative', 'None', 'AllScoped')]
    [string]$MediaMode = 'Representative',
    [ValidateRange(32, 8192)]
    [int]$MaxSnapshotSizeMB = 256
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# Six deterministic media samples, selected from the 2026-11-29 repository
# inventory. These are engineering reference examples, NOT Smoke18 outputs.
# Full SHA-256 values are calculated from the live checkout on every run.
$script:RepresentativeMediaPaths = @(
    'artifacts/tests/c11e/e4a_d_composited_av_review/run_20261106t070808z-62f31f9c/challenge_004_d_composited_challenge_004_with_audio_a.mp4',
    'artifacts/tests/c11e/e4a_d_composited_av_review/run_20261106t070808z-62f31f9c/a_raw.wav',
    'artifacts/tests/c11e/e4b_loop22_av/l22_191801_27abf3/delivery_av/invisible_forces/a/l22_191801_27abf3_r25_a_av_720.mp4',
    'artifacts/tests/c11e/e4b_loop22_av/l22_191801_27abf3/native_audio/invisible_forces/a/l22_191801_27abf3_r25_a_native_44100.wav',
    'artifacts/production/c11e/e4c-sac-t1-57fdf44b/native_source/saccade/visualdrill_saccade_seed_12345_t1_constant_s075/visualdrill_saccade_seed_12345_t1_constant_s075.mp4',
    'artifacts/production/c11e/e4c-sac-t1-57fdf44b/qualification/family_music_a_seed_840001.wav'
)

function Write-Count {
    param([hashtable]$Counts, [string]$Key)
    if (-not $Counts.ContainsKey($Key)) { $Counts[$Key] = 0 }
    $Counts[$Key] = [int]$Counts[$Key] + 1
}

function Get-Sha256File {
    param([Parameter(Mandatory = $true)][string]$Path)
    $stream = $null
    $sha = $null
    try {
        $stream = [System.IO.File]::Open($Path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::Read)
        $sha = [System.Security.Cryptography.SHA256]::Create()
        return ([BitConverter]::ToString($sha.ComputeHash($stream))).Replace('-', '').ToLowerInvariant()
    }
    finally {
        if ($null -ne $stream) { $stream.Dispose() }
        if ($null -ne $sha) { $sha.Dispose() }
    }
}

function Get-Sha256Stream {
    param([Parameter(Mandatory = $true)][System.IO.Stream]$Stream)
    $sha = $null
    try {
        $sha = [System.Security.Cryptography.SHA256]::Create()
        return ([BitConverter]::ToString($sha.ComputeHash($Stream))).Replace('-', '').ToLowerInvariant()
    }
    finally {
        if ($null -ne $sha) { $sha.Dispose() }
    }
}

function Get-RelativePath {
    param([string]$Root, [string]$FullPath)
    $relative = $FullPath.Substring($Root.Length)
    while ($relative.StartsWith('\') -or $relative.StartsWith('/')) {
        $relative = $relative.Substring(1)
    }
    return $relative.Replace('\', '/')
}

function Test-BlockedDirectoryName {
    param([string]$Name)
    $blocked = @(
        '.git', '.godot', '.mono', '.import', '.vscode', '.idea', '.vs', '.ssh', '.aws', '.azure', '.gnupg',
        '.venv', 'venv', 'env', '__pycache__', '.pytest_cache', '.mypy_cache',
        '.ruff_cache', 'node_modules', 'bin', 'obj', 'coverage'
    )
    return ($blocked -contains $Name.ToLowerInvariant())
}

function Get-FileDecision {
    param(
        [string]$RelativePath,
        [string]$Name,
        [string]$Extension
    )

    $rel = $RelativePath.ToLowerInvariant()
    $nameLower = $Name.ToLowerInvariant()
    $ext = $Extension.ToLowerInvariant()

    if ($nameLower -eq '.env' -or (($nameLower.StartsWith('.env.')) -and $nameLower -notin @('.env.example', '.env.sample'))) {
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'environment_secret' }
    }
    if ($nameLower -match '(^|[._-])(secrets?|credentials?|passwords?|tokens?)([._-]|$)' -or
        $nameLower -match '^(id_rsa|id_ed25519)(\.|$)') {
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'credential_named_file' }
    }
    if ($ext -in @('.pem', '.pfx', '.p12', '.key', '.kdbx', '.sqlite', '.db', '.pyc', '.pyo', '.pyd', '.exe', '.dll', '.so', '.dylib', '.class', '.jar')) {
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'binary_or_secret_extension' }
    }
    if ($nameLower -in @('.ds_store', 'thumbs.db', 'desktop.ini', 'consolehost_history.txt')) {
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'operating_system_noise' }
    }
    if ($nameLower -like 'crash*.log' -or $nameLower -like 'mono_crash.*.json') {
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'crash_dump' }
    }
    if ($ext -in @('.zip', '.7z', '.rar', '.tar', '.gz', '.xz', '.bz2', '.whl')) {
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'nested_archive' }
    }
    if ($ext -in @('.tmp', '.temp', '.swp', '.swo', '.bak', '.old', '.orig')) {
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'temporary_or_backup' }
    }

    $mediaExtensions = @('.mp4', '.wav', '.png', '.jpg', '.jpeg', '.webp', '.gif', '.avi', '.mov', '.mp3', '.m4a', '.aac', '.flac', '.ogg', '.pcm')
    if ($mediaExtensions -contains $ext) {
        $underC11EArtifacts = (
            $rel.StartsWith('artifacts/production/c11e/') -or
            $rel.StartsWith('artifacts/tests/c11e/') -or
            $rel.StartsWith('artifacts/evidence/smoke18/')
        )
        $relevantPath = ($rel -match '(c11e|e4c|e6|l4|lseq|smoke18|loop|drill|challenge)')
        if ($underC11EArtifacts -and $relevantPath) {
            $includeBytes = ($ext -in @('.mp4', '.wav'))
            if ($includeBytes) {
                $normalizedMediaPath = $RelativePath.Replace('\', '/').ToLowerInvariant()
                $isRepresentative = ($script:RepresentativeMediaPaths -contains $normalizedMediaPath)
                if ($MediaMode -eq 'AllScoped') {
                    return [pscustomobject]@{ Include = $true; Inventory = $true; Category = 'c11e_media_full'; Reason = 'explicit_all_scoped_c11e_mp4_wav' }
                }
                if (($MediaMode -eq 'Representative') -and $isRepresentative) {
                    $sampleFamily = 'unknown'
                    if ($normalizedMediaPath -match '/e4a_|/challenge') { $sampleFamily = 'challenge' }
                    elseif ($normalizedMediaPath -match '/e4b_|/loop') { $sampleFamily = 'loop' }
                    elseif ($normalizedMediaPath -match '/e4c[-_]|drill') { $sampleFamily = 'drill' }
                    return [pscustomobject]@{ Include = $true; Inventory = $true; Category = 'c11e_media_sample'; Reason = ('pinned_representative_sample_' + $sampleFamily) }
                }
                $reason = 'scoped_c11e_mp4_wav_inventory_only'
                if ($MediaMode -eq 'Representative') { $reason = 'scoped_c11e_mp4_wav_omitted_sampled_out' }
                return [pscustomobject]@{ Include = $false; Inventory = $true; Category = 'media_inventory_only'; Reason = $reason }
            }
            return [pscustomobject]@{ Include = $false; Inventory = $true; Category = 'media_inventory_only'; Reason = 'scoped_artifact_visual_or_secondary_media_hash_only' }
        }
        $underC11EVisualDocs = (
            $rel.StartsWith('docs/history/c11e/') -or
            $rel.StartsWith('docs/evidence/c11e/') -or
            $rel.StartsWith('docs/current/e/c11e/') -or
            $rel.StartsWith('docs/current/e/smoke18/')
        )
        if ($underC11EVisualDocs -and $relevantPath -and $ext -in @('.png', '.jpg', '.jpeg', '.webp', '.gif')) {
            return [pscustomobject]@{ Include = $true; Inventory = $false; Category = 'c11e_visual_reference'; Reason = 'scoped_documentation_visual_reference' }
        }
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'media_outside_smoke18_scope' }
    }

    if ($ext -in @('.ttf', '.otf')) {
        if ($rel.StartsWith('assets/fonts/')) {
            return [pscustomobject]@{ Include = $true; Inventory = $false; Category = 'project_runtime_asset'; Reason = 'canonical_project_font' }
        }
        return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'font_outside_canonical_assets' }
    }

    $allowedExtensions = @(
        '.md', '.markdown', '.txt', '.rst', '.adoc', '.json', '.jsonc', '.json5', '.jsonl',
        '.yaml', '.yml', '.toml', '.ini', '.cfg', '.conf', '.xml', '.xsd', '.xslt',
        '.csv', '.tsv', '.sha256', '.sha1', '.log', '.py', '.pyi', '.ps1', '.psm1', '.psd1',
        '.bat', '.cmd', '.sh', '.bash', '.zsh', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx',
        '.html', '.htm', '.css', '.scss', '.sql', '.gd', '.gdscript', '.gdshader', '.tres',
        '.tscn', '.godot', '.cs', '.csproj', '.sln', '.props', '.targets', '.resx', '.svg',
        '.po', '.pot', '.uid', '.import', '.lock', '.editorconfig'
    )
    $allowedExtensionless = @('readme', 'license', 'licence', 'notice', 'dockerfile', 'makefile', 'procfile', '.gitignore', '.gitattributes', '.dockerignore', '.env.example', '.env.sample')
    if (($allowedExtensions -contains $ext) -or ($allowedExtensionless -contains $nameLower)) {
        return [pscustomobject]@{ Include = $true; Inventory = $false; Category = 'project_text_source_or_evidence'; Reason = 'included' }
    }

    return [pscustomobject]@{ Include = $false; Inventory = $false; Category = 'excluded'; Reason = 'unsupported_binary_or_extension' }
}

function Add-ZipBytes {
    param(
        [object]$Archive,
        [string]$EntryName,
        [byte[]]$Bytes
    )
    $entry = $Archive.CreateEntry($EntryName, [System.IO.Compression.CompressionLevel]::Optimal)
    $stream = $null
    try {
        $stream = $entry.Open()
        $stream.Write($Bytes, 0, $Bytes.Length)
    }
    finally {
        if ($null -ne $stream) { $stream.Dispose() }
    }
}

function Add-ZipFile {
    param(
        [object]$Archive,
        [pscustomobject]$Record
    )
    $level = [System.IO.Compression.CompressionLevel]::Optimal
    if ($Record.category -in @('c11e_media_sample', 'c11e_media_full')) {
        if ([System.IO.Path]::GetExtension($Record.relative_path).ToLowerInvariant() -eq '.mp4') {
            $level = [System.IO.Compression.CompressionLevel]::NoCompression
        }
        else {
            $level = [System.IO.Compression.CompressionLevel]::Optimal
        }
    }
    $entry = $Archive.CreateEntry($Record.relative_path, $level)
    $utc = (Get-Item -LiteralPath $Record.full_path).LastWriteTimeUtc
    if ($utc.Year -lt 1980) { $utc = [datetime]::SpecifyKind([datetime]'1980-01-01T00:00:00', [DateTimeKind]::Utc) }
    if ($utc.Year -gt 2107) { $utc = [datetime]::SpecifyKind([datetime]'2107-12-31T23:59:58', [DateTimeKind]::Utc) }
    $entry.LastWriteTime = [System.DateTimeOffset]::new($utc)
    $fileStream = $null
    $entryStream = $null
    try {
        $fileStream = [System.IO.File]::Open($Record.full_path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::Read)
        $entryStream = $entry.Open()
        $fileStream.CopyTo($entryStream)
    }
    finally {
        if ($null -ne $entryStream) { $entryStream.Dispose() }
        if ($null -ne $fileStream) { $fileStream.Dispose() }
    }
}

$tempArchive = $null
$tempSidecar = $null
$tempReceipt = $null

try {
    if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) {
        throw 'REQUIRES_WINDOWS_POWERSHELL_5_1'
    }

    $tokens = $null
    $parseErrors = $null
    [void][System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path, [ref]$tokens, [ref]$parseErrors)
    if ($parseErrors.Count -gt 0) {
        $messages = ($parseErrors | ForEach-Object { $_.Message }) -join ' | '
        throw ('MAKE_ZIP_AST_PARSE_FAILED:{0}' -f $messages)
    }
    Write-Host 'POWERSHELL_51_AST_PARSE=PASS/MAKE_ZIP_AI_WORK_SNAPSHOT_V3' -ForegroundColor Green

    if ([string]::IsNullOrWhiteSpace($SourceRoot)) {
        $SourceRoot = Join-Path $PSScriptRoot '..\..'
    }
    $sourceResolved = (Resolve-Path -LiteralPath $SourceRoot -ErrorAction Stop).Path
    $source = [System.IO.Path]::GetFullPath($sourceResolved).TrimEnd([char[]]@('\', '/'))
    if (-not [System.IO.Directory]::Exists($source)) { throw 'SOURCE_ROOT_NOT_A_DIRECTORY' }
    if ($MaxSnapshotSizeMB -lt 32 -or $MaxSnapshotSizeMB -gt 8192) { throw 'MAX_SNAPSHOT_SIZE_MB_OUT_OF_RANGE' }

    $requiredFiles = @(
        'project.godot',
        'AGENTS.md',
        '.continue/rules/CONTINUE.md',
        'release/C11C_FREEZE_PACKAGE_MANIFEST.json',
        'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json',
        'tools/maintenance/Make_zip.ps1'
    )
    foreach ($relative in $requiredFiles) {
        $requiredPath = Join-Path $source ($relative.Replace('/', '\'))
        if (-not (Test-Path -LiteralPath $requiredPath -PathType Leaf)) {
            throw ('REQUIRED_CONTEXT_FILE_MISSING:{0}' -f $relative)
        }
    }

    $output = $OutputDirectory
    if ([string]::IsNullOrWhiteSpace($output)) {
        $output = [System.IO.Directory]::GetParent($source).FullName
    }
    $output = [System.IO.Path]::GetFullPath((Resolve-Path -LiteralPath $output -ErrorAction Stop).Path).TrimEnd([char[]]@('\', '/'))
    if ($output.StartsWith($source + '\', [System.StringComparison]::OrdinalIgnoreCase) -or $output -eq $source) {
        throw 'OUTPUT_DIRECTORY_MUST_BE_OUTSIDE_CHECKOUT'
    }

    $protected = @{
        'release/C11C_FREEZE_PACKAGE_MANIFEST.json' = 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'
        'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json' = '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07'
    }

    $included = New-Object 'System.Collections.Generic.List[object]'
    $mediaInventory = New-Object 'System.Collections.Generic.List[object]'
    $excludedCounts = @{}
    $memberNames = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::OrdinalIgnoreCase)
    $directoryStack = New-Object 'System.Collections.Generic.Stack[string]'
    $directoryStack.Push($source)
    $scannedFiles = 0
    $reparseSkipped = 0
    $pathLimitSkips = New-Object 'System.Collections.Generic.List[string]'

    while ($directoryStack.Count -gt 0) {
        $currentDirectory = $directoryStack.Pop()

        foreach ($childDirectory in [System.IO.Directory]::GetDirectories($currentDirectory)) {
            $directoryName = [System.IO.Path]::GetFileName($childDirectory)
            if (Test-BlockedDirectoryName -Name $directoryName) {
                Write-Count -Counts $excludedCounts -Key ('directory:' + $directoryName.ToLowerInvariant())
                continue
            }
            $directoryRelative = (Get-RelativePath -Root $source -FullPath $childDirectory).ToLowerInvariant()
            if ($childDirectory.Length -gt 240) {
                $pathLimitSkips.Add(('directory:{0}' -f (Get-RelativePath -Root $source -FullPath $childDirectory)))
                Write-Count -Counts $excludedCounts -Key 'full_path_over_240_skipped'
                continue
            }
            if ($directoryRelative -eq 'artifacts/scratch' -or $directoryRelative.StartsWith('artifacts/scratch/')) {
                Write-Count -Counts $excludedCounts -Key 'directory:artifacts_scratch'
                continue
            }
            if ($directoryRelative -eq 'artifacts/tmp' -or $directoryRelative.StartsWith('artifacts/tmp/')) {
                Write-Count -Counts $excludedCounts -Key 'directory:artifacts_tmp'
                continue
            }
            $dirAttributes = [System.IO.File]::GetAttributes($childDirectory)
            if (($dirAttributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
                $reparseSkipped++
                Write-Count -Counts $excludedCounts -Key 'reparse_point_directory'
                continue
            }
            $directoryStack.Push($childDirectory)
        }

        foreach ($filePath in [System.IO.Directory]::GetFiles($currentDirectory)) {
            $scannedFiles++
            if ($filePath.Length -gt 240) {
                $pathLimitSkips.Add(('file:{0}' -f (Get-RelativePath -Root $source -FullPath $filePath)))
                Write-Count -Counts $excludedCounts -Key 'full_path_over_240_skipped'
                continue
            }
            $attributes = [System.IO.File]::GetAttributes($filePath)
            if (($attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
                $reparseSkipped++
                Write-Count -Counts $excludedCounts -Key 'reparse_point_file'
                continue
            }
            $relativePath = Get-RelativePath -Root $source -FullPath $filePath
            if ([string]::IsNullOrWhiteSpace($relativePath) -or $relativePath.StartsWith('../') -or $relativePath.StartsWith('..\')) {
                throw ('UNSAFE_RELATIVE_PATH:{0}' -f $relativePath)
            }
            $fileName = [System.IO.Path]::GetFileName($filePath)
            $extension = [System.IO.Path]::GetExtension($fileName)
            $decision = Get-FileDecision -RelativePath $relativePath -Name $fileName -Extension $extension
            if ($decision.Inventory) {
                $mediaSha = Get-Sha256File -Path $filePath
                $mediaLength = (Get-Item -LiteralPath $filePath).Length
                $mediaInventory.Add([pscustomobject]@{
                    relative_path = $relativePath
                    extension = $extension.ToLowerInvariant()
                    bytes = [long]$mediaLength
                    sha256 = $mediaSha
                    included_in_zip = [bool]$decision.Include
                    treatment = $decision.Reason
                })
                if ($decision.Include) {
                    $record = [pscustomobject]@{
                        full_path = $filePath
                        relative_path = $relativePath
                        bytes = [long]$mediaLength
                        sha256 = $mediaSha
                        category = $decision.Category
                    }
                    if (-not $memberNames.Add($relativePath)) { throw ('CASE_INSENSITIVE_MEMBER_COLLISION:{0}' -f $relativePath) }
                    $included.Add($record)
                }
                else {
                    Write-Count -Counts $excludedCounts -Key $decision.Reason
                }
                continue
            }
            if (-not $decision.Include) {
                Write-Count -Counts $excludedCounts -Key $decision.Reason
                continue
            }
            $fileInfo = Get-Item -LiteralPath $filePath
            if ($fileInfo.Length -gt 100MB) {
                Write-Count -Counts $excludedCounts -Key 'text_source_over_100mb'
                continue
            }
            if (-not $memberNames.Add($relativePath)) { throw ('CASE_INSENSITIVE_MEMBER_COLLISION:{0}' -f $relativePath) }
            $record = [pscustomobject]@{
                full_path = $filePath
                relative_path = $relativePath
                bytes = [long]$fileInfo.Length
                sha256 = (Get-Sha256File -Path $filePath)
                category = $decision.Category
            }
            $included.Add($record)
        }
    }

    $included = @($included | Sort-Object -Property relative_path)
    $mediaInventory = @($mediaInventory | Sort-Object -Property relative_path)
    foreach ($relative in $protected.Keys) {
        $record = $included | Where-Object { $_.relative_path -eq $relative } | Select-Object -First 1
        if ($null -eq $record) { throw ('PROTECTED_ANCHOR_NOT_INCLUDED:{0}' -f $relative) }
        if ($record.sha256 -ne $protected[$relative]) {
            throw ('PROTECTED_ANCHOR_SHA256_MISMATCH:{0}:{1}' -f $relative, $record.sha256)
        }
    }
    foreach ($requiredRelative in @('project.godot', 'AGENTS.md', '.continue/rules/CONTINUE.md', 'tools/maintenance/Make_zip.ps1')) {
        if (-not ($included | Where-Object { $_.relative_path -eq $requiredRelative } | Select-Object -First 1)) {
            throw ('REQUIRED_CONTEXT_FILE_NOT_INCLUDED:{0}' -f $requiredRelative)
        }
    }

    if ($MediaMode -eq 'Representative') {
        $includedMediaPaths = @($included | Where-Object { $_.category -eq 'c11e_media_sample' } | ForEach-Object { $_.relative_path.Replace('\', '/').ToLowerInvariant() })
        foreach ($samplePath in $script:RepresentativeMediaPaths) {
            if ($includedMediaPaths -notcontains $samplePath) {
                throw ('REPRESENTATIVE_MEDIA_SAMPLE_MISSING:{0}' -f $samplePath)
            }
        }
        if ($includedMediaPaths.Count -ne $script:RepresentativeMediaPaths.Count) {
            throw ('REPRESENTATIVE_MEDIA_SAMPLE_COUNT_MISMATCH:expected={0};actual={1}' -f $script:RepresentativeMediaPaths.Count, $includedMediaPaths.Count)
        }
    }

    $includedTotalBytes = [long](($included | Measure-Object -Property bytes -Sum).Sum)
    if ($null -eq $includedTotalBytes) { $includedTotalBytes = 0 }
    $maxPayloadBytes = [long]$MaxSnapshotSizeMB * 1MB
    if ($includedTotalBytes -gt $maxPayloadBytes) {
        throw ('SNAPSHOT_PAYLOAD_BUDGET_EXCEEDED:payload_bytes={0};budget_bytes={1};media_mode={2};raise_MaxSnapshotSizeMB_only_if_intentional' -f $includedTotalBytes, $maxPayloadBytes, $MediaMode)
    }
    $mediaPayloadCount = @($included | Where-Object { $_.category -in @('c11e_media_sample', 'c11e_media_full') }).Count
    $mediaSampleCount = @($included | Where-Object { $_.category -eq 'c11e_media_sample' }).Count
    $mediaFullCount = @($included | Where-Object { $_.category -eq 'c11e_media_full' }).Count
    $mediaInventoryOnlyCount = @($mediaInventory | Where-Object { -not $_.included_in_zip }).Count
    $timestamp = [DateTime]::UtcNow.ToString('yyyyMMdd_HHmmss_fff')
    $shortId = [Guid]::NewGuid().ToString('N').Substring(0, 8)
    $projectName = [System.IO.Path]::GetFileName($source)
    $archiveName = '{0}_AI_WORK_{1}_{2}.zip' -f $projectName, $timestamp, $shortId
    $finalArchive = Join-Path $output $archiveName
    $finalSidecar = $finalArchive + '.sha256'
    $finalReceipt = $finalArchive + '.receipt.json'
    foreach ($candidate in @($finalArchive, $finalSidecar, $finalReceipt)) {
        if (Test-Path -LiteralPath $candidate) { throw ('OUTPUT_ALREADY_EXISTS:{0}' -f $candidate) }
    }
    $tempArchive = Join-Path $output ('.' + $archiveName + '.' + [Guid]::NewGuid().ToString('N') + '.tmp')
    $tempSidecar = $tempArchive + '.sha256'
    $tempReceipt = $tempArchive + '.receipt.json'

    $manifestObject = [ordered]@{
        schema = 'CHALLENGEENGINE-AI-WORK-SNAPSHOT-MANIFEST-V3'
        schema_version = '3.0'
        generated_utc = [DateTime]::UtcNow.ToString('o')
        project_root_name = $projectName
        source_snapshot_profile = 'PROJECT_TEXT_SOURCE_EVIDENCE_PLUS_FULL_C11E_MEDIA_HASH_INVENTORY_AND_REPRESENTATIVE_SAMPLES'
        media_mode = $MediaMode
        max_snapshot_size_mb = $MaxSnapshotSizeMB
        max_archive_size_mb = $MaxSnapshotSizeMB
        representative_media_paths = @($script:RepresentativeMediaPaths)
        source_files_scanned = $scannedFiles
        included_file_count = $included.Count
        included_payload_bytes = $includedTotalBytes
        c11e_scoped_mp4_wav_payload_count = $mediaPayloadCount
        representative_media_sample_count = $mediaSampleCount
        all_scoped_media_payload_count = $mediaFullCount
        c11e_visual_reference_count = @($included | Where-Object { $_.category -eq 'c11e_visual_reference' }).Count
        project_runtime_asset_count = @($included | Where-Object { $_.category -eq 'project_runtime_asset' }).Count
        media_inventory_only_count = $mediaInventoryOnlyCount
        scoped_media_inventory_count = $mediaInventory.Count
        path_limit_skip_count = $pathLimitSkips.Count
        reparse_points_skipped = $reparseSkipped
        paths_over_240_characters_skipped = $pathLimitSkips.Count
        path_limit_skips = @($pathLimitSkips)
        protected_anchors = @(
            [pscustomobject]@{ path = 'release/C11C_FREEZE_PACKAGE_MANIFEST.json'; sha256 = $protected['release/C11C_FREEZE_PACKAGE_MANIFEST.json']; status = 'PASS' },
            [pscustomobject]@{ path = 'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'; sha256 = $protected['definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json']; status = 'PASS' }
        )
        included_files = @($included | ForEach-Object {
            [pscustomobject]@{ path = $_.relative_path; bytes = $_.bytes; sha256 = $_.sha256; category = $_.category }
        })
        scoped_c11e_media_inventory = @($mediaInventory | ForEach-Object {
            [pscustomobject]@{ path = $_.relative_path; extension = $_.extension; bytes = $_.bytes; sha256 = $_.sha256; included_in_zip = $_.included_in_zip; treatment = $_.treatment }
        })
        exclusion_summary = $excludedCounts
        explicit_non_actions = @('GIT_CHECKS', 'GODOT', 'FFMPEG', 'FFPROBE', 'RENDERER', 'AUDIO_GENERATION', 'MUX', 'MEDIA_CREATION', 'CHECKOUT_WRITES')
    }
    $manifestText = $manifestObject | ConvertTo-Json -Depth 20
    $readmeText = @'
# ChallengeEngine AI work snapshot V3

This archive was created by `tools/maintenance/Make_zip.ps1` version `AI_WORK_SNAPSHOT_V3`.

## Default media policy: Representative

- Includes project source, scripts, definitions, configuration, documentation, tests, prompts, and textual evidence.
- Includes JSON/JSONL manifests, receipts, `.sha256` files, logs and other text evidence under the project, subject to the path and secret exclusions recorded in the manifest.
- Hash-inventories scoped C11-E artifact media whose full paths are within 240 characters. Every inventoried path records byte count, SHA-256, inclusion flag and treatment. Longer paths are listed in path_limit_skips but are not hashed.
- Embeds exactly six deterministic media examples by default: one MP4 and one WAV for Challenge, Loop and Drill. These are historical engineering reference samples, not Smoke18 outputs or acceptance evidence.
- Omits the other eligible scoped MP4/WAV bytes from the ZIP but keeps their SHA-256 inventory. Do not infer their absence from the checkout. The seven MP4/WAV paths already identified as exceeding 240 characters are outside that hash inventory.
- Includes small C11-E documentation reference images and canonical project fonts.

## Media modes

- `Representative` (default): six pinned MP4/WAV samples; all other scoped media is hash-inventory only.
- `None`: no MP4/WAV payload bytes; all scoped C11-E media remains hash-inventory only.
- `AllScoped`: explicitly includes all scoped C11-E MP4/WAV payloads whose paths are within the 240-character path guard. Known longer paths remain skipped. This is expected to create a very large archive and is rejected by the default 256 MB payload/archive budget unless `-MaxSnapshotSizeMB` is deliberately raised.

Example opt-in for inventory-only:

```powershell
.\tools\maintenance\Make_zip.ps1 -MediaMode None
```

Example opt-in to all scoped media (not recommended for Library upload):

```powershell
.\tools\maintenance\Make_zip.ps1 -MediaMode AllScoped -MaxSnapshotSizeMB 4096
```

## What is deliberately excluded

Git internals, Godot import/cache trees, Python caches/virtual environments, Node/.NET build caches, scratch/temp folders, nested archives, credentials/secrets, non-scoped binary media, generated frame/image payload bytes under artifact roots, and media bytes outside the selected representative sample. Eligible excluded scoped media remain listed in the scoped media hash inventory; paths beyond the 240-character guard are listed separately without a calculated SHA-256.

Paths longer than 240 characters are conservatively skipped and enumerated. The manifest also records protected anchor hashes, all included file hashes, media inventory, exclusion counts, and the selected sample paths.

## Integrity and authority

The builder reopens the finished ZIP and rehashes every included entry before publishing it. It checks the immutable C11-C freeze manifest and D4.8 V2 policy against exact SHA-256 values. A preflight payload ceiling is checked before ZIP creation. ZIP, `.sha256` sidecar and JSON receipt are written beside the checkout (or to an explicit external output directory) using unique names; existing outputs are never overwritten.

This is a read-only context snapshot, not an installer or a replacement for the live checkout. No Git command, Godot, FFmpeg, FFprobe, renderer, audio generation, mux, or media creation is invoked.
'@

    Add-Type -AssemblyName System.IO.Compression
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $archiveStream = $null
    $zip = $null
    try {
        $archiveStream = [System.IO.File]::Open($tempArchive, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
        $zip = [System.IO.Compression.ZipArchive]::new($archiveStream, [System.IO.Compression.ZipArchiveMode]::Create, $true)
        foreach ($record in $included) {
            Add-ZipFile -Archive $zip -Record $record
        }
        Add-ZipBytes -Archive $zip -EntryName '_AI_WORK_SNAPSHOT/README.md' -Bytes ([System.Text.Encoding]::UTF8.GetBytes($readmeText))
        Add-ZipBytes -Archive $zip -EntryName '_AI_WORK_SNAPSHOT/AI_WORK_SNAPSHOT_MANIFEST.json' -Bytes ([System.Text.UTF8Encoding]::new($false).GetBytes($manifestText))
    }
    finally {
        if ($null -ne $zip) { $zip.Dispose() }
        if ($null -ne $archiveStream) { $archiveStream.Dispose() }
    }

    # Reopen the finished ZIP and hash every member against the pre-scan manifest.
    $verifyStream = $null
    $verifyZip = $null
    try {
        $verifyStream = [System.IO.File]::OpenRead($tempArchive)
        $verifyZip = [System.IO.Compression.ZipArchive]::new($verifyStream, [System.IO.Compression.ZipArchiveMode]::Read, $true)
        $expectedEntryCount = $included.Count + 2
        if ($verifyZip.Entries.Count -ne $expectedEntryCount) {
            throw ('ZIP_ENTRY_COUNT_MISMATCH:expected={0};actual={1}' -f $expectedEntryCount, $verifyZip.Entries.Count)
        }
        foreach ($record in $included) {
            $entry = $verifyZip.GetEntry($record.relative_path)
            if ($null -eq $entry) { throw ('ZIP_ENTRY_MISSING:{0}' -f $record.relative_path) }
            if ([long]$entry.Length -ne [long]$record.bytes) { throw ('ZIP_ENTRY_SIZE_MISMATCH:{0}' -f $record.relative_path) }
            $entryStream = $null
            try {
                $entryStream = $entry.Open()
                $entrySha = Get-Sha256Stream -Stream $entryStream
            }
            finally {
                if ($null -ne $entryStream) { $entryStream.Dispose() }
            }
            if ($entrySha -ne $record.sha256) { throw ('ZIP_ENTRY_SHA256_MISMATCH:{0}' -f $record.relative_path) }
        }
        foreach ($metadataEntryName in @('_AI_WORK_SNAPSHOT/README.md', '_AI_WORK_SNAPSHOT/AI_WORK_SNAPSHOT_MANIFEST.json')) {
            $metadataEntry = $verifyZip.GetEntry($metadataEntryName)
            if ($null -eq $metadataEntry -or $metadataEntry.Length -le 0) { throw ('ZIP_METADATA_ENTRY_MISSING_OR_EMPTY:{0}' -f $metadataEntryName) }
            $metadataStream = $null
            try {
                $metadataStream = $metadataEntry.Open()
                [void](Get-Sha256Stream -Stream $metadataStream)
            }
            finally {
                if ($null -ne $metadataStream) { $metadataStream.Dispose() }
            }
        }
    }
    finally {
        if ($null -ne $verifyZip) { $verifyZip.Dispose() }
        if ($null -ne $verifyStream) { $verifyStream.Dispose() }
    }

    $archiveSha256 = Get-Sha256File -Path $tempArchive
    $archiveBytes = (Get-Item -LiteralPath $tempArchive).Length
    if ($archiveBytes -gt $maxPayloadBytes) {
        throw ('SNAPSHOT_ARCHIVE_SIZE_BUDGET_EXCEEDED:archive_bytes={0};budget_bytes={1};reduce_included_content_or_adjust_MaxSnapshotSizeMB' -f $archiveBytes, $maxPayloadBytes)
    }
    $sidecarText = '{0}  {1}{2}' -f $archiveSha256, $archiveName, "`n"
    $receiptObject = [ordered]@{
        schema = 'CHALLENGEENGINE-AI-WORK-SNAPSHOT-RECEIPT-V3'
        status = 'PASS_AI_WORK_SNAPSHOT_CREATED_AND_ARCHIVE_REHASHED'
        archive_name = $archiveName
        archive_sha256 = $archiveSha256
        archive_bytes = [long]$archiveBytes
        included_file_count = $included.Count
        included_payload_bytes = $includedTotalBytes
        c11e_scoped_mp4_wav_payload_count = $mediaPayloadCount
        representative_media_sample_count = $mediaSampleCount
        all_scoped_media_payload_count = $mediaFullCount
        media_mode = $MediaMode
        max_snapshot_size_mb = $MaxSnapshotSizeMB
        max_archive_size_mb = $MaxSnapshotSizeMB
        c11e_visual_reference_count = @($included | Where-Object { $_.category -eq 'c11e_visual_reference' }).Count
        project_runtime_asset_count = @($included | Where-Object { $_.category -eq 'project_runtime_asset' }).Count
        media_inventory_only_count = $mediaInventoryOnlyCount
        scoped_media_inventory_count = $mediaInventory.Count
        path_limit_skip_count = $pathLimitSkips.Count
        manifest_member = '_AI_WORK_SNAPSHOT/AI_WORK_SNAPSHOT_MANIFEST.json'
        source_root_name = $projectName
        output_directory = $output
        git_checks = 'NOT_RUN'
        external_processes = 0
        checkout_writes = 0
        media_created = 0
    }
    $receiptText = $receiptObject | ConvertTo-Json -Depth 8
    [System.IO.File]::WriteAllText($tempSidecar, $sidecarText, [System.Text.Encoding]::ASCII)
    [System.IO.File]::WriteAllText($tempReceipt, $receiptText, [System.Text.UTF8Encoding]::new($false))

    # Publish only new output names. Refuse collisions; never overwrite old snapshots.
    [System.IO.File]::Move($tempArchive, $finalArchive)
    try {
        [System.IO.File]::Move($tempSidecar, $finalSidecar)
        [System.IO.File]::Move($tempReceipt, $finalReceipt)
    }
    catch {
        if (Test-Path -LiteralPath $finalSidecar) { [System.IO.File]::Delete($finalSidecar) }
        if (Test-Path -LiteralPath $finalReceipt) { [System.IO.File]::Delete($finalReceipt) }
        if (Test-Path -LiteralPath $finalArchive) { [System.IO.File]::Delete($finalArchive) }
        throw
    }

    Write-Host ('SNAPSHOT_STATUS={0}' -f $receiptObject.status) -ForegroundColor Green
    Write-Host ('SNAPSHOT_ARCHIVE={0}' -f $finalArchive) -ForegroundColor Green
    Write-Host ('SNAPSHOT_SHA256={0}' -f $archiveSha256) -ForegroundColor Green
    Write-Host ('SNAPSHOT_BYTES={0}' -f $archiveBytes)
    Write-Host ('SOURCE_FILES_SCANNED={0}' -f $scannedFiles)
    Write-Host ('INCLUDED_FILES={0}' -f $included.Count)
    Write-Host ('SNAPSHOT_MEDIA_MODE={0}' -f $MediaMode)
    Write-Host ('C11E_SCOPED_MP4_WAV_PAYLOADS_INCLUDED={0}' -f $mediaPayloadCount)
    Write-Host ('REPRESENTATIVE_MEDIA_SAMPLES={0}' -f $mediaSampleCount)
    Write-Host ('ALL_SCOPED_MEDIA_PAYLOADS={0}' -f $mediaFullCount)
    Write-Host ('SCOPED_MEDIA_HASH_INVENTORY_ONLY={0}' -f $mediaInventoryOnlyCount)
    Write-Host ('ZIP_REOPEN_AND_ENTRY_REHASH=PASS') -ForegroundColor Green
    Write-Host ('SIDECAR={0}' -f $finalSidecar)
    Write-Host ('RECEIPT={0}' -f $finalReceipt)
}
catch {
    Write-Host 'SNAPSHOT_STATUS=FAILED_CLOSED' -ForegroundColor Red
    Write-Host ('FAILURE={0}' -f $_.Exception.Message) -ForegroundColor Red
    if ($tempArchive -and (Test-Path -LiteralPath $tempArchive)) { [System.IO.File]::Delete($tempArchive) }
    if ($tempSidecar -and (Test-Path -LiteralPath $tempSidecar)) { [System.IO.File]::Delete($tempSidecar) }
    if ($tempReceipt -and (Test-Path -LiteralPath $tempReceipt)) { [System.IO.File]::Delete($tempReceipt) }
    exit 1
}
