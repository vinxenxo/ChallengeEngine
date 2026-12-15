# C11-E Smoke18 — P09 D-only QImage pixel compositor V2

**Date:** 14 December 2026  
**Status:** `CORRECTIVE_ADD_ONLY_CANDIDATE_STATIC_TESTS_PENDING_WINDOWS_VALIDATION`  
**Baseline:** `ChallengeEngineV01_STATELESS_AI_WORK_20261214_210514_941_25490e5e.zip`  
**Baseline SHA-256:** `8705c58e606e418c34b697615cea3db0e8078fd9b7ed1e61503f64f4fc51c396`

## Purpose

V2 is an ADD_ONLY correction to the P09 V1 compositor module. It corrects the C11C family identity expected for three Loop rows so that request validation follows the canonical D9.10 producer derivation from Matrix V5. It does not replace, delete or mutate V1.

## Correction

The D9.10 producer at `tools/c11d/d9/c11e_smoke18_d910_d_only_composition_consumer_v1.py` derives Loop `content_identity.family_id` as `c11c_<Matrix V5 family_id>_v1`. The P09 V1 constants for E6-L-01, E6-L-02 and E6-L-06 used shortened identities and therefore rejected otherwise correctly identified requests. V2 uses:

| Row | Matrix V5 `family_id` | Canonical D9.10 identity |
|---|---|---|
| E6-L-01 | `fractal_bloom` | `c11c_fractal_bloom_v1` |
| E6-L-02 | `geometric_waves` | `c11c_geometric_waves_v1` |
| E6-L-03 | `invisible_forces` | `c11c_invisible_forces_v1` |
| E6-L-04 | `living_particles` | `c11c_living_particles_v1` |
| E6-L-05 | `sacred_symmetry` | `c11c_sacred_symmetry_v1` |
| E6-L-06 | `geometric_waves` | `c11c_geometric_waves_v1` |

All 12 row identities, request-hash pins, frame counts, timebases, source pins, P08 palette pins, Policy V6 and Output Contract V2 remain unchanged. Drill family ids remain exactly the Matrix V5 ids.

## Regression coverage

The V2 test suite adds an explicit six-row test that derives the expected family identity from Matrix V5 using the same D9.10 rule. It retains the V1 no-media static checks for exact 12-row pinning, P08 self-hash/source pins, baseline source verification, phase boundaries, lazy Qt import and fail-closed authorization.

The build-time baseline validation rehashed all 21 P08 source pins against the supplied 14-Dec snapshot. No output media or source media were processed.

## Limits and authority

This correction does not validate or reconstruct the standalone D-only request-set JSON, does not substitute the older V1 payload and does not change any request hash in Output Contract V2. It does not call QImage, decode LSEQ/MP4 frames, launch Godot/FFmpeg/FFprobe, access audio, write media, mux, dispatch or authorize release.

The exact per-row request object must still be produced by the deterministic D9.10 chain and pass `validate_binding_request` against the pinned Output Contract V2 request SHA before any composition. The currently missing standalone request-set file is not recreated here.

`G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `E6_ACCEPTED=0/18`; `release_authority=NONE`. This package grants no G4/G5 authority.
