# Runbook — L4 six-selector executor V1

## Install

Open Windows PowerShell 5.1. Extract the ZIP to a fresh external directory. Run:

```powershell
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$PackageRoot = 'C:\PATH\TO\FRESH\EXTRACT'
$PackageZip = 'C:\PATH\TO\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTOR_V1.zip'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File 'C:\PATH\TO\INSTALL_C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTOR_V1.ps1' `
  -ProjectRoot $ProjectRoot -PackageRoot $PackageRoot -PackageZip $PackageZip
```

Keep the installer outside the checkout. The installer validates its own adjacent sidecar, ZIP SHA/bytes/sidecar, both package manifests, all payload bytes/hashes, archive inventory, frozen C11-C/D4.8 and five exact predecessor pins before its ADD_ONLY transaction. It is transactional with same-directory `CreateNew` temporaries, `Flush(true)`, atomic moves and owned-postimage rollback.

## Focused tests

```powershell
$PythonExe = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$InstallerSource = 'C:\PATH\TO\INSTALL_C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTOR_V1.ps1'
if (-not (Test-Path -LiteralPath $InstallerSource -PathType Leaf)) { throw 'EXTERNAL_INSTALLER_SOURCE_MISSING' }
$PriorInstallerSource = $env:C11E_L4_EXEC_INSTALLER_SOURCE
try {
    $env:C11E_L4_EXEC_INSTALLER_SOURCE = $InstallerSource
    & $PythonExe -B -m unittest discover -s (Join-Path $ProjectRoot 'tests\c11e\e6_l4_loop_six_selector_executor_v1') -p 'test_*.py' -v
    if ($LASTEXITCODE -ne 0) { throw 'L4_EXECUTOR_TESTS_FAILED; preserve evidence' }
} finally {
    if ($null -eq $PriorInstallerSource) { Remove-Item Env:\C11E_L4_EXEC_INSTALLER_SOURCE -ErrorAction SilentlyContinue }
    else { $env:C11E_L4_EXEC_INSTALLER_SOURCE = $PriorInstallerSource }
}
```

Expected builder result for this overlay: 48/48 PASS. The target Windows interpreter is fixed at 3.13.14 and PySide6 6.11.2.

## Hash-bound approval — separate operator action

Review the exact policy and manifest files and the authorization template. Do not edit either pinned source file. Copy `definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_TEMPLATE_V1.json` to:

`definitions\c11e\test_only\C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json`

The template is deliberately unapproved. Fill both approval statuses as `APPROVED`, preserve the exact SHA-256 values, provide ISO-8601 UTC approval timestamps and an operator identity, and set `execution_authorized` to `true` only if both documents and the bounded scope are expressly approved. Any missing/mismatched field causes a stop before a Godot process is launched.

## Execute — only after the record is approved

```powershell
$Runner = Join-Path $ProjectRoot 'tools\c11d\d9\RUN_C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTOR_V1.ps1'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $Runner `
  -ProjectRoot $ProjectRoot -PythonExe $PythonExe `
  -GodotExe 'C:\EXACT\PATH\TO\godot.exe' -Execute
if ($LASTEXITCODE -ne 0) { throw 'L4_EXECUTOR_FAILED; preserve all partial evidence; do not retry' }
```

The live Godot binary must be exactly SHA-256 `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`, 179589128 bytes, with version banner `4.7.1.stable.mono.official.a13da4feb`. The first Godot invocation verifies that banner; the second captures six frame-zero buffers. The QImage consumer is loaded in-process and must match its pinned source identity. Its exact call signature is `compose_rgb24_image(source_bytes, 720, 1280)`; no parameter heuristics are permitted.

## Evidence and stop policy

Expected successful state is `PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW`, six per-selector source/composite pairs, six selector receipts, report, global receipt and SHA sidecar. Inspect all 12 PNGs before recording visual review. A failure after capture preserves raw frames and failure reports; no same-run retry or new run without operator review.

No Smoke18, full-duration rendering, audio/music, FFmpeg/FFprobe, mux, dispatch, BatchId, E6 acceptance, release, C11-C mutation or D4.8 modification is in scope.
