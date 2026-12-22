# C11DE H1 R4.3 — Challenge six-selector PrepareOnly

Date: 2026-12-20  
State: `PREPARE_ONLY_CANDIDATE_VALIDATED_ON_E0D8_SNAPSHOT; ACTIVE_CHECKOUT_RUN_PENDING`

## Purpose

R4.3 reuses the already pinned C Challenge launcher and R4.2 bounded-runtime hardener to prepare six Smoke18 Challenge selector-specific C launcher derivatives. It does not create a second renderer, use PNG `Image.save_png()` capture, modify `GeneradorMaestro.gd`, modify `Main.tscn`, or replace the C launcher source.

## Baseline and immutable dependencies

- Checkout snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261220_220459_504_e0d8ca39.zip`
- Snapshot SHA-256: `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`
- Matrix V5 SHA-256: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`
- D4.8 R1V qualification policy V2 SHA-256: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`
- CHVIS210 policy candidate SHA-256: `21b7bf7c619454f13db092475b4f79ce7bbd57382f8d1c9986e9e1f9a22e051b`
- CHVIS210 authorization-gaps SHA-256: `106781ed223b93200a813628129d2a9d1f9fbad87cdb73382cb8f5a5380789ab`
- H1 R3 source module SHA-256: `2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c`
- H1 R4.2 hardener SHA-256: `9a9f34dd5a5707fb71a2b0654796d24898bb90abd4a48548a5d26b65179c1069`

D4.8 V2 remains unchanged and is not extended by R4.3. Its execution authority is limited to the bounded R1V qualification scope; Smoke18 D9 requires its own separate policy resolution.

## Six selector identity and timebase

| Selector | Source frames @60fps | Delivery frames @30fps | Gameplay seed | Music seed |
|---|---:|---:|---:|---:|
| CHALLENGE_001 | 540 | 270 | 193847 | 840001 |
| CHALLENGE_002 | 600 | 300 | 987654 | 840001 |
| CHALLENGE_004 | 900 | 450 | 314159 | 840001 |
| CHALLENGE_005 | 420 | 210 | 998877 | 840001 |
| CHALLENGE_006 | 540 | 270 | 884422 | 840001 |
| CHALLENGE_007 | 600 | 300 | 7770001 | 840001 |

Across all six envelopes: 3,600 source frames, 1,800 delivery frames, 24 phase ranges, 48 start/end boundaries; all 48 boundaries are even. This makes `source_index=2*output_index` technically consistent with the currently inspected envelopes. It remains `PROPOSAL_ONLY_VERIFIED_ALL_SIX_NOT_POLICY_ADOPTED`; CHVIS210 approval is still required before that mapping can be used at runtime.

Five accepted H3 PrepareOnly products are reused byte-for-byte; they are not rerun. CHALLENGE_004 is built in memory from its Smoke18 request fixture because the earlier H3 batch intentionally skipped it in favor of the R4.2 canary. The R4.2 canary is not rerun or overwritten. Its receipt still records human review as pending.

## Outputs

Root:

`artifacts/tests/c11de_challenge_factory_h1_v2_r4_3/`

One request directory per selector, each containing:

- `E1_INTENT_V1.json` plus SHA-256 sidecar
- `D_EDITORIAL_ENVELOPE_V1.json` plus SHA-256 sidecar
- `C_FACTORY_LAUNCH_SPEC_V2_R4_3.json` plus SHA-256 sidecar
- `C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_3.ps1` plus SHA-256 sidecar
- `C11C_CHALLENGE_LAUNCHER_DIFF_V2_R4_3.json` plus SHA-256 sidecar
- `RUNTIME_AUTHORIZATION_TEMPLATE_V3.json` plus SHA-256 sidecar

Master receipt:

`artifacts/tests/c11de_challenge_factory_h1_v2_r4_3/R4_3_SMOKE18_CHALLENGE_PREPARE_ONLY_RECEIPT_V1.json`

The PrepareOnly writer is idempotent: a second run verifies identical payloads and reproduces the same receipt bytes/SHA. A non-identical collision is a hard stop.

## Runtime and authorization gates

PrepareOnly creates no row runtime authorization files, no policy approvals, no exact D9 one-shot manifest, no media, and no release evidence.

Every derived launcher requires all of the following before any native process can start:

1. A distinct CHVIS210 policy approval record with `APPROVED_BY_OPERATOR_AND_GOVERNANCE`, the exact CHVIS210 and current D4.8 hashes, approved all-six-selector time mapping, and visual-only scope.
2. A distinct final Smoke18 D9 one-shot manifest binding the full 18-row set, Matrix V5, the approved policy record, D4.8, input identities, output allowlist, process bounds, and visual-only scope.
3. A separate operator one-shot approval whose SHA binds that exact manifest and the CHVIS210 approval record.
4. A per-row V3 runtime authorization whose token binds the derived launcher, E1/envelope, CHVIS210 approval, D9 one-shot manifest and D9 approval hashes.

Required future files (not created by R4.3):

- `artifacts/authorizations/c11de_smoke18_d9_visual_policy/CHVIS210_APPROVAL_V1.json`
- `artifacts/tests/c11e/e6_d9_silent_video_materialization/SMOKE18_D9_ONE_SHOT_MANIFEST_V1.json`
- `artifacts/authorizations/c11de_smoke18_d9_visual_policy/D9_ONE_SHOT_APPROVAL_V1.json`
- Per-row auth under `artifacts/authorizations/c11de_challenge_h1_v2_r4_3/`

The final one-shot manifest must carry both the exact `row_ids` array and 18 `rows` objects. For Challenge rows, each `row_id` object must include `family=challenge`, the exact `request_id`, `e1_intent_sha256`, `e1_intent_file_sha256`, `envelope_sha256`, `derived_launcher_sha256`, `source_fps=60`, `source_frames`, `delivery_fps=30`, and `delivery_frames`. The launcher verifies that the current selector has exactly one matching manifest row and that all per-row hashes/timebase values equal the row-specific runtime authorization. The manifest also binds `matrix_v5_sha256`, current CHVIS210 policy approval SHA, D4.8 SHA, and the approved all-six mapping status.

The one-shot approval file must bind the exact manifest SHA and exact policy-approval SHA, set `runtime_authorized=true`, scope `SMOKE18_D9_VISUAL_ONLY`, and keep `g5_execution_authorized=false` and `release_authority=NONE`. The per-row authorization token additionally binds the derived launcher SHA, policy approval SHA, full D9 manifest SHA, and one-shot approval SHA.

The policy and one-shot schemas and required properties are enforced by the launcher gate in the R4.3 code. R4.3 does not create or approve any of these files.

## Runtime contract preserved for a later approved one-shot

- Existing C launcher + Godot Movie Maker; source 540x960, 60fps.
- FFmpeg final delivery video-only; output 720x1280, 30fps, H.264 High, yuv420p, TV range.
- FFprobe final QC requires exactly one video stream and zero audio streams, expected frame count/FPS/duration.
- Temporary Godot Movie Maker AVI may contain the known PCM stream; the final MP4 must be silent. This follows the later architecture recovery milestone and does not authorize PCM/audio production.
- Godot max 1, FFmpeg max 1, FFprobe max 2; 900/900/120-second timeouts; exact executable path/version/SHA pins are carried from R4.2.
- No D3, music generation, audio, PCM generation, mux, dispatch, publication, or release in this increment.

## Validation performed on the snapshot copy

- Python syntax compile: PASS.
- Unit tests: 14/14 PASS.
- Six-selector ValidateOnly: PASS.
- H1 source/dependency pins: 16 unique pins.
- Timebase: 48/48 phase boundaries even; mapping still proposal-only.
- Five H3 preparations reused; no re-run.
- CH004 metadata built in memory; no canary re-run.
- PrepareOnly on an isolated hardlink copy: 6/6 directories created.
- Second PrepareOnly run: PASS idempotent; same master receipt SHA.
- Generated launchers: all six contain policy + exact 18-row D9 manifest + separate D9 one-shot approval gates; no `R4_2`/`CH004_CANARY_ONLY` references remain.
- No Godot, FFmpeg, FFprobe, D3, audio, mux, dispatch, media or release invoked.

The active Windows checkout still requires the operator runner to verify PowerShell 5.1 AST for all six generated launchers, verify output sidecars, and install only the new module/tests/docs/prompts using ADD_ONLY. This package is not a D9 runtime authorization.
