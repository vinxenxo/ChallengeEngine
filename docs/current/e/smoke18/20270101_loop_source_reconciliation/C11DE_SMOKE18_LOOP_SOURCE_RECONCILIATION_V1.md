# Smoke18 Loop — source-branch and evidence reconciliation V1

**Date:** 2027-01-01  
**Scope:** documentary/static reconciliation only; no project imports, runtime, processes, writes to checkout, capture, QImage execution, render, encode, audio, PCM, mux, dispatch or release.

## Decision-grade findings

### 1. Canonical Loop input is selected in Matrix V5

All six Matrix V5 Loop rows identify `LSEQ_DIRECT_CAPTURE` as the canonical source branch and `source_frames` as the canonical D input. The six `source_frames.jsonl` manifests are individually bound by path, size and SHA in the matrix. Historical MP4 candidates are marked `REFERENCE_ONLY_NOT_FEED`; the historical LSEQ `composited_frames_manifest` is explicitly excluded as D input. This resolves the prior ambiguity about whether D should consume R1V/Loop22 MP4s, direct LSEQ captures, or already-QImage-composited frames.

Matrix V5 remains `EVIDENCE_RECONCILED_SUCCESSOR_CANDIDATE_NOT_FROZEN_E6_NOT_ACCEPTED`. It has 18 row identities and a reconciled root, but `matrix_frozen=false`; this is not G3b/G4/G5 or E6 acceptance.

### 2. G1 full-timebase visual review is already accepted — do not repeat

LSEQ run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` completed the six sequences: 3,990 source PNG frames and 3,990 QImage compositions. The 25-Nov incident register records operator full-sequence visual review `PASS 6/6` and explicitly says not to rerun LSEQ or request another full-sequence review. That later same-day record supersedes the stale pending-review label embedded in the original LSEQ receipt and the 31-Dec static report's duplicate pending-review statement.

The 31-Dec Loop/Drill report still correctly returns overall `BLOCKED` for Loop independent Smoke18 qualification. The review sub-gate is closed; other technical/gov gates remain open. The Representative snapshot omitted the 7,980 PNG payloads, but that is a snapshot packaging fact, not proof they are absent from the live checkout. An earlier 28-Nov live revalidation is dated evidence only, not a current live readback.

### 3. Source colour semantics are undeclared

`CaptureLoopFullSequence.gd` obtains an image from the SubViewport texture, checks RGBA8, creates RGB8 data for the sequence path and saves the original image as PNG. It writes `colorimetry=UNDECLARED` and `color_transform_applied=false`. Matrix V5 records opaque RGBA PNG headers and also marks colorimetry `UNDECLARED`. The older source-closure checks against historical MP4 (`yuvj420p`, `pc`, missing primaries/transfer/matrix) do not describe the selected canonical LSEQ PNG source. No BT.709 or sRGB assumption is permitted.

### 4. Existing QImage compositor V3 is not bound to approved V6

The currently inspected source `c11e_smoke18_donly_qimage_pixel_compositor_v3.py` embeds policy SHA `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d`. The 31-Dec operator approval record and family gate plan identify the approved V6 policy SHA as `ee81773173890f31c8e8dfc4758da3cf41d2bcdf7682739ba81ef98fe6946587`. Those identities differ. Do not run V3 under the V6 approval and do not edit the V3 source in place. The approved V6 payload itself was not found in the baseline or Library; the V6 review ZIP's sidecar exists, but not the ZIP payload. A successor compositor must be ADD_ONLY and its policy parsing/requirements must be reviewed against the actual approved V6 bytes before any execution.

### 5. V1.7/V1.8 mismatch is scoped to the legacy L4 frame-zero lane

The 31-Dec qualification identifies executor V1 pinning preparer V1.7, while V1.8 makes an L3 nested-negative-control readback correction. This is a real lane/version discrepancy, but it does not invalidate the separate LSEQ full-timebase run used by Matrix V5's canonical `source_frames`. Do not rerun LSEQ and do not make a blanket source replacement. If the legacy L4 frame-zero lane is reused, first issue a precise V1.7/V1.8 compatibility decision and matching executor/preparer pair.

## Loop row crosswalk

See `LOOP_EVIDENCE_CROSSWALK_V1.json` for each row's source manifest, hash, byte size, identity hash, gameplay seed, exact frame count/timebase, G1 receipts, canonical-source exclusions, layout and D composition status.

| Row | Selector | Frames | G1 source/QImage | Canonical D input | D composition |
|---|---|---:|---|---|---|
| E6-L-01 | `fractal_bloom/radial_bloom` | 660 | G1 PASS / source_frames | `source_frames` | NOT EXECUTED / not authorized |
| E6-L-02 | `geometric_waves/harmonic_membrane` | 690 | G1 PASS / source_frames | `source_frames` | NOT EXECUTED / not authorized |
| E6-L-03 | `invisible_forces/dipole_field` | 660 | G1 PASS / source_frames | `source_frames` | NOT EXECUTED / not authorized |
| E6-L-04 | `living_particles/swarm` | 600 | G1 PASS / source_frames | `source_frames` | NOT EXECUTED / not authorized |
| E6-L-05 | `sacred_symmetry/astrolabe` | 690 | G1 PASS / source_frames | `source_frames` | NOT EXECUTED / not authorized |
| E6-L-06 | `geometric_waves/interference_plane` | 690 | G1 PASS / source_frames | `source_frames` | NOT EXECUTED / not authorized |


## Next implementation order

1. Recover the exact approved V6 review ZIP payload and verify its bytes against the SHA in both approval records; preserve D4.8 V2 unchanged.
2. Build an ADD_ONLY successor to the QImage D-only compositor with policy binding and explicit source/output contract. Do not change the existing V3 or substitute Option C's different resampler.
3. Resolve the actual Godot SubViewport PNG colour interpretation and destination encode metadata contract. Keep transform disabled until that contract has a justified, tested value.
4. Bind D-only composition to E1/D9 at the existing boundary, still with execution disabled; prove frame identity/cardinality/PTS/geometry and fail-closed authorization fields statically.
5. Reconcile 30 editorial targets/ownership/windows before drawing text; current `HOLD_UNCHANGED` and proposed field windows remain unchanged.
6. Only after the above, prepare a separate hash-bound Loop-family TEST_ONLY one-shot manifest. It is not authorized by V6 base approval, by G1 review, or by this overlay.

## Authority held

`G1_LSEQ=PASS_TEST_ONLY; LOOP_FAMILY_QUALIFICATION=BLOCKED; MATRIX_V5=NOT_FROZEN; G3b=NOT_COMPLETE; G4=BLOCKED; G5=NOT_AUTHORIZED; E6=0/18; release_authority=NONE`.
