# C11-E L4 Attempt 3 — Live Renderer Fix Runbook V1

Date: 2026-11-23. Scope: repair the L4 capture launch mode only.

## 1. Attempt 2 forensic conclusion

The Attempt 2 runner completed the 17/17 read-only preparation audit, validated the 6/6 selector matrix, checked the 30 R1P transitive pins, 20 L2 V4 pins, 44 combined capture paths, QImage module, 49-member temporary project closure, and Python 3.13.14 / PySide6 6.11.2. It created authorization record SHA-256 `f8c1f2e0932f38072a0fe09be035125cd5db5203e11cfd93d91a6e906b1769e7`.

Execution then stopped with `ExecutorError:GODOT_CAPTURE_TIMEOUT_AFTER_180S`. The executor's import process and capture process are distinct. Static source inspection proves the import uses `--headless --editor --import --quit` and the capture also used `--headless`, even though the pinned `CaptureLoopSelectors.gd` awaits `RenderingServer.frame_post_draw` and reads a rendered `SubViewport` texture.

Godot's documented headless mode disables rendering and window management and makes RenderingServer functions return dummy values. The timeout is therefore explained by a deterministic mode mismatch; it is not evidence of a bad selector pin. No QImage composition occurred. Preserve Attempt 2 authorization, report, receipt and partial logs. Do not rerun its V2 runner.

## 2. Exact correction

The new adapter imports the original SHA-pinned executor/preparation source bytes and applies a single in-memory process-launch patch:

- `GODOT_IMPORT`: unchanged, still `--headless --editor --path ... --import --quit`.
- `GODOT_CAPTURE`: remove its sole `--headless`; explicitly use `--display-driver windows --rendering-method gl_compatibility --audio-driver Dummy --windowed --resolution 320x240 --verbose --log-file <run-root>/godot_capture.live.log`.
- Existing C11-C scene/script files, `CaptureLoopSelectors.gd`, executor V1, preparation V1.7, policies, manifest, L3/L2 evidence, and D4.8 V2 remain byte-identical.

The 720x1280 capture still comes from the fixed SubViewport; the 320x240 host window is not the captured canvas and does not set capture dimensions. The capture remains silent, frame-zero only, and TEST_ONLY.

## 3. Install

Unzip the overlay to a dedicated Downloads folder. From Windows PowerShell 5.1:

```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Overlay = Join-Path $env:USERPROFILE 'Downloads\C11E_E6_L4_ATTEMPT3_LIVE_RENDERER_FIX_V1_20261123'
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$Installer = Join-Path $Overlay 'INSTALL_C11E_E6_L4_ATTEMPT3_LIVE_RENDERER_FIX_V1.ps1'
& (Join-Path $PSHOME 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File $Installer -ProjectRoot $Project -PackageRoot $Overlay -PythonExe $Python
if ($LASTEXITCODE -ne 0) { throw 'ATTEMPT3_OVERLAY_INSTALL_FAILED; preserve installer evidence; do not retry blindly' }
```

The installer is ADD_ONLY. It checks PowerShell 5.1 AST, exact source/predecessor pins, the Attempt 2 authorization SHA, Attempt 2 prep report/receipt hashes, Python/PySide identity, staged Python compilation and the new focused tests. It creates its own install receipt. It does not run Godot, QImage, media, Smoke18 or authorization.

## 4. Run — one bounded Attempt 3

Use the exact Godot path pinned for Attempt 2 (bytes 179589128, SHA-256 `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`):

```powershell
$Godot = Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe'
$Runner = Join-Path $Project 'tools\c11d\d9\RUN_C11E_E6_L4_ATTEMPT3_LIVE_RENDERER_V1.ps1'
& (Join-Path $PSHOME 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File $Runner -ProjectRoot $Project -PythonExe $Python -GodotExe $Godot -Mode Execute
$RunExit = $LASTEXITCODE
if ($RunExit -ne 0) { throw "ATTEMPT3_FAILED: exit=$RunExit; PRESERVE AUTHORIZATION AND PARTIAL EVIDENCE; NO RETRY" }
```

The runner first verifies all source and Attempt 2 evidence pins, then asks:

1. `ACKNOWLEDGE_ATTEMPT_2_GODOT_CAPTURE_TIMED_OUT_IN_HEADLESS_MODE_PARTIAL_EVIDENCE_PRESERVED`
   - Enter exactly: `ACKNOWLEDGE_ATTEMPT_2_GODOT_CAPTURE_TIMED_OUT_IN_HEADLESS_MODE_PARTIAL_EVIDENCE_PRESERVED`
2. `Enter your actual operator identity`
   - Enter: `Vicente`
3. `AUTHORIZE_ATTEMPT_3_L4_FRAME_ZERO_WINDOWED_RENDERER_ONLY`
   - Enter exactly: `AUTHORIZE_ATTEMPT_3_L4_FRAME_ZERO_WINDOWED_RENDERER_ONLY`

This creates a new Attempt 3 authorization record using CreateNew. It supersedes only the Attempt 2 authorization record and does not approve Smoke18. The capture may show a small 320x240 Godot window while it runs. Do not interact with it. Each Godot process retains the pinned executor 180-second timeout. The process is bounded to two Godot launches and six QImage compositions. If it fails after a Godot process starts, stop; preserve logs/evidence; no automatic or manual retry of Attempt 3.

## 5. Expected success and evidence review

Expected marker:

`L4_ATTEMPT3_EXECUTION_RECEIPT=PASS; SELECTORS=6/6; GODOT=2; QIMAGE=6; SMOKE18=FALSE`

Preserve the `OUTPUT_ROOT`, report/receipt hashes, launch trace, `godot_capture.live.log`, stdout/stderr logs, and all 12 PNGs. Human visual review of all six source/composite pairs is still required. L4 does not set E6 accepted.

## 6. Still prohibited / next gate

No full-duration Loop render, FFmpeg, FFprobe, audio generation, mux, dispatch, BatchId, production renderer, or Smoke18 run. `E6_ACCEPTED=0`, `release_authority=NONE`, D4.8 V2 remains BLOCKED and immutable, and C11-C remains frozen. After L4 passes and all 12 stills are visually reviewed, continue Smoke18 G0/G1: reconcile the six Loop source lineages and implement/qualify the D-owned Option C consumer. Full Smoke18 still requires its own policy, exact manifest, approvals and authorization.
