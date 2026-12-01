# C11E Smoke18 Drill Full-Frame Visual Readback Overlay V1.3.0

## What this overlay does

Adds one new TEST_ONLY gate: consume all 4,380 frames from the six already existing Drill native gameplay MP4s, passing every frame through the existing D-owned E4C QImage consumer in memory. It verifies all three previously accepted Drill evidence chains first (PLAN_ONLY, sampled visual and WAV source readback), all 11 adapter pins, and 30 native components before/after.

Expected status: `PASS_6_ROW_4380_FRAME_FULL_IN_MEMORY_QIMAGE_COMPOSITION_TEST_ONLY`.

It writes only JSON report/receipt and SHA-256 sidecars under:

`artifacts/tests/c11e/e6_drill_full_frame_visual_readback_v1/<RUN_ID>/`

It does not create PNG, MP4, WAV or other media. FFmpeg is decode-only to stdout; FFprobe, Godot, audio playback/generation, mux, encode and dispatch are not used.

## Contents

The ZIP includes the helper, 26 unit tests, full-frame visual contract, machine receipt schema, install contract, current authority, roadmap, index, phase ledger, family gap matrix, compliance record, README and all three continuity prompts. No documentation needs to be downloaded separately or manually placed.

## Install rules

- Target the one primary checkout only: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Run native Windows PowerShell 5.1. The installer performs its own AST parse before operations.
- Download ZIP and `.sha256` sidecar into `Downloads`.
- Extract only the versioned installer member from the ZIP into `Downloads`; do not extract the ZIP into the project.
- First run `-Mode Verify`. It must be read-only and emit 9/9 pins, 15 destinations and zero project mutation.
- Review the external Verify receipt and its sidecar. Apply requires a separate exact archive-SHA / active-root / preflight-receipt-bound token. Do not reuse tokens from prior overlay versions.
- The installer streams declared payload entries to absent destinations in the primary checkout. It must not copy, clone, mirror, stage or duplicate the checkout and must not run robocopy. No `Apply` until Verify is PASS and the operator intentionally supplies the version-specific approval.

## Execution prerequisites after Apply

Python `3.13.14`, PySide6 `6.11.2`, and FFmpeg on PATH or `FFMPEG_BIN`. FFmpeg version output is checked; FFprobe is not needed.

Command:

```powershell
$ErrorActionPreference = 'Stop'
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$PythonExe = 'C:\Users\vinxe\AppData\Local\Programs\Python\Python313\python.exe'
$Script = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_drill_full_frame_visual_readback_v1_3_0.py'
$ExpectedScriptSha256 = 'e1f33800b4ed6f55ebc51df555039d9a7dd84c2be26f2d7cb4c7db7b4199839c'
$ActualScriptSha256 = (Get-FileHash -LiteralPath $Script -Algorithm SHA256).Hash.ToLowerInvariant()
if ($ActualScriptSha256 -cne $ExpectedScriptSha256) { throw 'DRILL_FULL_FRAME_HELPER_SHA256_MISMATCH' }
$PythonVersion = (& $PythonExe --version 2>&1 | Out-String).Trim()
if ($PythonVersion -ne 'Python 3.13.14') { throw "PYTHON_VERSION_MISMATCH: $PythonVersion" }
$PreviousBytecode = $env:PYTHONDONTWRITEBYTECODE
try {
    $env:PYTHONDONTWRITEBYTECODE = '1'
    & $PythonExe $Script --project-root $ProjectRoot
    if ($LASTEXITCODE -ne 0) { throw "DRILL_FULL_FRAME_READBACK_EXIT=$LASTEXITCODE" }
}
finally {
    if ($null -eq $PreviousBytecode) { Remove-Item Env:\PYTHONDONTWRITEBYTECODE -ErrorAction SilentlyContinue }
    else { $env:PYTHONDONTWRITEBYTECODE = $PreviousBytecode }
}
```

The report will prove 6 rows / 4,380 frames / 4,380 QImages in memory; PRE_ROLL 540, GAME 3,300, END_CTA 540; 30 source component rehashes pre/post; and 11 pins pre/post. The helper also emits phase and row proof hashes, not image files.

## Interpretation and boundaries

This gate proves full-frame silent visual/layout consumption for Drill only. It does not prove audio playback, mix review, synchronization, final media output, or Smoke18 acceptance. Existing WAVs are not read by this visual gate; their separate V1.2.1 readback has already PASSed and is cross-linked by report/receipt SHA.

Do not repeat accepted PLAN_ONLY, 18-QImage sample or 18-WAV readback. Do not repeat Challenge G2 or Loop LSEQ. Continue the separate Challenge six-selector/CH004 and Loop branch/colorimetry/resampler work. Global status remains `E6_ACCEPTED=0/18`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`.
