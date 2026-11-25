# C11-E Master Handover V4 — 2026-11-24



## Installer V2 failure and V3 correction

The operator's V2 run passed its package, protected-anchor and QImage-module checks, then stopped before destination preflight with a StrictMode property error. V2 read `source_immutable` from the wrong nested object; the actual field is at the selector receipt root. V2 also had a latent incorrect expectation that each cumulative QImage counter equalled 1; the actual selector-order values are 1 through 6. V3 corrects both and binds each receipt to the accepted selector/source/composite record. The independent evidence rehash passed. V3's Windows install remains pending until the operator reports its result.

## Active authority

Use only `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. ZIPs are evidence/packages; never extract a project snapshot over the checkout. `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Windows PowerShell 5.1, Python 3.13.14, PySide6 6.11.2.

C11-C 2.19.12 frozen manifest SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` is immutable. D4.8 V2 SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remains immutable/BLOCKED.

## Latest operator decision and evidence

The operator explicitly accepted all six QImage frame-zero compositions on 2026-11-24. The exact decision and all source/output hashes are recorded in `artifacts/tests/c11e/e6_l4_visual_review_closeout/L4_VISUAL_ACCEPTANCE_V1.json`.

QImage recovery run: `QIMGRECOVV6_20261124T182653Z_60D13154`; receipt SHA `0473e929ff802cb6847dfd63fc634aa54526f066db105fb704768a3cb1dddf50`; report SHA `7345091b3115fe32bf302108adcd0fda6d26977ba6fcf9dcd3a360f225c92fe0`. Six of six selector receipts and compositions. No Godot, FFmpeg, FFprobe, audio, mux, dispatch or BatchId in the recovery run.

This closes the human visual-review hold for those six frame-zero composites. It does not produce six full-length Loop videos; colorimetry remains `UNDECLARED`; no Smoke18 row is accepted by this decision.

## Installer correction record

L4OK V1 stopped with `QIMAGE_COMPOSITOR_MODULE:MISSING`. Exact cause: it looked for a shortened module path. The true pinned path is `tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py` (6,483 bytes, SHA-256 `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`). It failed before the first copy; zero payload files were installed. V3 validates the corrected exact path and records this incident. The V3 install is pending operator execution until its output is seen.

## Continue from here

1. Run corrected L4OK V3 installer once; do not rerun the failed V1 installer.
2. Rehash current Loop A.3/source lineage once at the current checkout boundary; preserve historical receipts.
3. Advance the existing D-owned Option C consumer from frame-zero to the complete native Loop frame sequence. Preserve native grammar/binder/timeline/music, source immutability, frame order and PTS/timebase. No inferred MP4 decoder.
4. Complete Challenge's bounded 18-probe runtime/editorial readback and five fresh A/V rows; CH004 is conditional.
5. Complete Drill's six runtime/editorial readbacks and row predicates.
6. Freeze the 18-row matrix only after complete source/output hashes, seeds, timebase, family profile, QA and human review are attached.
7. Prepare exact Smoke18-only policy/manifest and get separate approvals before any media tool invocation.

## Permanent boundaries

Renderer/media/dispatch OFF; E1/D9.10 PREPARE_ONLY; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION; `E6_ACCEPTED=0`; `release_authority=NONE`. No protected C11-C source, C11-C audio, D4.8, frozen manifest, simulation/RNG or binder changes. No second Producer/binder, parallel renderer or sixth module. The L4 visual acceptance is not Smoke18 authorization.
