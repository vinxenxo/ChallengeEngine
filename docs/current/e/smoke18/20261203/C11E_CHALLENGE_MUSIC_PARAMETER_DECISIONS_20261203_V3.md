# Challenge E6 music parameter decisions — V3 — 2026-12-03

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

## CHVIS190 continuation disposition — V2 (2026-12-03)

CHVIS180 has passed the static music register and CHVIS190 keeps this lane isolated from visual capture. Six Challenge selectors retain gameplay seeds and metadata-only music seeds A/B=840001 and C=840002. The profile remains `challenge_8bit_v1`, engine D3 V5.

`tempo_bpm` and the music-duration policy remain null. Source durations derived from 60 fps frame counts are facts about gameplay input, not authorization to match music duration. No BPM is inferred, no historical CH004 value is reused, and no D3 invocation/audio playback/generation occurs in CHVIS190. Before any D3 request, the operator must explicitly decide BPM and whether music duration matches source duration or uses another stated value; then all E1/D3 inputs and pins must be revalidated and separately authorized.


## CHVIS190 visual lane does not block on music decisions

CHVIS190 carries music seeds only as metadata: A/B_REPEAT=840001 and C_CHANGED_MUSIC_SEED=840002. The visual consumer bypasses the audio/export hook and performs no D3 call. The unresolved BPM and duration policy therefore do not block preparation of the visual consumer route, but they continue to block any Challenge music generation or A/V media acceptance.

Keep `tempo_bpm=null` and `duration_policy=null` until the operator explicitly decides. Source gameplay durations (9, 10, 15, 7, 9 and 10 seconds) are not themselves a music-duration policy. Do not reuse CH004 or Loop/Drill values as fallback.
