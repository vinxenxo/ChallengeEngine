# Smoke18 Matrix V5 — D9.10 D-only semantic consumer V1

**Date:** 10 December 2026  
**Status:** `PASS_12_OF_12_DONLY_SEMANTIC_COMPOSITION_BINDINGS_PREPARATION_ONLY`  
**Matrix V5 SHA-256:** `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`  
**Matrix V5 internal identity:** `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`  
**Operator approval:** `SMOKE18_DONLY_EDITORIAL_MAPPING_APPROVAL_20261210_V1`

## Scope

Versioned D-owned consumer for the approved editorial mapping over the six Loop and six Drill rows of Matrix V5. It is a downstream Smoke18 extension over the existing D9.9 → D9.10 → D adapter → binding preview → logical composition → D9.11 metadata chain. It does not modify the existing D9.10 V1 bridge, C11-C code, renderer, timeline, generator, canonical seed or policy files.

## Snapshot integration result

| Result | Count |
|---|---:|
| Loop semantic bindings | 6/6 PASS |
| Drill semantic bindings | 6/6 PASS |
| Total semantic bindings | 12/12 PASS |
| Visible editorial elements | 36 |
| Loop source frames represented | 3,990 |
| Drill native frames represented | 4,380 |
| Drill GAME frames | 3,300 |
| D-only integration tests | 22/22 PASS |
| D9.10/editorial source pins | 25/25 checked |

The 22 tests were run in the isolated 8-Dec snapshot using Python 3.13.5. The same tests are supplied for execution against the active checkout with Python 3.13.14.

## Approved family mapping

### Visual Loop

- `LSEQ_DIRECT_CAPTURE` / `source_frames` is the only D source.
- Title and subtitle occupy the approved top-band slots for the full loop sequence; CTA occupies the approved bottom-band slot.
- Historical MP4 and `composited_frames` remain reference-only. `QImage_SmoothTransformation` is only retained as a future render transform; this consumer does not invoke it. Color remains `UNDECLARED`.

### Visual Drill

- PRE_ROLL: title only may replace the reserved native family-title mask. All other native frame content is preserved.
- GAME: keep the complete native frame. D title/subtitle/CTA are additive overlays in the approved header/footer bands. No native header/footer crop or mask is permitted.
- END_CTA: full native frame passthrough; no D overlay.
- Palette and typographic roles are referenced from the pinned R6 contract only. This consumer does not sample pixels or resolve palette color.
- Occlusion clearance is deliberately `NOT_VERIFIED_NO_PIXEL_READ_G4_VISUAL_REVIEW_REQUIRED`; no renderer may consume these requests before separate visual clearance.

## Editorial semantics

- Exact canonical values and SHA-256 provenance remain unchanged.
- Empty/whitespace and the `UNKNOWN` sentinel are suppressed from visible text/window projections but remain in provenance.
- `language` remains metadata-only. No truncation or ellipsis is allowed.
- D9.11's source policy remains `PROPOSED_NOT_APPROVED`; operator approval applies only to this versioned Smoke18 consumer mapping.

## Validation and boundary

- 22/22 integration/negative tests pass in the isolated read-only snapshot.
- 25 existing source pins are verified for every binding. The 12 output requests are self-hashed.
- No QImage, pixel read/draw, font rasterization, Godot, renderer, FFmpeg/FFprobe, audio decode/generation, mux, dispatch or media operation occurred.
- No source file, Matrix V4/V5, D9.10 V1, D9.11 policy or C11-C artifact was modified.

## Not proven yet

This is not a renderer input or final visual proof. The actual Loop source PNG frames and Drill gameplay frames/fixtures have not been consumed by a visual compositor. Drill GAME overlay occlusion has not been cleared. The extension has not yet been copied into the active checkout or passed its integration suite there.

`E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
