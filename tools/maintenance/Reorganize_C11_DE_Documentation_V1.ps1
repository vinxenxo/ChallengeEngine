[CmdletBinding()]
param(
    [ValidateSet('Plan', 'Apply')]
    [string]$Mode = 'Plan',
    [string]$ProjectRoot = ''
)

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

function Write-Utf8NoBom {
    param(
        [Parameter(Mandatory = $true)][string]$Path,
        [Parameter(Mandatory = $true)][string]$Text
    )
    $Encoding = [System.Text.UTF8Encoding]::new($false)
    [System.IO.File]::WriteAllText($Path, $Text, $Encoding)
}

function Get-Sha256File {
    param([Parameter(Mandatory = $true)][string]$Path)
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

function Get-RelativePathForward {
    param(
        [Parameter(Mandatory = $true)][string]$Root,
        [Parameter(Mandatory = $true)][string]$Path
    )
    $RootFull = [System.IO.Path]::GetFullPath($Root).TrimEnd('\') + '\'
    $PathFull = $Path.Replace('/', '\')
    if (-not $PathFull.StartsWith($RootFull, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw ('PATH_OUTSIDE_PROJECT_ROOT:{0}' -f $PathFull)
    }
    return $PathFull.Substring($RootFull.Length).Replace('\', '/')
}

function Join-RootRelative {
    param(
        [Parameter(Mandatory = $true)][string]$Root,
        [Parameter(Mandatory = $true)][string]$RelativePath
    )
    if ([string]::IsNullOrWhiteSpace($RelativePath)) { throw 'EMPTY_RELATIVE_PATH' }
    if ($RelativePath.StartsWith('/') -or $RelativePath.Contains('\') -or $RelativePath -match '(^|/)\.\.?(/|$)') {
        throw ('UNSAFE_RELATIVE_PATH:{0}' -f $RelativePath)
    }
    return Join-Path $Root ($RelativePath.Replace('/', '\'))
}


function ConvertTo-ExtendedLengthPath {
    param([Parameter(Mandatory = $true)][string]$Path)
    if ($Path.StartsWith('\\?\')) { return $Path }
    if ($Path.StartsWith('\\')) { return ('\\?\UNC\' + $Path.Substring(2)) }
    return ('\\?\' + $Path)
}

function ConvertFrom-ExtendedLengthPath {
    param([Parameter(Mandatory = $true)][string]$Path)
    if ($Path.StartsWith('\\?\UNC\')) { return ('\\' + $Path.Substring(8)) }
    if ($Path.StartsWith('\\?\')) { return $Path.Substring(4) }
    return $Path
}

function Resolve-ProjectRoot {
    param([string]$RequestedRoot)
    if (-not [string]::IsNullOrWhiteSpace($RequestedRoot)) {
        $Candidate = (Resolve-Path -LiteralPath $RequestedRoot -ErrorAction Stop).Path
        if ((Test-Path -LiteralPath (Join-Path $Candidate 'AGENTS.md') -PathType Leaf) -and
            (Test-Path -LiteralPath (Join-Path $Candidate '.continue\rules\CONTINUE.md') -PathType Leaf)) {
            return $Candidate
        }
        throw ('PROJECT_ROOT_AUTHORITY_FILES_MISSING:{0}' -f $Candidate)
    }

    $Current = [System.IO.Path]::GetFullPath($PSScriptRoot)
    for ($Depth = 0; $Depth -lt 8; $Depth++) {
        if ((Test-Path -LiteralPath (Join-Path $Current 'AGENTS.md') -PathType Leaf) -and
            (Test-Path -LiteralPath (Join-Path $Current '.continue\rules\CONTINUE.md') -PathType Leaf)) {
            return $Current
        }
        $Parent = Split-Path -Parent $Current
        if ([string]::IsNullOrWhiteSpace($Parent) -or $Parent -eq $Current) { break }
        $Current = $Parent
    }
    throw 'PROJECT_ROOT_NOT_DISCOVERED_FROM_SCRIPT_ANCESTORS'
}

function Assert-NoReparseAncestors {
    param(
        [Parameter(Mandatory = $true)][string]$Root,
        [Parameter(Mandatory = $true)][string]$RelativePath,
        [switch]$IncludeLeaf
    )
    $Parts = $RelativePath.Replace('\', '/').Split('/')
    $Limit = $Parts.Length
    if (-not $IncludeLeaf) { $Limit-- }
    $Current = $Root
    for ($Index = 0; $Index -lt $Limit; $Index++) {
        $Current = Join-Path $Current $Parts[$Index]
        if (Test-Path -LiteralPath $Current) {
            $Item = Get-Item -LiteralPath $Current -Force
            if (($Item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
                throw ('REPARSE_POINT_IN_MANAGED_PATH:{0}' -f $Current)
            }
        }
    }
}

function Test-IsMetadataInventory {
    param([Parameter(Mandatory = $true)][string]$RelativePath)
    $P = $RelativePath.Replace('\', '/')
    if ($P -eq 'tools/maintenance/manifests/C11DE_DOCUMENTATION_REORG_MOVES_20261129_V1.json') { return $true }
    if ($P -match '^artifacts/tests/c11e/documentation_reorganization/') { return $true }
    if ($P -match '(^|/)_AI_WORK_SNAPSHOT/AI_WORK_SNAPSHOT_MANIFEST\.json$') { return $true }
    if ($P -match '(^|/)listado_recursivo\.txt$') { return $true }
    if ($P -match '(^|/)REPOSITORY_FILE_LISTING_[^/]+$') { return $true }
    if ($P -match '(^|/)markdown_inventory[^/]*$') { return $true }
    if ($P -match 'DOCUMENTATION_CATALOG[^/]*GENERATED\.(md|json)$') { return $true }
    if ($P -match 'MIGRATION_MAP[^/]*GENERATED\.(md|json)$') { return $true }
    if ($P -match 'C11DE_DOCUMENTATION_(CATALOG|REORGANIZATION_MAP)_20261129_V1\.(md|json)$') { return $true }
    return $false
}

function Invoke-InboundReferenceScan {
    param(
        [Parameter(Mandatory = $true)][string]$Root,
        [Parameter(Mandatory = $true)][object[]]$Moves
    )

    $SourceSet = @{}
    $Basenames = New-Object System.Collections.ArrayList
    foreach ($Row in $Moves) {
        $Source = ([string]$Row.source).Replace('\', '/')
        $SourceSet[$Source.ToLowerInvariant()] = $true
        $BaseName = [System.IO.Path]::GetFileName($Source)
        [void]$Basenames.Add($BaseName)
    }

    $Escaped = @($Basenames | ForEach-Object { [System.Text.RegularExpressions.Regex]::Escape([string]$_) })
    $Pattern = '(?i)(' + [string]::Join('|', $Escaped) + ')'
    $ReferenceRegex = [System.Text.RegularExpressions.Regex]::new($Pattern, [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)

    $TextExtensions = @('.md', '.markdown', '.txt', '.json', '.jsonl', '.yaml', '.yml', '.toml', '.ini', '.cfg', '.ps1', '.py', '.gd', '.tscn', '.tres', '.godot', '.cs', '.xml', '.csv', '.log', '.rst', '.sh', '.bat', '.cmd', '.html', '.js', '.ts', '.csproj', '.sln', '.sql', '.properties', '.manifest', '.import', '.sha256', '.bak', '.preimage', '.tmp')
    $SkipDirectories = @('.git', '.godot', '.venv', 'node_modules', '__pycache__', '.pytest_cache', '_AI_WORK_SNAPSHOT')
    $Stack = New-Object System.Collections.Stack
    $Stack.Push($Root)
    $ScannedFiles = 0
    $ReferenceHits = New-Object System.Collections.ArrayList
    $DirectoriesVisited = 0

    while ($Stack.Count -gt 0) {
        $Directory = [string]$Stack.Pop()
        $DirectoriesVisited++

        foreach ($SubDirectoryExtended in [System.IO.Directory]::GetDirectories((ConvertTo-ExtendedLengthPath -Path $Directory))) {
            $SubDirectory = ConvertFrom-ExtendedLengthPath -Path $SubDirectoryExtended
            $Leaf = [System.IO.Path]::GetFileName($SubDirectory)
            if ($SkipDirectories -contains $Leaf) { continue }
            $Attributes = [System.IO.File]::GetAttributes($SubDirectoryExtended)
            if (($Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
                throw ('REFERENCE_SCAN_REPARSE_DIRECTORY:{0}' -f $SubDirectory)
            }
            $Stack.Push($SubDirectory)
        }

        foreach ($FilePathExtended in [System.IO.Directory]::GetFiles((ConvertTo-ExtendedLengthPath -Path $Directory))) {
            $FilePath = ConvertFrom-ExtendedLengthPath -Path $FilePathExtended
            $Relative = Get-RelativePathForward -Root $Root -Path $FilePath
            if ($SourceSet.ContainsKey($Relative.ToLowerInvariant())) { continue }
            if (Test-IsMetadataInventory -RelativePath $Relative) { continue }
            $Extension = [System.IO.Path]::GetExtension($FilePath).ToLowerInvariant()
            if ($TextExtensions -notcontains $Extension) { continue }

            $Reader = $null
            try {
                $Reader = [System.IO.StreamReader]::new($FilePathExtended, $true)
                $LineNumber = 0
                while (($Line = $Reader.ReadLine()) -ne $null) {
                    $LineNumber++
                    $Match = $ReferenceRegex.Match($Line)
                    if ($Match.Success) {
                        [void]$ReferenceHits.Add([pscustomobject]@{
                            path = $Relative
                            line = $LineNumber
                            matched_filename = $Match.Groups[1].Value
                        })
                        break
                    }
                }
                $ScannedFiles++
            }
            catch {
                throw ('REFERENCE_SCAN_READ_FAILURE:{0}:{1}' -f $Relative, $_.Exception.Message)
            }
            finally {
                if ($null -ne $Reader) { $Reader.Dispose() }
            }
        }
    }

    return [pscustomobject]@{
        scanned_files = $ScannedFiles
        directories_visited = $DirectoriesVisited
        hit_count = $ReferenceHits.Count
        hits = @($ReferenceHits.ToArray())
    }
}

function Write-JsonFile {
    param([string]$Path, [object]$Value)
    $JsonText = ConvertTo-Json -InputObject $Value -Depth 10
    Write-Utf8NoBom -Path $Path -Text ($JsonText + "`n")
}

function Get-DocumentTitle {
    param([string]$Path)
    $Reader = $null
    try {
        $Reader = [System.IO.StreamReader]::new($Path, $true)
        for ($Index = 0; $Index -lt 40; $Index++) {
            $Line = $Reader.ReadLine()
            if ($null -eq $Line) { break }
            if ($Line -match '^\s{0,3}#\s+(.+?)\s*#*\s*$') { return $Matches[1].Trim() }
        }
    }
    finally {
        if ($null -ne $Reader) { $Reader.Dispose() }
    }
    return [System.IO.Path]::GetFileNameWithoutExtension($Path)
}

function Get-DocumentationCatalogEntries {
    param([string]$Root)
    $CatalogRoots = @(
        'docs/current/d',
        'docs/current/e',
        'docs/history/c11d',
        'docs/history/c11e',
        'docs/master-prompts',
        'docs/history/master-prompts',
        'prompts'
    )
    $Extensions = @('.md', '.markdown', '.txt', '.json')
    $SkipDirectoryNames = @('.git', '.godot', '__pycache__', '.pytest_cache')
    $Entries = New-Object System.Collections.ArrayList

    foreach ($RelativeRoot in $CatalogRoots) {
        $AbsoluteRoot = Join-RootRelative -Root $Root -RelativePath $RelativeRoot
        if (-not (Test-Path -LiteralPath $AbsoluteRoot -PathType Container)) { continue }
        $Stack = New-Object System.Collections.Stack
        $Stack.Push($AbsoluteRoot)
        while ($Stack.Count -gt 0) {
            $Directory = [string]$Stack.Pop()
            foreach ($SubDirectory in [System.IO.Directory]::GetDirectories($Directory)) {
                $Leaf = [System.IO.Path]::GetFileName($SubDirectory)
                if ($SkipDirectoryNames -contains $Leaf) { continue }
                $Item = Get-Item -LiteralPath $SubDirectory -Force
                if (($Item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
                    throw ('CATALOG_REPARSE_DIRECTORY:{0}' -f $SubDirectory)
                }
                $Stack.Push($SubDirectory)
            }
            foreach ($FilePath in [System.IO.Directory]::GetFiles($Directory)) {
                $Extension = [System.IO.Path]::GetExtension($FilePath).ToLowerInvariant()
                if ($Extensions -notcontains $Extension) { continue }
                $Relative = Get-RelativePathForward -Root $Root -Path $FilePath
                if ($Relative -match 'C11DE_DOCUMENTATION_CATALOG_20261129_V1\.(md|json)$') { continue }
                $Category = 'DOCUMENTATION'
                if ($Relative.StartsWith('docs/current/d/', [System.StringComparison]::OrdinalIgnoreCase)) { $Category = 'CURRENT_D' }
                elseif ($Relative.StartsWith('docs/current/e/', [System.StringComparison]::OrdinalIgnoreCase)) { $Category = 'CURRENT_E' }
                elseif ($Relative.StartsWith('docs/history/c11d/', [System.StringComparison]::OrdinalIgnoreCase)) { $Category = 'HISTORY_D' }
                elseif ($Relative.StartsWith('docs/history/c11e/', [System.StringComparison]::OrdinalIgnoreCase)) { $Category = 'HISTORY_E' }
                elseif ($Relative.StartsWith('docs/master-prompts/', [System.StringComparison]::OrdinalIgnoreCase)) { $Category = 'MASTER_PROMPTS' }
                elseif ($Relative.StartsWith('docs/history/master-prompts/', [System.StringComparison]::OrdinalIgnoreCase)) { $Category = 'HISTORY_MASTER_PROMPTS' }
                elseif ($Relative.StartsWith('prompts/', [System.StringComparison]::OrdinalIgnoreCase)) { $Category = 'PROMPTS' }
                [void]$Entries.Add([pscustomobject]@{
                    path = $Relative
                    category = $Category
                    title = (Get-DocumentTitle -Path $FilePath)
                    bytes = ([System.IO.FileInfo]$FilePath).Length
                    sha256 = (Get-Sha256File -Path $FilePath)
                })
            }
        }
    }
    return @($Entries.ToArray() | Sort-Object path)
}

try {
    if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) {
        throw ('WINDOWS_POWERSHELL_51_REQUIRED_GOT:{0}' -f $PSVersionTable.PSVersion.ToString())
    }

    $Tokens = $null
    $ParseErrors = $null
    [void][System.Management.Automation.Language.Parser]::ParseFile($MyInvocation.MyCommand.Path, [ref]$Tokens, [ref]$ParseErrors)
    if ($ParseErrors.Count -gt 0) {
        $ParseMessages = ($ParseErrors | ForEach-Object { $_.Message }) -join ' | '
        throw ('POWERSHELL_51_AST_PARSE_FAILED:{0}' -f $ParseMessages)
    }
    Write-Output 'POWERSHELL_51_AST_PARSE=PASS/DOCUMENTATION_REORG_TOOL'

    $Root = Resolve-ProjectRoot -RequestedRoot $ProjectRoot
    $RootItem = Get-Item -LiteralPath $Root -Force
    if (($RootItem.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) { throw 'PROJECT_ROOT_IS_REPARSE_POINT' }
    Write-Output ('PROJECT_ROOT_DISCOVERY=PASS:{0}' -f $Root)

    $OverlayManifestRelative = 'tools/maintenance/manifests/C11DE_DOCUMENTATION_REORG_OVERLAY_MANIFEST_20261129_V1.json'
    $OverlaySidecarRelative = $OverlayManifestRelative + '.sha256'
    $OverlayManifestPath = Join-RootRelative -Root $Root -RelativePath $OverlayManifestRelative
    $OverlaySidecarPath = Join-RootRelative -Root $Root -RelativePath $OverlaySidecarRelative
    if (-not (Test-Path -LiteralPath $OverlayManifestPath -PathType Leaf)) { throw 'OVERLAY_MANIFEST_MISSING_EXTRACT_ZIP_TO_CHECKOUT_ROOT' }
    if (-not (Test-Path -LiteralPath $OverlaySidecarPath -PathType Leaf)) { throw 'OVERLAY_MANIFEST_SIDECAR_MISSING' }
    $OverlayManifestSha = Get-Sha256File -Path $OverlayManifestPath
    $OverlaySidecarText = [System.IO.File]::ReadAllText($OverlaySidecarPath).Trim()
    if (-not $OverlaySidecarText.StartsWith($OverlayManifestSha)) { throw 'OVERLAY_MANIFEST_SIDECAR_MISMATCH' }
    $OverlayManifest = Get-Content -LiteralPath $OverlayManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($OverlayManifest.schema -ne 'C11DE-DOCUMENTATION-REORG-OVERLAY-MANIFEST-V1' -or $OverlayManifest.files.Count -ne 14) {
        throw 'OVERLAY_MANIFEST_SCHEMA_OR_COUNT_MISMATCH'
    }
    foreach ($Payload in $OverlayManifest.files) {
        $PayloadPath = Join-RootRelative -Root $Root -RelativePath ([string]$Payload.path)
        Assert-NoReparseAncestors -Root $Root -RelativePath ([string]$Payload.path) -IncludeLeaf
        if (-not (Test-Path -LiteralPath $PayloadPath -PathType Leaf)) { throw ('OVERLAY_PAYLOAD_MISSING:{0}' -f $Payload.path) }
        $PayloadItem = Get-Item -LiteralPath $PayloadPath
        if ($PayloadItem.Length -ne [long]$Payload.bytes) { throw ('OVERLAY_PAYLOAD_BYTES_MISMATCH:{0}' -f $Payload.path) }
        if ((Get-Sha256File -Path $PayloadPath) -ne ([string]$Payload.sha256).ToLowerInvariant()) { throw ('OVERLAY_PAYLOAD_SHA256_MISMATCH:{0}' -f $Payload.path) }
    }
    Write-Output ('OVERLAY_PAYLOADS=PASS/{0}' -f $OverlayManifest.files.Count)

    $MoveManifestRelative = 'tools/maintenance/manifests/C11DE_DOCUMENTATION_REORG_MOVES_20261129_V1.json'
    $MoveManifestPath = Join-RootRelative -Root $Root -RelativePath $MoveManifestRelative
    if (-not (Test-Path -LiteralPath $MoveManifestPath -PathType Leaf)) { throw 'MOVE_MANIFEST_MISSING' }
    $MoveManifest = Get-Content -LiteralPath $MoveManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($MoveManifest.schema -ne 'C11DE-DOCUMENTATION-REORGANIZATION-MOVE-MANIFEST-V1' -or $MoveManifest.move_count -ne 187 -or $MoveManifest.moves.Count -ne 187) {
        throw 'MOVE_MANIFEST_SCHEMA_OR_COUNT_MISMATCH'
    }

    $AnchorDefinitions = @(
        @{ path = 'AGENTS.md'; sha256 = '3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5' },
        @{ path = '.continue/rules/CONTINUE.md'; sha256 = '09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728' },
        @{ path = 'release/C11C_FREEZE_PACKAGE_MANIFEST.json'; sha256 = 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953' },
        @{ path = 'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'; sha256 = '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07' }
    )
    $ExpectedAnchorMap = @{
        agents_sha256 = '3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5'
        continue_rules_sha256 = '09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728'
        c11c_freeze_manifest_sha256 = 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'
        d4_8_policy_v2_sha256 = '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07'
    }
    foreach ($AnchorName in $ExpectedAnchorMap.Keys) {
        if ([string]$MoveManifest.protected_anchors.$AnchorName -ne [string]$ExpectedAnchorMap[$AnchorName]) {
            throw ('MOVE_MANIFEST_PROTECTED_ANCHOR_METADATA_MISMATCH:{0}' -f $AnchorName)
        }
    }
    foreach ($Anchor in $AnchorDefinitions) {
        $AnchorPath = Join-RootRelative -Root $Root -RelativePath $Anchor.path
        if (-not (Test-Path -LiteralPath $AnchorPath -PathType Leaf)) { throw ('PROTECTED_ANCHOR_MISSING:{0}' -f $Anchor.path) }
        if ((Get-Sha256File -Path $AnchorPath) -ne $Anchor.sha256) { throw ('PROTECTED_ANCHOR_SHA256_MISMATCH:{0}' -f $Anchor.path) }
    }
    Write-Output 'PROTECTED_ANCHORS=PASS/4'

    $FreezeManifestPath = Join-RootRelative -Root $Root -RelativePath 'release/C11C_FREEZE_PACKAGE_MANIFEST.json'
    $FreezeManifest = Get-Content -LiteralPath $FreezeManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $FrozenSourcePaths = @{}
    foreach ($FrozenRow in $FreezeManifest.source_files) {
        $FrozenSourcePaths[([string]$FrozenRow.path).Replace('\', '/').ToLowerInvariant()] = $true
    }

    $SourceLower = @{}
    $DestinationLower = @{}
    $PlannedMoves = New-Object System.Collections.ArrayList
    $AlreadyMoved = New-Object System.Collections.ArrayList
    $PendingMoves = New-Object System.Collections.ArrayList
    foreach ($Row in $MoveManifest.moves) {
        $SourceRelative = ([string]$Row.source).Replace('\', '/')
        $DestinationRelative = ([string]$Row.destination).Replace('\', '/')
        if ($SourceRelative -notmatch '^docs/current/e/[^/]+\.md$' -and
            $SourceRelative -notmatch '^prompts/C11E_[^/]+\.md$' -and
            $SourceRelative -notmatch '^docs/master-prompts/C11E_[^/]+\.md$') {
            throw ('SOURCE_OUTSIDE_APPROVED_D_E_DOCUMENT_SCOPE:{0}' -f $SourceRelative)
        }
        if ($DestinationRelative -notmatch '^docs/history/c11e/documentation-reorganization-20261129/' -and
            $DestinationRelative -notmatch '^docs/history/master-prompts/c11e/reorganized-20261129/') {
            throw ('DESTINATION_OUTSIDE_APPROVED_HISTORY_SCOPE:{0}' -f $DestinationRelative)
        }
        if ($FrozenSourcePaths.ContainsKey($SourceRelative.ToLowerInvariant())) { throw ('SOURCE_IS_IN_C11C_FREEZE_MANIFEST:{0}' -f $SourceRelative) }
        if ($SourceRelative -match '(^|/)(c11c|c11-c)(/|_|\.)' -or $SourceRelative -match '(^|/)docs/current/d/') {
            throw ('PROTECTED_C_OR_D_CURRENT_SOURCE_REFUSED:{0}' -f $SourceRelative)
        }
        $SourceKey = $SourceRelative.ToLowerInvariant()
        $DestinationKey = $DestinationRelative.ToLowerInvariant()
        if ($SourceLower.ContainsKey($SourceKey)) { throw ('DUPLICATE_MOVE_SOURCE:{0}' -f $SourceRelative) }
        if ($DestinationLower.ContainsKey($DestinationKey)) { throw ('DUPLICATE_MOVE_DESTINATION:{0}' -f $DestinationRelative) }
        $SourceLower[$SourceKey] = $true
        $DestinationLower[$DestinationKey] = $true

        $SourcePath = Join-RootRelative -Root $Root -RelativePath $SourceRelative
        $DestinationPath = Join-RootRelative -Root $Root -RelativePath $DestinationRelative
        $SuccessorPath = Join-RootRelative -Root $Root -RelativePath ([string]$Row.successor_path)
        $DestinationLength = $DestinationPath.Length
        if ($DestinationLength -gt 240) { throw ('DESTINATION_PATH_BUDGET_EXCEEDED:{0}:{1}' -f $DestinationLength, $DestinationRelative) }
        Assert-NoReparseAncestors -Root $Root -RelativePath $SourceRelative -IncludeLeaf
        Assert-NoReparseAncestors -Root $Root -RelativePath $DestinationRelative
        Assert-NoReparseAncestors -Root $Root -RelativePath ([string]$Row.successor_path) -IncludeLeaf

        if (-not (Test-Path -LiteralPath $SuccessorPath -PathType Leaf)) { throw ('SUCCESSOR_MISSING:{0}' -f $Row.successor_path) }
        $SuccessorItem = Get-Item -LiteralPath $SuccessorPath
        if ($SuccessorItem.Length -ne [long]$Row.successor_bytes) { throw ('SUCCESSOR_BYTES_MISMATCH:{0}' -f $Row.successor_path) }
        if ((Get-Sha256File -Path $SuccessorPath) -ne ([string]$Row.successor_sha256).ToLowerInvariant()) { throw ('SUCCESSOR_SHA256_MISMATCH:{0}' -f $Row.successor_path) }

        $SourceExists = Test-Path -LiteralPath $SourcePath -PathType Leaf
        $DestinationExists = Test-Path -LiteralPath $DestinationPath -PathType Leaf
        if ($SourceExists -and $DestinationExists) { throw ('SOURCE_AND_DESTINATION_BOTH_EXIST:{0}' -f $SourceRelative) }
        if (-not $SourceExists -and -not $DestinationExists) { throw ('SOURCE_AND_DESTINATION_BOTH_MISSING:{0}' -f $SourceRelative) }

        if ($SourceExists) {
            $SourceItem = Get-Item -LiteralPath $SourcePath
            if ($SourceItem.Length -ne [long]$Row.source_bytes) { throw ('SOURCE_BYTES_MISMATCH:{0}' -f $SourceRelative) }
            if ((Get-Sha256File -Path $SourcePath) -ne ([string]$Row.source_sha256).ToLowerInvariant()) { throw ('SOURCE_SHA256_MISMATCH:{0}' -f $SourceRelative) }
            [void]$PendingMoves.Add($Row)
        }
        else {
            $DestinationItem = Get-Item -LiteralPath $DestinationPath
            if ($DestinationItem.Length -ne [long]$Row.source_bytes) { throw ('ARCHIVED_DESTINATION_BYTES_MISMATCH:{0}' -f $DestinationRelative) }
            if ((Get-Sha256File -Path $DestinationPath) -ne ([string]$Row.source_sha256).ToLowerInvariant()) { throw ('ARCHIVED_DESTINATION_SHA256_MISMATCH:{0}' -f $DestinationRelative) }
            [void]$AlreadyMoved.Add($Row)
        }
        [void]$PlannedMoves.Add($Row)
    }
    Write-Output ('MOVE_ALLOWLIST=PASS/{0};PENDING={1};ALREADY_ARCHIVED={2}' -f $PlannedMoves.Count, $PendingMoves.Count, $AlreadyMoved.Count)

    $ReferenceScan = Invoke-InboundReferenceScan -Root $Root -Moves @($MoveManifest.moves)
    if ($ReferenceScan.hit_count -gt 0) {
        $FirstHits = @($ReferenceScan.hits | Select-Object -First 20 | ForEach-Object { '{0}:{1}:{2}' -f $_.path, $_.line, $_.matched_filename }) -join ' | '
        throw ('INBOUND_REFERENCES_FOUND:{0};SCANNED={1};FIRST={2}' -f $ReferenceScan.hit_count, $ReferenceScan.scanned_files, $FirstHits)
    }
    Write-Output ('INBOUND_REFERENCE_SCAN=PASS/0;TEXT_FILES={0};DIRECTORIES={1}' -f $ReferenceScan.scanned_files, $ReferenceScan.directories_visited)

    $GeneratedOutputs = @(
        'docs/current/e/C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.json',
        'docs/current/e/C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.md',
        'docs/current/e/C11DE_DOCUMENTATION_CATALOG_20261129_V1.json',
        'docs/current/e/C11DE_DOCUMENTATION_CATALOG_20261129_V1.md'
    )
    $ExistingGeneratedOutputs = @()
    foreach ($OutputRelative in $GeneratedOutputs) {
        $OutputPath = Join-RootRelative -Root $Root -RelativePath $OutputRelative
        Assert-NoReparseAncestors -Root $Root -RelativePath $OutputRelative
        if (Test-Path -LiteralPath $OutputPath) { $ExistingGeneratedOutputs += $OutputRelative }
    }

    if ($PendingMoves.Count -eq 0 -and $ExistingGeneratedOutputs.Count -eq $GeneratedOutputs.Count) {
        Write-Output 'DOCUMENTATION_REORG_STATUS=PASS_ALREADY_ARCHIVED'
        Write-Output 'FILES_MOVED_THIS_RUN=0;FILES_ALREADY_ARCHIVED=187;GENERATED_INDEXES=PRESENT'
        exit 0
    }
    if ($ExistingGeneratedOutputs.Count -gt 0) {
        throw ('GENERATED_OUTPUT_COLLISION_REFUSED:{0}' -f ($ExistingGeneratedOutputs -join ';'))
    }

    if ($Mode -eq 'Plan') {
        Write-Output 'DOCUMENTATION_REORG_STATUS=PLAN_ONLY_READY'
        Write-Output ('PLAN=111_E_DOCUMENTS;62_ROOT_PROMPTS;14_MASTER_PROMPTS;TOTAL={0}' -f $PendingMoves.Count)
        Write-Output 'NO_CHECKOUT_WRITES=TRUE;NO_FILES_DELETED=TRUE;NO_FILES_OVERWRITTEN=TRUE'
        Write-Output 'NEXT_COMMAND=.\tools\maintenance\Reorganize_C11_DE_Documentation_V1.ps1 -Mode Apply'
        exit 0
    }

    $RunBase = 'artifacts/tests/c11e/documentation_reorganization'
    $RunBasePath = Join-RootRelative -Root $Root -RelativePath $RunBase
    Assert-NoReparseAncestors -Root $Root -RelativePath $RunBase
    [void][System.IO.Directory]::CreateDirectory($RunBasePath)
    $RunId = 'DOCREORG_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '_' + ([Guid]::NewGuid().ToString('N').Substring(0, 8))
    $RunRoot = Join-Path $RunBasePath $RunId
    if (Test-Path -LiteralPath $RunRoot) { throw 'RUN_RECEIPT_DIRECTORY_COLLISION' }
    [void][System.IO.Directory]::CreateDirectory($RunRoot)
    $StagingRoot = Join-Path $RunRoot 'generated_staging'
    [void][System.IO.Directory]::CreateDirectory($StagingRoot)

    $PreflightRecord = [pscustomobject]@{
        schema = 'C11DE-DOCUMENTATION-REORG-PREFLIGHT-RECEIPT-V1'
        status = 'PASS_PREFLIGHT_READY_TO_MOVE'
        run_id = $RunId
        mode = $Mode
        source_snapshot_sha256 = [string]$MoveManifest.source_snapshot.archive_sha256
        move_manifest_sha256 = (Get-Sha256File -Path $MoveManifestPath)
        overlay_manifest_sha256 = $OverlayManifestSha
        protected_anchors = $AnchorDefinitions
        moves_total = $PlannedMoves.Count
        pending_moves = $PendingMoves.Count
        already_archived = $AlreadyMoved.Count
        inbound_reference_scan = $ReferenceScan
        long_path_scan = 'WINDOWS_EXTENDED_LENGTH_PATH_IO_USED_FOR_TEXT_REFERENCES'
        generated_outputs = $GeneratedOutputs
        no_files_deleted = $true
        no_overwrite = $true
    }
    Write-JsonFile -Path (Join-Path $RunRoot 'DOCREORG_PREFLIGHT_RECEIPT.json') -Value $PreflightRecord

    $MovedThisRun = New-Object System.Collections.ArrayList
    $PublishedOutputs = New-Object System.Collections.ArrayList
    $TransactionStatus = 'IN_PROGRESS'
    try {
        foreach ($Row in $PendingMoves) {
            $SourceRelative = ([string]$Row.source).Replace('\', '/')
            $DestinationRelative = ([string]$Row.destination).Replace('\', '/')
            $SourcePath = Join-RootRelative -Root $Root -RelativePath $SourceRelative
            $DestinationPath = Join-RootRelative -Root $Root -RelativePath $DestinationRelative
            if (Test-Path -LiteralPath $DestinationPath) { throw ('DESTINATION_APPEARED_DURING_TRANSACTION:{0}' -f $DestinationRelative) }
            if (-not (Test-Path -LiteralPath $SourcePath -PathType Leaf)) { throw ('SOURCE_DISAPPEARED_DURING_TRANSACTION:{0}' -f $SourceRelative) }
            if ((Get-Sha256File -Path $SourcePath) -ne ([string]$Row.source_sha256).ToLowerInvariant()) { throw ('SOURCE_CHANGED_DURING_TRANSACTION:{0}' -f $SourceRelative) }
            $DestinationParent = Split-Path -Parent $DestinationPath
            [void][System.IO.Directory]::CreateDirectory($DestinationParent)
            [System.IO.File]::Move($SourcePath, $DestinationPath)
            [void]$MovedThisRun.Add($Row)
            $PostItem = Get-Item -LiteralPath $DestinationPath
            if ($PostItem.Length -ne [long]$Row.source_bytes) { throw ('POST_MOVE_BYTES_MISMATCH:{0}' -f $DestinationRelative) }
            if ((Get-Sha256File -Path $DestinationPath) -ne ([string]$Row.source_sha256).ToLowerInvariant()) { throw ('POST_MOVE_SHA256_MISMATCH:{0}' -f $DestinationRelative) }
            if (Test-Path -LiteralPath $SourcePath) { throw ('SOURCE_STILL_EXISTS_AFTER_MOVE:{0}' -f $SourceRelative) }
        }

        $MapRows = New-Object System.Collections.ArrayList
        $MovedSet = @{}
        foreach ($MovedRow in $MovedThisRun) { $MovedSet[([string]$MovedRow.source).ToLowerInvariant()] = $true }
        foreach ($Row in $MoveManifest.moves) {
            $Result = 'ALREADY_ARCHIVED'
            if ($MovedSet.ContainsKey(([string]$Row.source).ToLowerInvariant())) { $Result = 'MOVED_THIS_RUN' }
            [void]$MapRows.Add([pscustomobject]@{
                source = [string]$Row.source
                destination = [string]$Row.destination
                bytes = [long]$Row.source_bytes
                sha256 = [string]$Row.source_sha256
                successor_path = [string]$Row.successor_path
                successor_sha256 = [string]$Row.successor_sha256
                family = [string]$Row.family
                classification = [string]$Row.classification
                result = $Result
            })
        }
        $MapObject = [pscustomobject]@{
            schema = 'C11DE-DOCUMENTATION-REORGANIZATION-MAP-V1'
            status = 'PASS_ARCHIVED_BYTE_PRESERVING_NOT_DELETED'
            run_id = $RunId
            created_local = (Get-Date).ToString('o')
            source_snapshot = $MoveManifest.source_snapshot
            move_manifest_sha256 = (Get-Sha256File -Path $MoveManifestPath)
            protected_anchors = $AnchorDefinitions
            moves_total = $MapRows.Count
            moved_this_run = $MovedThisRun.Count
            already_archived_before_run = $AlreadyMoved.Count
            inbound_reference_scan = $ReferenceScan
            moves = @($MapRows.ToArray())
            no_files_deleted = $true
            historical_content_rewritten = $false
        }
        $MapJsonStage = Join-Path $StagingRoot 'C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.json'
        $MapMdStage = Join-Path $StagingRoot 'C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.md'
        Write-JsonFile -Path $MapJsonStage -Value $MapObject
        $MapMarkdown = New-Object System.Collections.ArrayList
        [void]$MapMarkdown.Add('# C11-D/E documentation reorganization map V1')
        [void]$MapMarkdown.Add('')
        [void]$MapMarkdown.Add(('Run: `{0}` · Status: `PASS_ARCHIVED_BYTE_PRESERVING_NOT_DELETED`' -f $RunId))
        [void]$MapMarkdown.Add('')
        [void]$MapMarkdown.Add(('Moves: **{0}** · moved this run: **{1}** · already archived: **{2}** · inbound filename references: **0**.' -f $MapRows.Count, $MovedThisRun.Count, $AlreadyMoved.Count))
        [void]$MapMarkdown.Add('')
        [void]$MapMarkdown.Add('All content is preserved byte for byte. The successor is a navigation lead, not a declaration of full semantic supersession.')
        [void]$MapMarkdown.Add('')
        [void]$MapMarkdown.Add('| Original path | Archived path | SHA-256 | Successor | Result |')
        [void]$MapMarkdown.Add('|---|---|---|---|---|')
        foreach ($MapRow in $MapRows) {
            [void]$MapMarkdown.Add(('| `{0}` | `{1}` | `{2}` | `{3}` | `{4}` |' -f $MapRow.source, $MapRow.destination, $MapRow.sha256, $MapRow.successor_path, $MapRow.result))
        }
        Write-Utf8NoBom -Path $MapMdStage -Text ((@($MapMarkdown.ToArray()) -join "`n") + "`n")

        $CatalogEntries = @(Get-DocumentationCatalogEntries -Root $Root)
        foreach ($MapPath in @(
            @{ path = 'docs/current/e/C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.json'; staged = $MapJsonStage; title = 'C11-D/E documentation reorganization map V1'; category = 'CURRENT_E' },
            @{ path = 'docs/current/e/C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.md'; staged = $MapMdStage; title = 'C11-D/E documentation reorganization map V1'; category = 'CURRENT_E' }
        )) {
            $CatalogEntries += [pscustomobject]@{
                path = $MapPath.path
                category = $MapPath.category
                title = $MapPath.title
                bytes = ([System.IO.FileInfo]$MapPath.staged).Length
                sha256 = (Get-Sha256File -Path $MapPath.staged)
            }
        }
        $CatalogObject = [pscustomobject]@{
            schema = 'C11DE-COMBINED-DOCUMENTATION-CATALOG-V1'
            generated_by = 'Reorganize_C11_DE_Documentation_V1.ps1'
            run_id = $RunId
            generated_local = (Get-Date).ToString('o')
            source_snapshot_sha256 = [string]$MoveManifest.source_snapshot.archive_sha256
            scope = @('docs/current/d', 'docs/current/e', 'docs/history/c11d', 'docs/history/c11e', 'docs/master-prompts', 'docs/history/master-prompts', 'prompts')
            excludes = @('C11-C frozen documentation trees', 'generated catalog self files')
            entry_count = $CatalogEntries.Count
            entries = @($CatalogEntries | Sort-Object path)
        }
        $CatalogJsonStage = Join-Path $StagingRoot 'C11DE_DOCUMENTATION_CATALOG_20261129_V1.json'
        $CatalogMdStage = Join-Path $StagingRoot 'C11DE_DOCUMENTATION_CATALOG_20261129_V1.md'
        Write-JsonFile -Path $CatalogJsonStage -Value $CatalogObject
        $CatalogMarkdown = New-Object System.Collections.ArrayList
        [void]$CatalogMarkdown.Add('# C11-D/E combined documentation catalog V1')
        [void]$CatalogMarkdown.Add('')
        [void]$CatalogMarkdown.Add(('Run: `{0}` · Entries: **{1}**' -f $RunId, $CatalogEntries.Count))
        [void]$CatalogMarkdown.Add('')
        [void]$CatalogMarkdown.Add('This catalog is navigation only. It does not confer authority or infer supersession from version numbers.')
        [void]$CatalogMarkdown.Add('')
        [void]$CatalogMarkdown.Add('| Category | Title | Path | Bytes | SHA-256 |')
        [void]$CatalogMarkdown.Add('|---|---|---|---:|---|')
        foreach ($Entry in ($CatalogEntries | Sort-Object category, path)) {
            $SafeTitle = ([string]$Entry.title).Replace('|', '\|').Replace("`r", ' ').Replace("`n", ' ')
            [void]$CatalogMarkdown.Add(('| {0} | {1} | `{2}` | {3} | `{4}` |' -f $Entry.category, $SafeTitle, $Entry.path, $Entry.bytes, $Entry.sha256))
        }
        Write-Utf8NoBom -Path $CatalogMdStage -Text ((@($CatalogMarkdown.ToArray()) -join "`n") + "`n")

        $PublishPairs = @(
            @{ stage = $MapJsonStage; relative = 'docs/current/e/C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.json' },
            @{ stage = $MapMdStage; relative = 'docs/current/e/C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.md' },
            @{ stage = $CatalogJsonStage; relative = 'docs/current/e/C11DE_DOCUMENTATION_CATALOG_20261129_V1.json' },
            @{ stage = $CatalogMdStage; relative = 'docs/current/e/C11DE_DOCUMENTATION_CATALOG_20261129_V1.md' }
        )
        foreach ($Pair in $PublishPairs) {
            $FinalPath = Join-RootRelative -Root $Root -RelativePath $Pair.relative
            if (Test-Path -LiteralPath $FinalPath) { throw ('GENERATED_OUTPUT_APPEARED_DURING_TRANSACTION:{0}' -f $Pair.relative) }
            [System.IO.File]::Move([string]$Pair.stage, $FinalPath)
            [void]$PublishedOutputs.Add($Pair)
        }

        $TransactionStatus = 'PASS_ARCHIVED_BYTE_PRESERVING_NOT_DELETED'
        $FinalReceipt = [pscustomobject]@{
            schema = 'C11DE-DOCUMENTATION-REORG-TRANSACTION-RECEIPT-V1'
            status = $TransactionStatus
            run_id = $RunId
            completed_local = (Get-Date).ToString('o')
            project_root = $Root
            source_snapshot = $MoveManifest.source_snapshot
            move_manifest_sha256 = (Get-Sha256File -Path $MoveManifestPath)
            overlay_manifest_sha256 = $OverlayManifestSha
            protected_anchors = $AnchorDefinitions
            inbound_reference_scan = $ReferenceScan
            long_path_scan = 'WINDOWS_EXTENDED_LENGTH_PATH_IO_USED_FOR_TEXT_REFERENCES'
            moved_files = $MovedThisRun.Count
            already_archived_before_run = $AlreadyMoved.Count
            moved_by_source_group = [pscustomobject]@{
                current_e_documents = @($MovedThisRun | Where-Object { ([string]$_.source).StartsWith('docs/current/e/') }).Count
                root_c11e_prompts = @($MovedThisRun | Where-Object { ([string]$_.source).StartsWith('prompts/C11E_') }).Count
                c11e_master_prompts = @($MovedThisRun | Where-Object { ([string]$_.source).StartsWith('docs/master-prompts/C11E_') }).Count
            }
            generated_outputs = $GeneratedOutputs
            catalog_entries = $CatalogEntries.Count
            no_files_deleted = $true
            historical_content_rewritten = $false
            moves = @($MapRows.ToArray())
        }
        $ReceiptPath = Join-Path $RunRoot 'DOCREORG_TRANSACTION_RECEIPT.json'
        Write-JsonFile -Path $ReceiptPath -Value $FinalReceipt
        $ReceiptSha = Get-Sha256File -Path $ReceiptPath
        Write-Utf8NoBom -Path ($ReceiptPath + '.sha256') -Text ($ReceiptSha + '  DOCREORG_TRANSACTION_RECEIPT.json' + "`n")
        Write-Output 'DOCUMENTATION_REORG_STATUS=PASS_ARCHIVED_BYTE_PRESERVING_NOT_DELETED'
        Write-Output ('FILES_MOVED={0};FILES_ALREADY_ARCHIVED={1}' -f $MovedThisRun.Count, $AlreadyMoved.Count)
        Write-Output 'E_CURRENT_DOCUMENTS=111;ROOT_C11E_PROMPTS=62;C11E_MASTER_PROMPTS=14'
        Write-Output ('CATALOG_ENTRIES={0}' -f $CatalogEntries.Count)
        Write-Output ('REORGANIZATION_MAP={0}' -f (Join-RootRelative -Root $Root -RelativePath $GeneratedOutputs[1]))
        Write-Output ('TRANSACTION_RECEIPT={0}' -f $ReceiptPath)
        Write-Output ('TRANSACTION_RECEIPT_SHA256={0}' -f $ReceiptSha)
        Write-Output 'FILES_DELETED=0;FILES_OVERWRITTEN=0;C11C_MUTATIONS=0;D4_8_MUTATIONS=0;GIT_CHECKS=0;MEDIA=0'
    }
    catch {
        $FailureMessage = $_.Exception.Message
        $RollbackErrors = New-Object System.Collections.ArrayList

        for ($Index = $PublishedOutputs.Count - 1; $Index -ge 0; $Index--) {
            $Pair = $PublishedOutputs[$Index]
            $FinalPath = Join-RootRelative -Root $Root -RelativePath ([string]$Pair.relative)
            $StagePath = [string]$Pair.stage
            try {
                if ((Test-Path -LiteralPath $FinalPath -PathType Leaf) -and -not (Test-Path -LiteralPath $StagePath)) {
                    [System.IO.File]::Move($FinalPath, $StagePath)
                }
            }
            catch { [void]$RollbackErrors.Add(('GENERATED_OUTPUT_RETURN_FAILED:{0}:{1}' -f $Pair.relative, $_.Exception.Message)) }
        }

        for ($Index = $MovedThisRun.Count - 1; $Index -ge 0; $Index--) {
            $Row = $MovedThisRun[$Index]
            $SourcePath = Join-RootRelative -Root $Root -RelativePath ([string]$Row.source)
            $DestinationPath = Join-RootRelative -Root $Root -RelativePath ([string]$Row.destination)
            try {
                if ((Test-Path -LiteralPath $DestinationPath -PathType Leaf) -and -not (Test-Path -LiteralPath $SourcePath)) {
                    if ((Get-Sha256File -Path $DestinationPath) -ne ([string]$Row.source_sha256).ToLowerInvariant()) {
                        throw 'DESTINATION_HASH_CHANGED_DURING_ROLLBACK'
                    }
                    [System.IO.File]::Move($DestinationPath, $SourcePath)
                }
            }
            catch { [void]$RollbackErrors.Add(('SOURCE_RESTORE_FAILED:{0}:{1}' -f $Row.source, $_.Exception.Message)) }
        }

        $FailureStatus = 'FAILED_CLOSED'
        if ($RollbackErrors.Count -eq 0) { $FailureStatus = 'FAILED_CLOSED_ROLLBACK_PASS' }
        else { $FailureStatus = 'FAILED_CLOSED_ROLLBACK_INCOMPLETE' }
        $FailureReceipt = [pscustomobject]@{
            schema = 'C11DE-DOCUMENTATION-REORG-FAILURE-RECEIPT-V1'
            status = $FailureStatus
            run_id = $RunId
            failure = $FailureMessage
            rollback_errors = @($RollbackErrors.ToArray())
            moves_attempted = $MovedThisRun.Count
            published_outputs = $PublishedOutputs.Count
            no_files_deleted = $true
            manual_review_required = ($RollbackErrors.Count -gt 0)
        }
        if (-not [string]::IsNullOrWhiteSpace($RunRoot) -and (Test-Path -LiteralPath $RunRoot -PathType Container)) {
            try { Write-JsonFile -Path (Join-Path $RunRoot 'DOCREORG_FAILURE_RECEIPT.json') -Value $FailureReceipt } catch { }
        }
        Write-Output ('DOCUMENTATION_REORG_STATUS={0}' -f $FailureStatus)
        Write-Output ('FAILURE={0}' -f $FailureMessage)
        if ($RollbackErrors.Count -gt 0) { Write-Output ('ROLLBACK_ERRORS={0}' -f (@($RollbackErrors.ToArray()) -join ' | ')) }
        else { Write-Output 'ROLLBACK=PASS_FILES_RESTORED_TO_ORIGINAL_PATHS' }
        if (-not [string]::IsNullOrWhiteSpace($RunRoot)) { Write-Output ('FAILURE_RECEIPT_DIRECTORY={0}' -f $RunRoot) }
        exit 1
    }
}
catch {
    Write-Output 'DOCUMENTATION_REORG_STATUS=FAILED_CLOSED_PREWRITE'
    Write-Output ('FAILURE={0}' -f $_.Exception.Message)
    exit 1
}
