# Challenge E6 music parameter decisions — V1 — 2026-12-03

## Current validated metadata

All six Challenge selectors use 60 fps gameplay inputs. The source gameplay durations below are derived exactly from source frame counts; they are not music-duration decisions.

| Selector | Frames | Source duration | Gameplay seed | A/B music seed | C music seed |
|---|---:|---:|---:|---:|---:|
| CH001 | 540 | 9 s | 193847 | 840001 | 840002 |
| CH002 | 600 | 10 s | 987654 | 840001 | 840002 |
| CH004 | 900 | 15 s | 314159 | 840001 | 840002 |
| CH005 | 420 | 7 s | 998877 | 840001 | 840002 |
| CH006 | 540 | 9 s | 884422 | 840001 | 840002 |
| CH007 | 600 | 10 s | 7770001 | 840001 | 840002 |

Profile: `challenge_8bit_v1`; engine: D3 V5. A/B_REPEAT share the same music seed. C_CHANGED_MUSIC_SEED differs. These seeds remain metadata-only in the E6-bound inputs.

## Decisions still required

`tempo_bpm` remains null and `music_duration_seconds` remains null. Do not infer BPM from the profile name, reuse CH004 parameters as defaults, or set music duration equal to source duration without explicit operator decision. The operator must select a tempo and a duration policy (source-duration match or another explicitly stated value) before any D3 request is constructed. Variation index and all other D3 inputs must then be revalidated against the pinned V5 engine, profile and E1 contract.

CH004's historical human listening review is approved, but its A/V reuse remains conditional on current E6 D-consumer fixture and pixel/layout evidence. CH001/002/005/006/007 remain fresh-required. No audio is generated or played by this document or its associated PREPARE_ONLY package.

## Execution boundary

D3 invocation: 0. Audio files: 0. Playback: 0. Mux/encode/media/dispatch: 0. `release_authority=NONE`. A future D3 TEST_ONLY run requires a separate precise scope, complete parameter register, exact input hashes, process/output allowlist and explicit one-shot authorization.
