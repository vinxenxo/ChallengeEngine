# C11-E continuation master prompt — V35 — 2026-12-02

Continue the existing ChallengeEngine C11-E Smoke18 work in Spanish. Use only `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Consult the latest snapshot and roadmap before decisions. Never use Git/HEAD/status/branch commands. Never clone, copy, stage, mirror or extract a ZIP over the active checkout. ZIPs are packages/evidence only. Native Windows PowerShell 5.1 AST is mandatory. Do not modify C11-C or D4.8 V2 protected anchors.

## Fixed governance

Exactly 18 top-level Smoke18 rows: six Challenge + six Visual Loop + six Visual Drill. Challenge A/B_REPEAT/C_CHANGED_MUSIC_SEED are 18 nested probes, not extra top-level rows. `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. TEST_ONLY engineering is approved. No pixel capture, runtime, media, D3, FFmpeg/FFprobe, mux, encode, dispatch or release authority is included.

C11-C freeze manifest SHA: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. D4.8 V2 policy SHA: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`. Existing AGENTS/CONTINUE pins remain enforced. No source mutation of those anchors.

## Completed evidence — do not repeat

- Drill: six row plans, 18 sampled QImages, 4,380 full-frame QImage compositions, 30 components/pins unchanged, source WAV readback and six-row A/C listening PASS. Reuse existing MP4/WAVs; no regeneration. B_REPEAT is identical to A.
- Loop: full LSEQ sequence PASS and six-row human review PASS. Do not repeat. Final source branch, colorimetry and resampler choices remain pending operator decisions.
- Challenge: six-selector contract PREPARE_ONLY and V1.6.0 geometry PREPARE_ONLY PASS; G2 18/18 nested runtime readback PASS and one-shot consumed. Do not repeat G2 or V1.6.0.
- CH004 source A/B/C human listening PASS. Other Challenge rows still require fresh A/V.

## V1.7.1 incident — no rerun

V1.7.1 direct install and its read-only postimage audit passed 18/18 payloads and 24/24 protected pins. Its 31 tests passed. The helper exited 2 because its three source-verifier call paths reversed pin tuple order: declared `(path, bytes, SHA)` was passed as `(path, SHA, bytes)`. The exact D1.1 `SOURCE_BYTES_MISMATCH` displayed actual size 2260 and a SHA string as expected size. Latest snapshot checks all 16 route sources against the declared size/SHA. Failure happened before helper internal marker/output writes. Its external one-shot guard is consumed. Never rerun V1.7.1 helper or tests.

## V1.7.2 result — closed; no repeat

V1.7.2 direct Verify/Apply passed (18/18 ADD_ONLY, 18/18 postimages, 24/24 pins), and active unit tests passed 33/33. Its helper exited 0 but `OUTPUT_REL` pointed to V1 while the runner expected V2. The operator's read-only recovery audit passed for run `CHVISROUTEPREP2_20261202T222146Z_319A6F35` with audit SHA `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684` and sidecar `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`; 3/3 plan/report/receipt hashes, sidecars and links; 16/16 sources; 18 instances; 117 samples. The V1.7.2 test and helper guards are consumed. Never repeat V1.7.2 tests/helper and never move or rewrite its existing V1 output.

## V1.7.4 immediate action (V1.7.3 preflight collision resolved)

Use V1.7.4, not V1.7.3 or V1.7.2. V1.7.3 installer Verify stopped before Apply because the new 8,321-byte pixel-layout design payload collided with a different existing V2 file (3,583 bytes). Its read-only destination scan passed 19/19 archive members and 24/24 pins, found 17 absent / 1 collision, and did not mutate the checkout. V1.7.4 preserves that V2 file and installs the new design as V3. The helper V3, tests V3, policy proposal and 36 tests are unchanged.

The V1.7.4 runner verifies the V1.7.2 recovery receipt plus the exact V1.7.3 destination-scan report and sidecar (`CHVIS173DESTSCAN_20261203T035809Z_4A85BD5F`, report SHA `723682c55cf08f6e8e84ab4e252be77bffce70a75d6a93a5b445fba3958edeb6`). It resolves archive/installer/sidecars from nested `Downloads` folders without touching the checkout. Run `AUDIT_INSTALL_AND_RUN_C11E_CHVIS174_PREPARE_ONLY_V1_20261203.ps1 -Apply -RunHelper` once in native Windows PowerShell 5.1. Its fresh direct Verify must independently report 18/18 absent destinations and 24/24 pins before Apply; it then checks 18 postimages, 24 pins, 36 tests once and helper V3 once. Preserve the V1.7.2 V1 output/marker and require the V2 output root absent. If a V1.7.4 guard is created and its stage fails, preserve logs and stop; never rerun in place.

Expected result, only if actually produced and fully audited: `PASS_STATIC_ROUTE_GAP_RECONCILED_EXECUTION_HELD`. Even then `runtime_route=BLOCKED_NOT_EXECUTABLE`; no Godot, QImage, pixels or media are authorized.

## After V1.7.4 static PASS

Design a D-owned successor visual consumer/coordinator and resolve true D9.9 editorial windows and geometry. Keep universal fields distinct from phase names, identity fields blocked until geometry is approved, and language as metadata only. Challenge BPM/duration must be resolved before D3. Drill D+E A/V sync plan reuses current source assets without mux. Loop source branch/colorimetry/resampler needs explicit operator values. Then reconcile all 18 row predicates and G3b/Matrix V4. G4/G5 and GUI cutover remain separate later gates.


## Current continuation after V1.7.4 PASS

V1.7.4 completed 18/18 ADD_ONLY install, 24/24 protected pins, 18/18 postimages, 36/36 tests and a linked static helper report/receipt. Do not rerun it. Proceed with V1.8.0 static visual/editorial/layout/music seam PREPARE_ONLY only. Revalidate exact upstream V1.5.2 and V1.7.4 evidence, do not rerun their one-shots. The V1.8.0 helper must validate the six selectors, 18 A/B/C probes, 117 sample frames, editorial half-open windows and field state, 540×960 geometry, unknown delivery/master transforms, music seeds, and keep BPM/music duration null. No D3, Godot, renderer, QImage, pixels, audio, mux, encode or media. Keep G4/G5 and release authority closed.
