# C11-E Smoke18 Audio Source Readback Overlay V1.2.2 — 2026-12-01\n\n## Why V1.2.2 exists\n
V1.2.1's WAV auditor fix is retained (14/14 tests, compile PASS). Its installer Verify failed before destination checks because installer line 113 expected legacy schema `C11E-DRILL-DIRECT-ACTIVE-INSTALL-CONTRACT-V1` while the package manifest correctly carried `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_1`. No Apply occurred and no checkout mutation was made.

V1.2.2 fixes the exact schema contract. Its installer and manifest both require `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_2`. It additionally checks exact active root binding, receipt requirements, read-only preflight flags, 9 pins / 15 destinations and the four no-duplicate-checkout flags. The V1.2.1 readback code/test names and behavior are retained.

## Package contents

One ZIP includes the versioned direct installer, V1.2.1 readback executable, 14-test suite, install contract JSON/Markdown, audio source contract V3, full-family gap matrix V3, authority V248, roadmap V166, index V179, ledger V57, compliance record, README and all three continuity prompts. Do not upload documentation separately to Library.

## Safety model

Only `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` is allowed. Fifteen ADD_ONLY destinations, nine protected pins. Native Windows PowerShell 5.1 AST required. Installer reads and hashes ZIP members directly; no full checkout copy, clone, mirror, staging, `robocopy` or ZIP extraction into the project. Verify is read-only and writes only an external receipt. Apply requires a distinct exact archive/root/receipt-bound token. Temp paths <=220 chars.

## 1. Extract only the installer member to Downloads

Set `$Archive` to the downloaded ZIP and extract only `C11E_SMOKE18_AUDIO_SOURCE_READBACK_DIRECT_INSTALLER_V1_2_2_20261201.ps1` into the same Downloads directory, with `[IO.FileMode]::CreateNew`. Never extract the archive to the checkout. The installer is inside the ZIP; its exact member SHA is checked by Verify.

## 2. Direct Verify

Use native Windows PowerShell 5.1:

```powershell
$ErrorActionPreference = 'Stop'
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Archive = 'C:\Users\vinxe\Downloads\C11E_SMOKE18_AUDIO_SOURCE_READBACK_OVERLAY_V1_2_2_20261201.zip'
$Installer = 'C:\Users\vinxe\Downloads\C11E_SMOKE18_AUDIO_SOURCE_READBACK_DIRECT_INSTALLER_V1_2_2_20261201.ps1'
$ReceiptDir = 'C:\Users\vinxe\Downloads\CE1_DRILL_AUDIO_V122_RECEIPTS'
$ExpectedSha256 = '<EXACT_SHA256_FROM_DELIVERY>'
$Sidecar = (Get-Content -LiteralPath ($Archive + '.sha256') -Raw).Trim()
if ($Sidecar -cne ($ExpectedSha256 + '  ' + [IO.Path]::GetFileName($Archive))) { throw 'ARCHIVE_SIDECAR_IDENTITY_MISMATCH' }
New-Item -ItemType Directory -Path $ReceiptDir -Force | Out-Null
Unblock-File -LiteralPath $Installer
& $Installer -Mode Verify -ProjectRoot $ProjectRoot -ArchivePath $Archive -ReceiptDir $ReceiptDir -ExpectedArchiveSha256 $ExpectedSha256
```

Expected: `INSTALLER_VERIFY=PASS_READ_ONLY`, 9/9 pins, 15 absent destinations, `INSTALLER_PROJECT_MUTATION=NONE`, no full checkout copy and no stage. Review the complete receipt. Verify is not Apply authorization.

## 3. Apply only after reviewing Verify

Approval template:

`AUTHORIZE_C11E_SMOKE18_DRILL_AUDIO_READBACK_DIRECT_ACTIVE_ADD_ONLY_V1_2_2|<archive_sha256>|C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS|<preflight_receipt_sha256>`

Use the receipt path/hash and installer values from the actual Verify result. No previous package token or receipt may be reused.

## 4. One readback after Apply

Run with Python 3.13.14:

```powershell
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$PythonExe = 'C:\Users\vinxe\AppData\Local\Programs\Python\Python313\python.exe'
$Script = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_drill_audio_source_readback_v1_2_1.py'
$ExpectedScriptSha256 = '9a51fdc0386fbc1b452d50af3aa2b53d44d64497571cae929eab26adeede23d1'
$Actual = (Get-FileHash -LiteralPath $Script -Algorithm SHA256).Hash.ToLowerInvariant()
if ($Actual -cne $ExpectedScriptSha256) { throw 'DRILL_AUDIO_READBACK_SCRIPT_SHA256_MISMATCH' }
$PreviousBytecode = $env:PYTHONDONTWRITEBYTECODE
try {
    $env:PYTHONDONTWRITEBYTECODE = '1'
    & $PythonExe $Script --project-root $ProjectRoot
    if ($LASTEXITCODE -ne 0) { throw "DRILL_AUDIO_READBACK_EXIT=$LASTEXITCODE" }
}
finally {
    if ($null -eq $PreviousBytecode) { Remove-Item Env:\PYTHONDONTWRITEBYTECODE -ErrorAction SilentlyContinue }
    else { $env:PYTHONDONTWRITEBYTECODE = $PreviousBytecode }
}
```

This reads the 18 existing A/B/C WAVs and rehashes all 30 native components and 11 pins pre/post. It writes JSON evidence only. No playback, source modification, audio generation, FFmpeg, FFprobe, Godot, encode, mux, or media files.

## After readback

Continue full Smoke18: Drill full-frame silent composition; Challenge CH004 listening/fixture and six-selector execution; Loop source-branch/lineage/colorimetry/resampler decisions and full-duration execution. Preserve closed G0/G1/G2/E4C/G3. `E6_ACCEPTED=0/18`, G3b incomplete, G4 blocked, G5 not authorized, release authority none.
