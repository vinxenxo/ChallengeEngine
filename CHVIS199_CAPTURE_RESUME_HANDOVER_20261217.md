# CHVIS199 Capture Resume — 2026-12-17

## Decisive runtime evidence
CHVIS197's one-shot ran all 18 windowed Godot invocations successfully and persisted 234 PNGs (117 native/composed sample pairs), with 18 `INVOCATION_RESULT_V1.json` files in `artifacts/tests/c11e/chvis197_runtime/CH197_3E3B3CBA69FB4334BF0CE03C342DD756/`. The supplied `e6_g4_smoke18_visual_v12.zip` has 18/18 terminal markers, 234/234 PNG SHA matches, 540x960 PNG dimensions, and no A/B/C same-frame native/composed pixel-hash differences.

The runner failed only after Challenge completion in `write_challenge_row_receipts()` -> `image_rgba_hash()` at the old `ptr.setsize(...)` call. PySide6 6.11 exposes `QImage.constBits()` as `memoryview`, which does not implement `setsize()`. The same incompatible call existed in `qimage_format_raw()` used by Loop/Drill, so both sites are fixed in the CHVIS199 runner via a shared memoryview-safe buffer reader that validates `sizeInBytes()` and strips row padding correctly.

## Recovery architecture
CHVIS197 remains failed/consumed; do not retry it. CHVIS199 is a distinct one-shot continuation. It verifies source manifest, CHVIS197 P14 marker, failed-state traceback, all source runtime authorizations, logs, invocation result JSON, image hashes/dimensions and exact output membership. It imports the 18 completed Challenge results read-only; it does not launch Godot or modify source PNGs. It then writes the six Challenge row receipts in a new G4 V14 root and continues Loop then Drill using unchanged approved sources and compositor.

## Scope/invariants
18 top-level rows; six Challenge, six Loop, six Drill; 8,370 pixel compositions; 306 review PNGs. Existing Challenge capture = 18 invocations, 117 pairs, 234 PNGs reused. New Godot process count in CHVIS199 = 0. Loop = 3,990 LSEQ direct-capture QImage compositions. Drill = 4,380 existing MP4 video-only FFmpeg RGB24 -> QImage compositions. Concurrency 1, STOP_FIRST_FAILURE. No audio decode/generation/playback, WAV mutation, D3, FFprobe, mux, encode, dispatch, G5, or release. No changes to scenarios, seeds, sample selections, envelopes/editorial, functional arguments or composition rules.

## Immediate operation
Install `SMOKE18_CHVIS199_CAPTURE_RESUME_SUCCESSOR_20261217_V1.zip` with its materializer in PowerShell 5.1 using validate-only, apply pass 1 and apply pass 2. Run `c11e_smoke18_g4_resume_runner_chvis198_v1.py --preflight-only`, then once `--execute`. Execution must print `CHVIS199_CHALLENGE_CAPTURE_SOURCE=PASS; INVOCATIONS=18/18; PAIRS=117; PNG=234; GODOT_RELAUNCH=0` before proceeding. It imports Challenge capture evidence and starts only the receipt/Loop/Drill continuation. Never run CHVIS197 again.


## CHVIS199 recovery note — 2026-12-17

CHVIS198 is preserved as a failed, consumed continuation. Its progress display indexed `data["invocation"]["path"]`, but the descriptor JSON does not contain `path`; the correct source is `data["candidate"]["invocation_descriptor_path"]`. The CHVIS198 apply materializer also had a `str`/`bytes` sidecar write mismatch. CHVIS199 fixes both without re-running CHVIS197 Godot captures. All 18 Challenge invocations and 234 PNGs remain the immutable source; CHVIS199 imports them and continues with Challenge receipts, Loop and Drill. The CHVIS198 partial apply control state and failed one-shot are preserved; CHVIS199 uses a distinct output root and apply-control directory.
