# C11-D → C11-E Smoke18 full-family roadmap — V177 — 2026-12-02

## Objective and governance

Close Smoke18 as exactly 18 audiovisual top-level rows: six Challenge, six Visual Loop and six Visual Drill. CLI-first remains mandatory; replacement GUI is deferred until Smoke18, Matrix101, E8 acceptance/freeze and separately approved cutover.

Global state remains `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## New incident: V1.7.1 helper argument-order defect

V1.7.1 direct installation itself passed: 18/18 ADD_ONLY payloads, exact postimages 18/18, protected source pins 24/24, with no checkout clone/staging/copy. The external install audit also passed. Its 31/31 unit tests passed.

The V1.7.1 PREPARE_ONLY helper then exited 2 before creating its internal marker or any plan/report/receipt. The reported `SOURCE_BYTES_MISMATCH` was a helper call-site defect, not evidence that D1.1 had drifted. Both `ROUTE_PINS` and `EXECUTION_ROUTE_PINS` are declared as `(relative_path, expected_bytes, expected_sha256)`, while `verify_file` accepts `(root, relative_path, expected_sha256, expected_bytes)`. Three code paths supplied those fields in the wrong order. The exact error rendered the real file size `2260` next to the 64-character SHA string as the supposed expected byte count.

The latest read-only snapshot independently matches all 16 route-specific source files against their declared size and SHA. D1.1 is still 2,260 bytes / SHA-256 `7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`. Do not edit or relax D1.1 or any source pin. The V1.7.1 helper external one-shot guard is consumed; do not rerun it. The failure occurred before the helper's first project write.

## V1.7.2 surgical correction

V1.7.2 introduces a single `verify_source_pin_group()` adapter for the declared tuple order and `verify_route_source_pins()` for both groups. The same canonical path is used during initial validation and post-write rehash. Two regression tests assert exact SHA/byte argument order across both groups and prove size/SHA drift still fails closed. All other route logic, 24 protected pins, upstream V1.6.0 evidence, policy proposal semantics, mapping values, geometry unknowns and governance remain unchanged.

The new output root and marker are versioned separately (`...prepare_only_v2` and `PREPARE_ONLY_CONSUMPTION_MARKER_V2.json`) so V1.7.1's consumed external guard and any prior artifacts are not reused. V1.7.2's 33 focused tests are build-validated; active-checkout Windows Python 3.13 execution and the new helper's single run remain pending until its own direct ADD_ONLY installation and external audit complete.

## Challenge route remains static-only

- D1.1: nine mapping rows; selected six video/presentation/assets recovered, native timing and logical geometry UNKNOWN.
- D1.7: nine unique mappings; selected six reference `instagram_reels_v1` at 540×960 with 720×1280 delivery; timing, geometry, copy, typography, safe areas, CTA geometry and asset-fit remain UNKNOWN.
- D1.5 defines only Header (0,0,540,144), Body (0,144,540,672) and Footer (0,816,540,144). It does not define safe-area insets, CTA geometry, typography or asset crop/fit.
- D renderer checkpoints remain 14/14 review-chain parity, 0/14 visual payload consumption and 0/5 approved Challenge D9.9 visibility windows.
- Current consumer remains pinned to CHALLENGE_004-only E4A policy. E4A pixel runner is CH004-only. No six-selector MovieWriter coordinator or approved visual-only capture route is established.
- `GeneradorMaestro.gd` validate-only remains frame-suppressed after its disabled audio-hook call; the non-validate route remains unsuitable as an unguarded visual-only path.

A V1.7.2 pass can establish only static route evidence and the future 6-selector / 18-envelope proposal. It cannot authorize Godot, QImage, pixel capture or media.

## Next order

1. Verify and directly install V1.7.2 with its own 24-pin / 18-destination preflight; audit plan, receipt, 18 postimages and 24 pins.
2. Run its 33 tests once and its new PREPARE_ONLY helper once. Do not retry either one-shot after a consumed guard.
3. If static reconciliation passes, design the D-owned successor consumer/coordinator and seek actual editorial-window and geometry decisions. Keep runtime held until exact executable, argv, capture/output allowlist, timeouts, failure behavior and separate operator authority are defined.
4. Resolve Challenge BPM/duration before D3 generation; prepare Drill existing-source sync route without mux; obtain Loop branch/colorimetry/resampler decisions.
5. Reconcile all 18 row predicates, then G3b/Matrix V4. G4/G5 remain separate.

No Godot, QImage runtime, D3 generation, FFmpeg/FFprobe, mux, encode, generated media, BatchId, dispatch or release authority is authorized by this roadmap.
