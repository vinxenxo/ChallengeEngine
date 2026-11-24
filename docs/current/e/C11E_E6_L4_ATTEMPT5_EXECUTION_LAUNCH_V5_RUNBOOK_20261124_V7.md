# L4 Attempt 5 Execution Launch V5 Runbook V7 — 2026-11-24

## Purpose
Provides a new explicit runner after V4 installation PASS. It calls only the new V5 adapter, which is derived from the V4 evidence-contract adapter with exactly three reviewed changes: unique V5 authorization path, V5 record ID, and a V5-specific fresh-consent token. It never invokes the old V3 runner.

## Verified predecessor state
- V4 installer: `PASS_ADD_ONLY`, 17/17 added, 33/33 tests; receipt SHA `73fb0ab830861cf313d1baeb523b3b7af51ea0e4a1e2fe428a7ee74e1d78ce84`.
- V4 adapter SHA `f87422bdbf08e42942d2bf4fddec6d06b29546f430a8c3977452a2bb3d9ceee1`, 39232 bytes.
- Policy V4 SHA `1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`; Manifest V4 SHA `9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`.
- Frozen C11-C manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.

## Install
Run `INSTALL_C11E_E6_L4_ATTEMPT5_EXECUTION_LAUNCH_V5.ps1` with `ProjectRoot`, `PackageRoot`, `PythonExe`. Installer is non-interactive and ADD_ONLY. It verifies all pins, receipt, policies, adapter predecessor, and read-only evidence audit before copy; then runs bounded tests with concurrent stdout/stderr draining.

## Execute
```powershell
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$Godot = Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe'
$Runner = Join-Path $Project 'tools\c11d\d9\RUN_C11E_E6_L4_ATTEMPT5_EXECUTION_LAUNCH_V5.ps1'
& (Join-Path $PSHOME 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File $Runner -ProjectRoot $Project -PythonExe $Python -GodotExe $Godot
$RunExit=$LASTEXITCODE
if ($RunExit -ne 0) { throw "ATTEMPT5_V5_FAILED: exit=$RunExit; preserve evidence; no retry" }
```

## Interactive responses
1. Acknowledge: `ACKNOWLEDGE_ATTEMPT5_V4_REPAIR_FOUND_AND_FIXED_V3_PREDECESSOR_RUNNER_PIN_MISMATCH_NO_GODOT_LAUNCH_OCCURRED`
2. Operator identity: `Vicente`
3. Policy approval: `APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`
4. Manifest approval: `APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`
5. Fresh scope consent: `AUTHORIZE_ATTEMPT5_EXECUTION_LAUNCH_V5_L4_SIX_LOOP_FRAME_ZERO_QIMAGE_ONLY`

Runner trims surrounding whitespace before exact token comparison. Do not reuse earlier consent records. New V5 authorization path is `definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EXECUTION_LAUNCH_V5.json`.

## Safety
The read-only evidence audit runs before all interactive approvals and before authorization. The V5 adapter then repeats complete source/policy/Godot pin checks and performs the in-memory executor namespace patch before writing the authorization. One Godot import process is headless; capture runs windowed Windows Display + GL Compatibility + Dummy audio. Six frame-zero Loop captures + six QImage only. No Smoke18, full duration, audio, FFmpeg, FFprobe, mux, dispatch, BatchId, release or promotion.

If Godot starts and then fails, preserve authorization and all partial evidence; no automatic retry.
