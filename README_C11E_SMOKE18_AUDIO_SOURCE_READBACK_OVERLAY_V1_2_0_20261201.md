# C11-E Smoke18 Drill Audio Source Readback Overlay V1.2.0 — 2026-12-01

## Purpose and scope

This overlay advances the Smoke18 visual/audio path without generating media. It adds a read-only Drill audio-source readback that consumes the operator's exact PLAN_ONLY and visual fixture evidence and audits all 18 existing Drill A/B/C WAV files plus all 30 native source components. It does not execute Challenge or Loop; their remaining gaps and sequencing are recorded in the packaged roadmap and family gap matrix.

Smoke18 remains exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill. The goal is full visual and audio closure across all three families. This overlay is a test-only source audit, not an E6 production execution.

## Exact Drill evidence inputs

PLAN_ONLY:

- Run: `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`
- Report SHA-256: `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4`
- Receipt SHA-256: `6d00285750ed98787a1268899eecb7fe25cab2026801973194e716fcf0a46152`

Visual fixture readback:

- Run: `DRILLE6VISUALTEST_20261201T195905Z_AB887645`
- Report SHA-256: `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699`
- Receipt SHA-256: `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`

The visual result is 18 QImage compositions (PRE_ROLL, representative GAME, END_CTA per row), not a full 4,380-frame render. It is not a final MP4 or acceptance.

## Package contents

- Direct-checkout PowerShell 5.1 installer, uniquely named (no `rehearse.ps1`).
- `tools/c11d/d9/c11e_e6_drill_audio_source_readback_v1.py`.
- 11 unit tests for WAV PCM metadata, hash/size, signal thresholds and A/B/C seed/content identity.
- Updated current authority, full-family roadmap, document index and E6 phase ledger.
- Drill audio readback contract and all-family executor gap matrix.
- Direct-install contract JSON/Markdown.
- README, iteration compliance record, first prompt, continuation master prompt and next-window prompt.

All project documents and prompts are payload members of this ZIP and will be added to their documented repository destinations by the installer. No separate Library uploads are required or made.

## Install rules — single checkout only

Only the active checkout is permitted:

`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

The installer reads the ZIP directly and writes only the fifteen declared ADD_ONLY payloads to that same checkout after exact receipt-bound approval. It never copies, clones, mirrors, stages or recursively duplicates the checkout. It contains no `robocopy` path. Verify is read-only and writes only an external receipt.

### 1. Download and verify the archive

Keep these names exact:

- `C11E_SMOKE18_AUDIO_SOURCE_READBACK_OVERLAY_V1_2_0_20261201.zip`
- Matching `.sha256` sidecar.

The installer has to be extracted from the ZIP into Downloads (not the project). This is only the small overlay installer, not a checkout copy. Example PowerShell 5.1 extraction of the single installer member:

```powershell
$ErrorActionPreference = 'Stop'
$Archive = 'C:\Users\vinxe\Downloads\C11E_SMOKE18_AUDIO_SOURCE_READBACK_OVERLAY_V1_2_0_20261201.zip'
$InstallerName = 'C11E_SMOKE18_AUDIO_SOURCE_READBACK_DIRECT_INSTALLER_V1_2_0_20261201.ps1'
$Installer = Join-Path (Split-Path -Parent $Archive) $InstallerName
Add-Type -AssemblyName System.IO.Compression.FileSystem
$Zip = [System.IO.Compression.ZipFile]::OpenRead($Archive)
try {
    $Entry = $Zip.GetEntry($InstallerName)
    if ($null -eq $Entry) { throw 'INSTALLER_MEMBER_MISSING_FROM_ARCHIVE' }
    if (Test-Path -LiteralPath $Installer) { throw 'INSTALLER_DOWNLOAD_DESTINATION_ALREADY_EXISTS' }
    $InputStream = $Entry.Open()
    try {
        $OutputStream = [IO.File]::Open($Installer, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
        try { $InputStream.CopyTo($OutputStream) } finally { $OutputStream.Dispose() }
    } finally { $InputStream.Dispose() }
} finally { $Zip.Dispose() }
Unblock-File -LiteralPath $Installer
```

### 2. Run read-only Verify in native Windows PowerShell 5.1

```powershell
$ErrorActionPreference = 'Stop'
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Archive = 'C:\Users\vinxe\Downloads\C11E_SMOKE18_AUDIO_SOURCE_READBACK_OVERLAY_V1_2_0_20261201.zip'
$Installer = 'C:\Users\vinxe\Downloads\C11E_SMOKE18_AUDIO_SOURCE_READBACK_DIRECT_INSTALLER_V1_2_0_20261201.ps1'
$ReceiptDir = 'C:\Users\vinxe\Downloads\CE1_DRILL_AUDIO_V120_RECEIPTS'
$ExpectedSha256 = '<INSERT THE ZIP SHA-256 FROM THE PROVIDED SIDECAR>'

$Sidecar = (Get-Content -LiteralPath ($Archive + '.sha256') -Raw).Trim()
$ExpectedSidecar = $ExpectedSha256 + '  ' + [IO.Path]::GetFileName($Archive)
if ($Sidecar -cne $ExpectedSidecar) { throw 'ARCHIVE_SIDECAR_IDENTITY_MISMATCH' }
New-Item -ItemType Directory -Path $ReceiptDir -Force | Out-Null
Unblock-File -LiteralPath $Installer
& $Installer -Mode Verify -ProjectRoot $ProjectRoot -ArchivePath $Archive -ReceiptDir $ReceiptDir -ExpectedArchiveSha256 $ExpectedSha256
```

Verify must report `INSTALLER_VERIFY=PASS_READ_ONLY`, 9/9 pins, 15 destinations and 15 absent destinations, no collisions, `INSTALLER_FULL_CHECKOUT_COPY=NOT_PERFORMED`, `INSTALLER_STAGED_CHECKOUT=NOT_CREATED`, and no project mutation. Do not proceed on any mismatch or error. Review the emitted preflight receipt and sidecar before Apply.

Apply uses the archive SHA, exact active root and preflight receipt SHA in the distinct approval token. It is not run by this package builder. Use the template in `docs/history/c11e/overlays/DRILL_AUDIO_V120/C11E_SMOKE18_AUDIO_READBACK_INSTALL_CONTRACT_V1_20261201.md` after the Verify receipt has been reviewed.

## 3. Execute the Drill audio source readback after Apply

In PowerShell 5.1:

```powershell
$ErrorActionPreference = 'Stop'
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$PythonExe = 'C:\Users\vinxe\AppData\Local\Programs\Python\Python313\python.exe'
$Script = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_drill_audio_source_readback_v1.py'
if ((& $PythonExe --version 2>&1 | Out-String).Trim() -ne 'Python 3.13.14') { throw 'PYTHON_31314_REQUIRED' }
$PreviousBytecode = $env:PYTHONDONTWRITEBYTECODE
try {
    $env:PYTHONDONTWRITEBYTECODE = '1'
    & $PythonExe $Script --project-root $ProjectRoot
    if ($LASTEXITCODE -ne 0) { throw "DRILL_AUDIO_SOURCE_READBACK_EXIT=$LASTEXITCODE" }
}
finally {
    if ($null -eq $PreviousBytecode) { Remove-Item Env:\PYTHONDONTWRITEBYTECODE -ErrorAction SilentlyContinue }
    else { $env:PYTHONDONTWRITEBYTECODE = $PreviousBytecode }
}
```

Expected status:

`DRILL_E6_AUDIO_SOURCE_READBACK_STATUS=PASS_6_ROW_18_EXISTING_WAV_PCM_SOURCE_READBACK_TEST_ONLY`

Expected counts: 6 rows, 18 WAVs, 30 components rehashed pre/post, 11 pins pre/post, six A/B repeat pairs, six C changed-seed variants. Output is JSON report/receipt/sidecars under `artifacts/tests/c11e/e6_drill_audio_source_readback_v1/`. Source media are read-only.

## Next Smoke18 work

- Drill: after audio source readback, implement/qualify full-frame D-owned silent E6 composition; future A/B/C binding/mux only after G4/G5.
- Challenge: preserve closed G2; five rows fresh, CH004 anchor-only; complete CH004 listening/fixture predicate and D-owned six-selector execution seam.
- Loop: preserve LSEQ; operator source-branch/lineage/colorimetry/resampler decisions first, then the full-duration executor.
- Reconcile all 18 rows; G3b/Matrix freeze; successor G4; independent one-shot G5; only then final media/A/V QA.

Current governance remains `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; G3b incomplete; G4 BLOCKED; G5 NOT AUTHORIZED; release authority NONE. This overlay does not authorize audio playback/generation, media output, encode, mux, FFprobe, Godot, dispatch, or batch IDs.
