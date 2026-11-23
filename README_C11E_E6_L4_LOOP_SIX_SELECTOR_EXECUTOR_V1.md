# C11-E E6 L4 six-selector executor — V1 (2026-11-21)

This overlay is the first functional L4 executor package after the V1.6 preparation-only defect. It does not authorize itself. It adds a corrected V1.7 read-only preparation auditor, a one-shot executor, a PowerShell 5.1 wrapper, focused tests, a hash-bound authorization-record template, and current documentation/prompts.

## What it does after the explicit approvals exist

1. Runs the corrected V1.7 read-only preparation audit and requires its full source/evidence closure.
2. Requires an operator authorization record at `definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json`, approving the exact SHA-256 of the V2 successor policy and exact V2 execution manifest.
3. Revalidates Python 3.13.14, PySide6 6.11.2, the QImage module SHA/bytes, and the exact Godot binary SHA/bytes.
4. Builds an isolated project in `%TEMP%` from the audited source closure. The active checkout's source files are read-only inputs.
5. Launches at most two Godot processes: one import/class scan, one six-selector frame-zero capture.
6. Performs six QImage compositions in-process, saving source and composite PNG/RGB24 files and per-selector receipts.
7. Stops on the first error, does not retry, and preserves all partial evidence.

## Exact bounded scope

The six Loop selectors are E6-L-01 through E6-L-06 in the already-frozen order, frame index 0, 720×1280, opaque RGBA8 source, byte-extracted RGB24 consumer buffer, and six QImage `SmoothTransformation` compositions. The resampler decision remains resampler-only; this executor does not create a full-duration video or activate production rendering.

## Installer and run order

1. Extract the overlay ZIP into a fresh directory outside the active checkout. Do not extract over the checkout.
2. Run `INSTALL_C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTOR_V1.ps1` from Windows PowerShell 5.1 with `ProjectRoot`, `PackageRoot`, and `PackageZip`. Require `PASS_ADD_ONLY`.
3. Run the 48 focused tests from `tests\c11e\e6_l4_loop_six_selector_executor_v1` with Python 3.13.14. Set `C11E_L4_EXEC_INSTALLER_SOURCE` to the external installer file so the suite validates the exact installer without copying it into the checkout.
4. Review the exact V2 successor-policy and V2 execution-manifest hashes shown below. Copy the authorization template to the exact authorization-record path, and fill the two approval blocks only after explicitly accepting that narrow scope.
5. Run `tools\c11d\d9\RUN_C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTOR_V1.ps1` with exact Python and Godot paths and `-Execute`. Without the exact authorization record, the runner must stop before launching Godot.

Policy SHA-256: `947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867`  
Manifest SHA-256: `c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701`

## Important consumer compatibility guard

The QImage module is a separately installed, SHA/byte-pinned dependency and is not copied into this package. The executor is bound to the exact L2 V5 consumer call `compose_rgb24_image(source_bytes, 720, 1280)` and requires a non-null 720×1280 RGB888 QImage with 2160-byte stride and 2,764,800 bytes. Any signature or output-format mismatch is a hard stop; it never guesses argument mappings.

## Not included

No FFmpeg, FFprobe, historical MP4 decode, audio, music generation, mux, production renderer, dispatch, BatchId, Smoke18 render, E6 acceptance, release, or C11-C/D4.8 change. `E6_ACCEPTED=0`; `RELEASE_AUTHORITY=NONE`.
