# Attempt 5 — one source of truth for the output namespace

Attempt 5 preserves the 59-member source closure and the six-selector capture design from Attempt 4. It changes only the isolated capture-harness output-root allowlist and adds consistency checks.

## Exact namespace

`artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1`

The normalized GDScript allowlist token is `/artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1/`.

This exact value is shared across Policy V4, Execution Manifest V4, Attempt 5 execution contract, adapter constant, GDScript guard and the in-memory executor run-root patch. Adapter preflight and focused tests fail closed if strings diverge or if the executor source does not contain exactly one predecessor namespace token.

## Process limits

- Import: one headless Godot process.
- Capture: one windowed Windows DisplayServer process using GL Compatibility and Dummy audio.
- Six Loop frame-zero SubViewport captures (720×1280 RGB24) and six QImage compositions only.
- 180-second per-process upper bound; fatal script/resource errors abort immediately.
- Output must be outside the invocation-owned temporary project and under the namespace above.

The 49 predecessor files, nine frozen C11-C transitive dependencies and the Attempt 5 harness remain SHA-pinned (59 total). Nine C11-C files are copied into the temporary project only; the active checkout's frozen sources are unchanged.

No full-duration rendering, audio, FFmpeg, FFprobe, mux, dispatch, BatchId, Smoke18, E6 acceptance or release.
