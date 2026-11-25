# C11-E E6 L4 Incident Register V4 — 2026-11-24



## Installer V2 failure and V3 correction

The operator's V2 run passed its package, protected-anchor and QImage-module checks, then stopped before destination preflight with a StrictMode property error. V2 read `source_immutable` from the wrong nested object; the actual field is at the selector receipt root. V2 also had a latent incorrect expectation that each cumulative QImage counter equalled 1; the actual selector-order values are 1 through 6. V3 corrects both and binds each receipt to the accepted selector/source/composite record. The independent evidence rehash passed. V3's Windows install remains pending until the operator reports its result.

## Closed L4 frame-zero visual review

The operator accepted all six QImage frame-zero compositions from `QIMGRECOVV6_20261124T182653Z_60D13154` on 2026-11-24. Receipt SHA-256 `0473e929ff802cb6847dfd63fc634aa54526f066db105fb704768a3cb1dddf50`; report SHA-256 `7345091b3115fe32bf302108adcd0fda6d26977ba6fcf9dcd3a360f225c92fe0`. Six selectors, six compositions; Godot=0, FFmpeg=0, FFprobe=0, audio=0, mux=0, dispatch=0, BatchId=0. The exact review decision and asset hashes are bound in `L4_VISUAL_ACCEPTANCE_V1.json`.

## Packaging incident: L4OK V1

Operator output:

- `POWERSHELL_5_1_AST_PARSE=PASS/I`
- `PACKAGE_PAYLOAD=PASS/10`
- `PACKAGE_MEMBERS=PASS/15`
- `QIMAGE_COMPOSITOR_MODULE:MISSING`

Root cause: V1 checked `tools\c11d\d9\c11e_e6_option_c_qimage_frame_compositor_v1.py`, which is not the module's checkout location. The exact path is `tools\c11d\d9\c11e_e6_option_c_native_qt_probe_v2\payload\tools\c11d\d9\c11e_e6_option_c_qimage_frame_compositor_v1.py`, 6,483 bytes, SHA-256 `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`.

The failure occurred before destination preflight and before the first payload write. `ADDED=0; REPLACED=0`; no rollback is needed. The corrected V3 installer checks the exact nested path and keeps the existing module unchanged.

## Current disposition and remaining Loop work

The six frame-zero visual-review gates are closed. Do not rerun V6, the previous L4 executor, the 24 tests, the 48-test executor suite or the 91-test Gate V3.1 suite. This is not full-timebase Loop rendering and does not create six Smoke18 MP4s. It does not qualify audio, mux, FFprobe, renderer hot path, E6 acceptance or release authority. `colorimetry=UNDECLARED` remains explicit.

The next Loop engineering unit is the full-frame-sequence D-owned consumer at the already-approved Option C seam, using native C source/frame order/timebase and preserving the family binder/music. The six frame-zero compositions are reference proofs, not replacements for full-frame input lineage or row receipts. No MP4 decode route may be inferred and no C11-C source may be modified.
