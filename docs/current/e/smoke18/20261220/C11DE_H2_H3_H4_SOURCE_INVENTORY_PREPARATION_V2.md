# C11-D/E Smoke18 H2 + H3 + H4 preparation — successor V2

**Date:** 20-12-2026  
**Scope:** ADD_ONLY preparation, source inventory and route planning.  
**Authority:** no runtime, no media creation, no audio, no mux, no release.

## 1. Executive state

This successor advances the full Smoke18 programme without repeating the accepted G4 review. It packages:

- H2 family route resolver candidate (Challenge, Loop, Drill), still not wired into the shared GUI/CLI E1 service.
- H3 Challenge ValidateOnly + PrepareOnly batch, six frozen selectors and metadata-only outputs for the five rows other than CH004.
- H4 read-only source inventory preflight based on the frozen Matrix V5 and final G4 manifest.
- L4 v1.8 ADD_ONLY successor, correcting the v1.7 L3 receipt-schema read while preserving v1.7 unchanged.
- Updated continuity prompts and staging receipts.

**Staging verification:** 37/37 tests pass; H2 route source pins 13/13; H3 ValidateOnly 6/6; H3 PrepareOnly 5/5 metadata-only; H4 representative-snapshot inventory is partial as expected. None of these staging results substitutes for active-checkout validation.

**Smoke18 acceptance remains 0/18. Release authority remains NONE.**

## 2. CHVIS207 installer incident and corrected scope

The operator ran CHVIS207 from Windows PowerShell 5.1. Both runner and installer AST checks passed, and the then-current 12/12 protected source pins passed. Installation stopped before Apply at:

`CHVIS207_ADD_ONLY_COLLISION:prompts/C11E_CONTINUATION_MASTER_PROMPT_20261218_V62.md`

No file was overwritten and CHVIS207 was not installed. This successor does not retry CHVIS207 and does not target the colliding root prompt. New continuity prompts live under the unique directory `prompts/smoke18_c11de_h2_h3_h4_20261220/`.

The CHVIS207 candidate also had a false precondition: it expected 18 already-existing D-composited silent MP4 inputs. G4's final manifest states `no_video_file_created=true`, `no_full_sequence_png_persistence=true`, and `review_sample_png_only=true`. G4 made in-memory QImage compositions and the 306 human-reviewed sample PNGs, not persistent full-sequence MP4s. The separate H1 R4.2 CH004 canary is valid only for CH004 and cannot be substituted for the other Challenge rows or the Loop/Drill rows.

G4 final manifest SHA-256: `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`  
G4 run receipt SHA-256: `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`  
Matrix V5 SHA-256: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`

The 306 PNG review, G4 receipts, row identity and accepted source history remain closed. No G4 rerun is requested.

## 3. H2 — common family route resolver candidate

The canonical E1 service emits a normalized prepared intent but leaves `family_adapter.status=NOT_CONNECTED_E1`. The GUI path calls that service and compares semantic output with CLI; the canonical CLI delegates to the same service. The standalone Drill E4C qualification command is not the common dispatcher.

`tools/c11d/e6/c11de_family_dispatcher_h2_v1.py` validates the sealed E1 intent and its self-hash, checks the fail-closed execution boundary, rehashes the E1 service and family route sources, and returns a deterministic route plan. The exact route source-pin result in staging is:

| Family | Route pins | Result |
|---|---:|---|
| Challenge | 3/3 | PASS |
| Loop | 6/6 | PASS |
| Drill | 4/4 | PASS |
| **Total** | **13/13** | **PASS** |

H2 is still a route resolver candidate. It has not invoked an adapter, created renderer input, changed the GUI callback, or modified the canonical E1 service. Wiring it through the shared GUI/CLI path requires a narrowly scoped source replacement. The standing ADD_ONLY rule remains in force; this package does not apply or pretend to apply that replacement.

## 4. H3 — Challenge preparation

The H3 matrix is a six-row view of the existing Smoke18 Challenge family, not a second matrix and not extra Smoke18 rows.

| Selector | Gameplay seed | Duration | Source frames @60 fps | Delivery frames @30 fps |
|---|---:|---:|---:|---:|
| CHALLENGE_001 | 193847 | 9 s | 540 | 270 |
| CHALLENGE_002 | 987654 | 10 s | 600 | 300 |
| CHALLENGE_004 | 314159 | 15 s | 900 | 450 |
| CHALLENGE_005 | 998877 | 7 s | 420 | 210 |
| CHALLENGE_006 | 884422 | 9 s | 540 | 270 |
| CHALLENGE_007 | 7770001 | 10 s | 600 | 300 |

Staging receipts show:

- `ValidateOnly`: 6/6 PASS.
- `PrepareOnly`: five non-CH004 selectors PASS, with 14 metadata files per selector (70 metadata files total). CH004 was skipped to avoid duplicating its R4.2 canary preparation; the batch explicitly records that CH004 was not rehashed by the batch.
- No media, Godot, FFmpeg, FFprobe, D3, audio, mux, video encode, dispatch or release action.

The user-approved music test decisions remain in force but are metadata decisions only: Challenge D3 V5 `challenge_8bit_v1`, 104 BPM, `variation_index=0`; A/B_REPEAT music seed 840001, C_CHANGED_MUSIC_SEED 840002; gameplay seeds unchanged. These 18 D3 probes are nested tests under six selectors, not additional Smoke18 rows. D3 execution remains a separate later gate. Loop and Drill retain their existing family-specific music; do not invoke D3 on them or rewrite their WAVs.

## 5. H4 — read-only source inventory

The Matrix V5 already carries the exact Loop A/B WAV paths, sizes and hashes (including the separate L06 source-native path), and the Drill family music A/B/C paths, sizes and hashes. The earlier conclusion that Loop WAV paths were unresolved was incorrect; this successor takes the frozen Matrix V5 as the source of truth.

`tools/c11d/e6/c11de_h4_source_inventory_preflight_v1.py` checks:

1. Exact Matrix V5 and G4 manifest hashes.
2. Six canonical Challenge definitions by size and SHA-256.
3. Six LSEQ source JSONL manifests by size and SHA-256, with Matrix/G4 cross-binding.
4. Every PNG path referenced by the six Loop JSONL manifests for presence. It deliberately does not claim a PNG byte-hash check: the source JSONL pins RGB24 pixel hashes, not PNG-container byte hashes.
5. Twelve Loop family WAV assets by size and SHA-256.
6. Six Drill native E4C MP4s and six E4C qualification receipts by size and SHA-256.
7. Eighteen Drill family A/B/C WAV assets by size and SHA-256.

The audit uses only Python standard-library file reads and hashing. It does not decode media, invoke FFmpeg/FFprobe/Godot, process audio, create media, or write inside the project. Its JSON receipt is written only to a caller-supplied path outside the checkout.

### Representative snapshot result

The supplied 2026-12-18 Representative snapshot is intentionally incomplete for large historical payloads. Its H4 staging receipt is:

- 22 expected-hash records PASS.
- 34 expected-hash file records MISSING: 12 Loop WAV, 5 Drill native MP4, 17 Drill WAV.
- Loop source-frame PNG presence: 0/3,990 in the representative snapshot.
- The six Drill E4C receipts, six Challenge definitions, six Loop JSONL manifests, Matrix V5 and G4 manifest are present and match their pinned identities.
- No hash mismatch and no path-policy failure.
- Overall status: `PARTIAL_EXPECTED_INCOMPLETE_SNAPSHOT`, not a live-checkout failure.

The active checkout must run this audit without `--allow-incomplete-source-snapshot`. A full `PASS_READ_ONLY_SOURCE_INVENTORY` is required before H4 source preparation is treated as closed.

## 6. L4 v1.8 Loop preparation successor

The historical L4 v1.7 reader expected top-level `negative_control_count` and `negative_controls_passed` fields in the L3 receipt. The pinned L3 receipt schema actually stores nine entries in the `negative_controls` list, each with a negative-control result. v1.7 therefore failed against the exact existing receipt.

New ADD_ONLY file:

`tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_8.py`

Parent v1.7 SHA-256: `91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889`  
v1.8 SHA-256: `2325a6cf14f1b322126bddc2b2f812fd9d402d2269fed93e97d050ec414d44d3`

v1.8 changes only the L3 negative-control schema check: it counts the list and requires nine statuses `REJECTED_AS_EXPECTED`. It does not replace v1.7. In representative staging, this correction cleared the prior `L3_NEGATIVE_CONTROL_CARDINALITY_MISMATCH`; the next check correctly stopped because the snapshot omitted a pinned source PNG (`.../source_frame.png`). The v1.8 full `PrepareOnly` has therefore **not** been declared PASS. Run it against the complete active checkout after H4 inventory confirms the source assets.

## 7. Staging verification

- Python tests: **37/37 PASS** (H1 R3 + H2 + H3 + H4 test coverage).
- H2 route preflight: **3 families / 13 source pins PASS**.
- H3 ValidateOnly: **6/6 PASS**.
- H3 PrepareOnly: **5/5 PASS**, 14 metadata files each; CH004 reuse not rehashed by the batch.
- H4 staging inventory: `PARTIAL_EXPECTED_INCOMPLETE_SNAPSHOT`, with 34 historical file inputs and 3,990 Loop source PNGs absent from the Representative ZIP. This is expected for that snapshot.
- H4 audit static contract: only source file reads/hashes; no runtime or project writes.
- Python AST parse/compile performed in this staging environment. Windows PowerShell 5.1 AST still has to be checked by the provided operator runner.

The staging workspace is an extracted copy of the Representative snapshot plus known source overlays. It is not the operator's active checkout and is not evidence that the assets exist there today.

## 8. Operator sequence

1. Verify the bundle SHA-256 sidecar, extract to a new unique Downloads directory, and run `RUN_SMOKE18_H2_H3_H4_INSTALL_AND_VERIFY_20261220.ps1` with the active checkout path and extraction path.
2. Review the H4 inventory receipt. Do not waive missing or mismatched live sources.
3. After H4 reports full source inventory PASS, run L4 v1.8 `--prepare-only` against the active checkout. It is metadata preparation only; `--execute` is blocked by its own implementation.
4. Run the H3 batch `PrepareOnly` command against the active checkout, retaining its receipt outside the checkout. The six selectors must still validate 6/6.
5. Reconcile Drill source identities and prepare the P09 full-frame adapter candidate without modifying the existing E4C sources or family WAVs.
6. Complete the GUI/CLI H2 wiring as a separate replacement-authorized change. Until then, H2 is a tested route resolver but not a connected production dispatcher.
7. Build the per-row silent visual materialization manifest for all 18 rows. CH004 R4.2 remains a canary only. The other five Challenge runtime captures and Loop/Drill capture/compose work require exact manifest-bound one-shot authorizations before any runtime or media creation.
8. Reconcile the D3/mux candidate only after all 18 exact silent inputs are produced and verified. G5 runtime still needs separate explicit SHA-bound approval.
9. Complete audiovisual QA and a new human review of newly generated outputs. The original 306-image review is not repeated.

## 9. Permanent governance boundaries

- Active checkout is the only apply target; no clone.
- ZIPs are evidence/delivery only; never extract them over the project.
- No Git/HEAD/branch/status commands.
- No changes to the frozen C11-C manifest or D4.8 V2 policy.
- ADD_ONLY only; same-path/different-hash is a hard collision. Never overwrite prompt V62 or any existing file.
- Keep paths within 220 characters.
- PowerShell 5.1 AST must pass before Apply.
- No G4/G2/CHVIS205 or accepted 306-image review reruns absent drift.
- No Godot, FFmpeg, FFprobe, D3, audio processing, mux, video encoding, dispatch, BatchId, release or production action without the exact separate authorization required for that phase.
- Smoke18 acceptance stays 0/18 and C11-C remains production authority until later independent gates close.
