# C11-E Smoke18 — P09 D-only QImage pixel compositor V1

**Date:** 14 December 2026  
**Status:** `IMPLEMENTATION_CANDIDATE_STATIC_TESTS_PASS_TARGET_QT_RUNTIME_AND_G4_PENDING`  
**Baseline:** `ChallengeEngineV01_STATELESS_AI_WORK_20261214_210514_941_25490e5e.zip`  
**Baseline SHA-256:** `8705c58e606e418c34b697615cea3db0e8078fd9b7ed1e61503f64f4fc51c396`

## 1. Purpose and limits

This version adds a D-owned, in-memory QImage compositor for the six Loop and six Drill rows in Matrix V5. It is separate from the D9.10 semantic consumer and from the historical E4C consumer. It does not modify C11-C, the E4C consumer/executor, Matrix V5, Policy V6, Output Contract V2, D4.8 V2, native MP4/WAV sources or existing accepted evidence.

The module exports:

- `validate_binding_request(request, scenario_id)` — validates one D9.10 semantic request against the exact per-row request SHA, Matrix V5 row identity, source identity, frame count, editorial values and hard no-execution boundary.
- `verify_baseline_sources(project_root)` — verifies Matrix V5, Output Contract V2, Policy V6, the D9.10 contract, this P08 approval, the E4C helper and every P08 source pin.
- `phase_for_drill_frame(scenario_id, global_frame_index)` — pure zero-based half-open PRE_ROLL/GAME/END_CTA mapping.
- `compose_loop_frame(...)` — composes one canonical LSEQ `source_frames` frame into an in-memory 720×1280 RGBA8888 output.
- `compose_drill_frame(...)` — composes one FFmpeg-decoded native Drill frame into an in-memory 720×1280 RGBA8888 output.

The module is **not** a source-frame loader, FFmpeg runner, full-sequence coordinator, PNG/JSONL receipt writer, audio processor, muxer, Challenge runner or dispatcher. Those remain separate, manifest-bound G4/G5 orchestration responsibilities. It does not require or reconstruct a standalone `C11E_SMOKE18_DONLY_COMPOSITION_REQUESTS_V2.json`: each request is supplied as the deterministic output of the existing D9.10 consumer chain and must match its exact Output Contract V2 hash pin.

## 2. P08 Loop text-role decision

The operator explicitly approved the following mapping on 14 December 2026:

- D title and subtitle use the original C11C `header_hook` role.
- D CTA uses the original C11C `footer_data` role.
- The exact six row-specific colors are stored in `C11E_SMOKE18_P08_LOOP_TEXT_STYLE_APPROVAL_V1.json`.

P08 pins 21 source artifacts, including the six `isolated_authoring_snapshot.json` files that establish the exact family palette mode, C11C palette/typography source files, all five relevant prototype implementations, both fonts, Matrix V5, Output Contract V2, Policy V6 and the D9.10 contract. The record's own canonical self-hash and file SHA are validated by tests and by the compositor's baseline verifier.

This decision closes only the D-owned Loop text-role color/style question. Source colorimetry remains `UNDECLARED`; no source color transform, ICC/sRGB/gAMA/cHRM injection, or color-space inference is applied.

## 3. Loop composition contract

Input is exclusively the six LSEQ `source_frames` sequences. Historical MP4 files and prior `composited_frames` are not input or fallback.

For every frame, the caller supplies the corresponding decoded 720×1280 opaque QImage and validated D9.10 request. The compositor:

1. creates a 720×1280 opaque black RGBA8888 canvas;
2. converts the source to RGB888 and uniformly contains it in the 504×896 viewport at `(108,192)` using `QImage_SmoothTransformation`;
3. draws title in the top-band title slot and subtitle in the top-band subtitle slot, with the P08 `header_hook` color;
4. draws CTA in the bottom-band slot, with the P08 `footer_data` color;
5. uses the pinned Inter-Bold and NotoSansMono-Regular fonts, the D9.10 slot geometry, 1-pixel black outlines and the approved alpha values;
6. verifies the source image is unchanged and returns the raw RGBA8888 pixel hash and composition metadata.

The transform performs no crop, stretch, time remap, frame drop, duplication or reordering. The full row cardinality is 3,990 frames. The caller must independently verify each `source_frames.jsonl` manifest SHA, entry order, source frame path and RGB24 frame identity before passing the QImage to this function.

## 4. Drill composition contract

Input is the six already existing, hash-pinned E4C native gameplay MP4 video streams only. The established decode command is:

```text
-hide_banner -nostdin -loglevel error
-i <mp4> -map 0:v:0 -an -sn -dn
-fps_mode passthrough -pix_fmt rgb24
-f rawvideo pipe:1
```

The exact historical path uses FFmpeg CLI video-only decode to RGB24 rawvideo stdout/pipe and consumes one 720×1280 frame at a time through PySide6/QImage. The 1 December accepted readback confirms six decode-only invocations and 4,380 frames with no output media. The final G4 manifest must still verify the live FFmpeg executable path, version and SHA-256; those values are not inferred from the version string alone.

The compositor applies these row phase rules:

- `PRE_ROLL`: replace only the 352×102 R6 reserved native title mask; native countdown, body and footer remain unchanged.
- `GAME`: retain the complete native 720×1280 frame and add title, subtitle and CTA in their approved rectangles. The native source body must be pixel-identical. Human review must clear possible overlay occlusion before acceptance.
- `END_CTA`: return the native frame unchanged; all D overlays are disabled.

The six Drill rows contain 4,380 frames total: 540 PRE_ROLL, 3,300 GAME and 540 END_CTA. The function does not launch FFmpeg or access the native MP4 itself; a G4 caller must verify source hashes, frame order/count, decoded frame geometry and the exact video-only command before invoking it.

## 5. D9.10 request and existing music boundary

The caller supplies the D9.10 semantic request object. The compositor validates its self-hash against the exact per-row request SHA in Output Contract V2. It also checks the Matrix V5 row identity, source binding, canonical text provenance, language metadata-only rule and no-execution flags. It does not read or require the absent standalone V2 request-set JSON file and it does not substitute the older V1 payload.

The visual compositor never reads, decodes, writes, generates or modifies music. Existing family WAV identities and their A/B/C seed relationships remain unchanged. Challenge and family music are not regenerated. Audio decode, listening, mux, FFprobe, audio encoding and final A/V delivery belong to a separate G5 policy/manifest/one-shot authorization.

## 6. Authorization and runtime behavior

Importing the module uses only the Python standard library. PySide6 and the pinned E4C helper are lazy-loaded inside the composition functions. Each composition call requires a separate, exact-manifest `SMOKE18_G4_VISUAL_ONLY` one-shot authorization record bound to Matrix V5, Policy V6, Output Contract V2, the manifest SHA, all 18 scenario IDs, STOP_FIRST_FAILURE and no automatic retries.

This package does not create that authorization, does not create a final G4 manifest and does not authorize G4 or G5. The user approval to continue Smoke18 preparation is not interpreted as a G4 one-shot authorization.

## 7. Static verification performed for this package

- 12/12 embedded row pins cross-checked against Matrix V5 and Output Contract V2.
- 6/6 Loop row palette assignments cross-checked against P08 and the pinned source palette/snapshot records.
- 6/6 Drill half-open phase mappings tested at both edges.
- All 21 P08 source pins rehashed in the isolated 14-Dec snapshot baseline.
- Baseline verifier checked 23 unique source/contract files.
- Module import verified not to import PySide6.
- Static AST test rejects external process APIs and filesystem/media write calls.
- Python `py_compile` passed for the module and test module.
- Focused no-media suite: **12/12 PASS** on the isolated analysis environment.

No QImage was instantiated, no pixel was drawn/read by this package's compositor, no source frames were decoded, and no Godot/FFmpeg/FFprobe/audio/mux/media/dispatch operation was performed. The target Windows Python 3.13.14 / PySide6 6.11.2 runtime test and G4 visual review remain pending.

## 8. Next Smoke18 dependencies

1. Install this overlay ADD_ONLY and run its focused tests in the active Windows checkout.
2. Build the G4 full-sequence coordinator around the pinned Challenge capture route, Loop LSEQ source-frame reader, Drill FFmpeg RGB24 stdout/pipe reader, P09 compositor, per-frame hash records, deterministic review samples and 18 row receipts.
3. Complete live Challenge descriptor/envelope/output-root rechecks and the 18 scoped Challenge runtime authorizations (P13).
4. Pin the actual live FFmpeg executable path/version/SHA and exact argv in the final G4 manifest.
5. Complete all remaining G4 preconditions, produce the exact one-shot manifest (P12), and obtain its independent approval (P14) before execution.
6. After G4 review, prepare a separate G5 reuse-only audio/mux policy and one-shot authorization. Existing WAVs only; no music generation.

Current authority remains `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `E6_ACCEPTED=0/18`, `release_authority=NONE`.
