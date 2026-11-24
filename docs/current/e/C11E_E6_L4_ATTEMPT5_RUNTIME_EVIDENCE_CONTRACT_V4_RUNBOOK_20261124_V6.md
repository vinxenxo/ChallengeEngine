# L4 Attempt 5 Runtime Evidence Contract V4 Runbook V6

## Purpose
Correct the incomplete V3 treatment of historical Godot runtime diagnostics. V3 installer allowed runtime-log drift, but V3 adapter still used exact SHA pins in `ATT3_DIAGNOSTIC_PINS` and `ATT4_DIAGNOSTIC_PINS`. V4 changes both layers consistently.

## Evidence policy
- Exact SHA: frozen source, executor/preparation modules, policies/manifests, authorization records, install receipts, preparation receipt/report/closure, Attempt4 receipt/report/project closure, Attempt3 receipt and rendered E6-L-01 PNG.
- Semantic-only: Attempt3/Attempt4 `godot_capture.stdout.log`, `godot_capture.stderr.log`, `godot_capture.live.log` and `godot_capture_launch.json`.
- Semantic validation checks bounded file size, required diagnostic markers, headless=false, Windows DisplayServer, GL Compatibility, Dummy audio, exact harness path, expected output namespace and `NO_SMOKE18` scope.
- The Attempt4 `.NET: Failed to load project assembly` stderr marker is recorded as non-fatal context; it is not treated as the cause of exit 2. The actual block marker is the harness namespace guard.

## Install
Installer runs a read-only `--mode audit-evidence` preflight, then focused unit tests with concurrent stdout/stderr draining and a 120-second timeout, then performs strict ADD_ONLY copy. No authorization/Godot during install.

## Execute
The new runner asks for: acknowledgement `ACKNOWLEDGE_ATTEMPT_5_V3_ADAPTER_RAW_RUNTIME_LOG_HASH_MISMATCH_NO_GODOT_LAUNCH`; operator identity; exact V4 Policy and Manifest hashes; fresh consent `AUTHORIZE_ATTEMPT_5_RUNTIME_EVIDENCE_CONTRACT_V4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY`. It then invokes the new adapter.

Full preflight and executor patch must complete before writing the new authorization record. If any static check fails, no authorization record and no Godot process may be created. A post-launch failure is one-shot: preserve evidence, no retry.

## Scope
Six Loop frame-zero source captures and six QImage composites only. Import remains headless; capture uses Windows DisplayServer + GL Compatibility + Dummy audio. No full-duration render, audio, FFmpeg, FFprobe, mux, dispatch, BatchId, Smoke18 acceptance or release.
