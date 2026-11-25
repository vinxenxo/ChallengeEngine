# LSEQ Full-Timebase Loop Sequence — Runbook V8 — 2026-11-25

## Current evidence and diagnosis

The failed one-shot run `LSEQFULLTIMEBASEV1_20261124T212607Z_F998EB70` passed Godot resource import (exit 0) and failed the windowed capture (exit 1) because GDScript could not infer the type of `source_rgb24` in `CaptureLoopFullSequence.gd:260`. It produced zero source PNG and zero QImage compositions. The associated authorization SHA `ec795dc7241be0d250c21ece3a2b50d144ca58f97bac93875cbf5e87965dd8e1` was consumed and must never be reused.

LSEQV6 installation failed before writes: the V6 package manifest included a truncated 62-character preimage digest for the real execution manifest. The real checkout/baseline manifest is 12,539 bytes, SHA-256 `834cf1608d3709ae3492b26a7c43f7fde888804504a0a0c4bd5a9ec0a76ae9e0`. LSEQV8 validates digest width before any preimage read, checks all 9 replacements and all 20 ADD_ONLY destinations, and fixes the V7 package cardinality/runbook regression. V7 was a rejected, never-installed package; preserve it as incident evidence, not as an active state.

## Install order

1. Verify `LSEQV8.zip.sha256`; extract to a fresh temporary folder outside the active checkout.
2. Run `I.ps1` in Windows PowerShell 5.1 with the exact ProjectRoot, PackageRoot and Python 3.13.14 executable. Require package inventory 29/2/33, protected anchors 6/6, preimages 9/9, ADD_ONLY preflight 20/20, new regressions 43–55 (13/13), atomic I/O 6/6, destination preflight, archive and receipt/sidecar PASS.
3. Tests 1–42 and L4 6/6 are already accepted; do not repeat.
4. The installer archives all nine preimages, the consumed V6 authorization, its sidecar and consumed marker; removes only the consumed authorization record/sidecar from the active slot and keeps the marker. It does not execute Godot/QImage/media.

## New one-shot authorization after installation

Only after `LSEQV8_REPAIR=PASS`, run the installed approval gate. Approve both exact SHA-256 values printed by the gate (policy and execution manifest), operator identity, and final consent exactly:

`AUTHORIZE_SIX_LOOP_FULL_TIMEBASE_IMPORT_PARSE_CHECK_DIRECT_SCENE_SEQUENCE_AND_QIMAGE_PNG_OUTPUTS_TEST_ONLY`

The previous one-shot auth is not reusable. Do not paste or reuse its hash. The gate creates a new one-shot record; it does not launch Godot.

## Runtime order and authorization consumption

Runner order is fixed: (1) Godot headless resource import, (2) Godot headless GDScript `--check-only` parse preflight (no capture and no auth consumption), (3) after both pass, consume the one-shot authorization and launch the windowed Windows GL Compatibility capture. Maximum three Godot processes. The capture environment is pinned to Godot 4.7.1 Mono, Windows display, GL Compatibility, Dummy audio, windowed 320x240, matching accepted L4 launch evidence. Requires at least 32 GiB free. If import or parse-check fails before consumption, preserve the auth record and evidence and correct the concrete failure. If failure occurs after `ONE_SHOT_AUTHORIZATION_CONSUMED`, stop and never rerun with the same record.

## Sequence acceptance contract

Selectors E6-L-01…06, durations 22/23/22/20/23/23 seconds, 660/690/660/600/690/690 frames, total 3,990, 30 fps, `time_base=1/15360`, PTS step 512. Outputs: 3,990 source PNG and 3,990 QImage composites, per-frame PTS/order/source RGB24/composite RGB24 hashes, per-selector and global receipts. Frame-zero source/composite hashes must exactly match L4 accepted results. Operator reviews the complete six sequences.

## Explicit non-claims and exclusions

PNG-only sequence qualification is not Smoke18 A/V acceptance and does not create MP4, audio/music, FFmpeg, FFprobe, mux, dispatch, BatchId, production renderer or release authority. Source Closure V2 remains 116 PASS / 2 PENDING / 0 FAIL; `L2_ready=false`. Colorimetry is UNDECLARED and no BT.709 or color transform may be inferred. The operator/resampler review remains pending until explicitly recorded; actual RGB24 buffers must be present and revalidated.
