# L4 Attempt 2 — Root Cause and Attempt 3 Correction V1

## Incident result

Attempt 2 passed the preflight and authorization gates but failed in Godot capture with `ExecutorError:GODOT_CAPTURE_TIMEOUT_AFTER_180S`. Console evidence:

- Preparation output root: `artifacts/tests/c11e/e6_l4_loop_six_selector_capture_preparation_v1/E6L4SIXPREP_20261123T202155Z_4CC6766A`
- Preparation report SHA-256: `bece95c6e12ebb3f482d58dda6d3c52c82b0c88f64e1554702db3c11a1062958`
- Preparation receipt SHA-256: `4de40f95a0eaa98a23ed5f64da10997a83086031f78f91f7102540fd077c9c5e`
- Attempt 2 authorization record SHA-256: `f8c1f2e0932f38072a0fe09be035125cd5db5203e11cfd93d91a6e906b1769e7`
- Preparation: 17/17; selectors 6/6; R1P pins 30; L2 capture pins 20; combined paths 44; temporary closure 49; Godot preflight exact; no QImage, FFmpeg, FFprobe, audio, mux, dispatch or BatchId.

The runner created the Attempt 2 authorization, launched the import process and then launched the capture process. The failure signature identifies `GODOT_CAPTURE`, not `GODOT_IMPORT`. No QImage composition completed.

## Source-level root cause

The pinned executor V1 assembles the import command with `--headless --editor --path <temp-project> --import --quit`. It also assembles the capture command with `--headless --path <temp-project> --script res://.../CaptureLoopSelectors.gd`.

The pinned capture script creates a 720x1280 `SubViewport`, adds each source scene, then awaits `RenderingServer.frame_post_draw` before reading `capture_viewport.get_texture().get_image()`. These operations require an active renderer.

Godot's official documentation states that `--headless` disables rendering and window management, and RenderingServer methods return dummy values in this mode. Therefore the capture process cannot deliver the required rendered frame-post-draw signal/readback in the mode selected by the executor. This precisely accounts for the 180-second timeout.

This finding is based on the exact source command and error signature; the full Attempt 2 stdout/stderr and Godot per-run log remain in the operator's Windows evidence directory and should be preserved. The repair does not require speculative edits to scenes, shaders, renderer scripts or frame data.

## Correction boundary

Attempt 3 loads the exact SHA-pinned executor/preparation bytes, leaves `GODOT_IMPORT` untouched, and patches only the in-memory argv for the `GODOT_CAPTURE` label. It removes `--headless`, selects Windows DisplayServer + GL Compatibility, forces Dummy audio, uses a small host window, and directs Godot's verbose log to the new run root. The fixed 720x1280 SubViewport remains authoritative for the pixels.

The original executor, V1.7 preparation module, capture GDScript, QImage compositor, C11-C source, D4.8 V2, L2/L3 evidence, policy and manifest remain hash-pinned and unmodified. Attempt 2 authorization remains preserved; Attempt 3 requires a separate new authorization record and fresh explicit consent. One bounded execution only; any post-launch failure is preserved with no retry.
