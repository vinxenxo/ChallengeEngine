# Smoke18 execution standard V3 — LSEQ source and editorial windows

**Iteration:** `C11E-SMOKE18-LSEQ-SOURCE-AND-EDITORIAL-WINDOW-V5-20261208`  
**Task class:** `READ_ONLY_SOURCE_AUDIT + ADD_ONLY_DOCUMENTATION`  
**Checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Process gate:** `ACTIVE_PROCESS_GATE`

## Authority and invariants

- The active checkout is the sole implementation authority. The 8 December AI-work snapshot is a reference snapshot, not a complete media mirror. Never extract a snapshot or overlay over the checkout.
- Base D+E harness manifest: `docs/engineering/de_harness/DE_HARNESS_OVERLAY_MANIFEST_V1.json`, SHA-256 `71b18845426009eaeb07ad2360b1bd4ecedcb68d86fecd76b0d980bcceefbc0e`; validate its 12 declared files and its own manifest hash pre/post.
- Exactly two protected project anchors: C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; immutable D4.8 V2 policy SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- `AGENTS.md` and `.continue/rules/CONTINUE.md` are not continuity requirements or protected pins.
- All six Loop rows remain `LSEQ_DIRECT_CAPTURE`; historical MP4 and `composited_frames` remain reference-only.
- C11-C binders, headers/footers, family scenes, timeline, RNG, canonical seeds, and family-music generator remain unchanged.

## Permitted V5 operation

1. Verify the V4 install-document postimages and the two anchors.
2. Add the versioned documentation payload using `ADD_ONLY`; do not replace any V1/V2/V3/V4 record.
3. Re-read all six `source_frames.jsonl` manifests and verify their exact byte/SHA pins and frame timeline.
4. Enumerate each of the 3,990 referenced PNGs in the active checkout. Read PNG signature/chunk metadata only: IHDR, dimensions, IHDR CRC, presence of IDAT, and IEND. Seek over IDAT data.
5. Rehash pinned D editorial/bridge/policy source files and produce proposed full-span field-window metadata in a report only.
6. Run the existing D9.11 Loop/Drill field-window contract tests with `python -B`; those tests use temporary copies for negative controls.
7. Write reports/receipts only beneath the operator's Downloads evidence root and install receipt only under the declared test-artifact directory.

## Explicit non-permissions

No pixel decode, RGB24 recomputation, QImage, Godot, renderer, text draw, frame composition, media generation, audio decode, playback, generation, AAC extraction, FFmpeg/FFprobe, mux, dispatch, G4/G5, or release promotion. V5 does not emit renderer-native input or approve editorial ownership. It does not accept any E6 row.

## Interpretation

A complete PNG header inventory establishes path availability and basic PNG geometry/structure only. It does not prove pixel equality against `source_rgb24_sha256`; those hashes are carried from the LSEQ manifest and are not recomputed. Editorial windows are `PROPOSED_NOT_APPROVED_NOT_BOUND` review metadata. The D9.10 bridge remains plan-only, and the renderer binder destination remains undefined.
