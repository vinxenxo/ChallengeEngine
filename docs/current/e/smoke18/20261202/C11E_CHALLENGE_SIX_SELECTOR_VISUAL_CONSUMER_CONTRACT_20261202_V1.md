# Challenge six-selector visual-consumer contract — V1 — 2026-12-02

## 1. Purpose and status

This contract defines a deterministic, D-owned `PREPARE_ONLY` readback plan for the six Smoke18 Challenge rows. It transforms the already-reconciled V1.4.2 binding manifest into 18 independently identifiable one-envelope consumer descriptors and six logical visual-source slots.

It is not a Godot runner, renderer, QImage compositor, viewport capture, pixel hash, MovieWriter, muxer, multi-selector orchestrator, media generator or human visual approval. V1.5.0 must stop after writing JSON contract/report/receipt and sidecars.

## 2. Exact upstream evidence

Input run: `CHALLE6ROWBIND_20261201T230115Z_BAE38A63`.

- Current-binding manifest SHA-256: `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`.
- Report SHA-256: `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`.
- Receipt SHA-256: `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.
- Run shape: 6 Challenge rows, 18 nested probes, 6 logical visual-source slots, 18 current bound envelopes, 18 source E1 intents, 18 source D envelopes, 38 old G2 logs rehashed, Matrix 18/18.

The three V2 producer JSON files and each adjacent `.sha256` sidecar are mandatory. The 18 E6-bound envelope JSON files and sidecars are mandatory: the live consumer's `configure_from_file` requires an exact SHA-256 sidecar. The 18 original E1 intent and 18 source D-envelope content hashes are checked; a historical optional sidecar that is absent remains absent and is recorded as such. A present but invalid sidecar fails closed.

## 3. Source pins

The helper pins 24 files: the immutable C11-C manifest, D4.8 V2 policy, AGENTS/CONTINUE, live D Challenge consumer, D3/music metadata dependencies, family fixture, Matrix V4 candidate, E1/D3 contract/spec, presentation adapter, C11C visual layer/typography/header animator, UnifiedSocialFrame code/scene, VideoTimeline, GeneradorMaestro/Main/project, Challenge presentation policy, D1.5 layout contract, and V1.4.2 binding helper. Every path, byte count and SHA must match. These pins are also checked in external installer Verify before a new package can be applied.

## 4. Row and probe shape

Rows, in exact order:

`CHALLENGE_001`, `CHALLENGE_002`, `CHALLENGE_004`, `CHALLENGE_005`, `CHALLENGE_006`, `CHALLENGE_007`.

Each row contains exactly three nested descriptors, in order:

1. `A`
2. `B_REPEAT`
3. `C_CHANGED_MUSIC_SEED`

Each row contains one logical source slot shared by the triplet. A/B/C use the same canonical definition, gameplay seed, source timebase, phase windows and visual editorial projection. Music seed metadata is A/B `840001`; C `840002`. Music seed is excluded from the visual projection digest; source E1 intent identity is also excluded. The digest equality is a planned-input equivalence check, not pixel identity.

Reuse dispositions remain: CH001/002/005/006/007 `FRESH_REQUIRED`; CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY`.

## 5. Timebase and editorial fields

All Challenge sources use 60 fps. All phase ranges are source-frame half-open intervals `[start_frame, end_frame)` and the four phases are contiguous `HOOK`, `GAME`, `REVEAL`, `CTA`. Counts must sum exactly to source frame count; negative, non-integer, boolean or missing phase counts fail.

The exact six-field policy is:

| Field | Region | Source phase window |
|---|---|---|
| `title` | HEADER | HOOK |
| `subtitle` | HEADER | HOOK |
| `player_name` | CHALLENGE_OVERLAY | HOOK + GAME |
| `challenge_label` | CHALLENGE_OVERLAY | HOOK + GAME |
| `call_to_action` | FOOTER | CTA |
| `language` | METADATA | none |

Only `title`, `subtitle` and `call_to_action` can be `READY_FOR_ISOLATED_TEST_PIXEL_DRAW`; player/challenge labels remain `BLOCKED_GEOMETRY_UNRESOLVED`; `language` remains `METADATA_ONLY`. Zero-length windows remain `OMITTED_EMPTY`; they cannot be shifted into GAME. CH005 zero HOOK/CTA values remain suppressed.

Each field carries effective value hash and the exact Challenge presentation policy and D1.5 layout contract hashes. Any policy/layout/hash/region/window mismatch fails closed.

## 6. Sampling plan

For each probe, the plan includes:

- first, midpoint and last frame of every non-empty phase;
- frame immediately before and at each phase start;
- frame immediately before and at each phase end;
- first and final source frame.

Frame indexes are clamped to valid source frames by omission of out-of-range candidates; duplicate indexes are merged and retain all reason tags. Empty phases produce no interior sample. Every sample is labelled with its expected half-open phase or `OUTSIDE_PHASE_RANGE` and expected visible-field/region-owner state.

This is a set of proposed future sample targets. It does not create an image or prove what Godot actually draws.

## 7. Expected consumer state

The exact pinned D consumer is a single-envelope instance. The contract records:

- one C11C shared-layer mount per envelope consumer;
- D header/footer owner frames derived from current field windows and cross-checked against G2's existing header/footer counters;
- header/footer reserved backgrounds remain opaque black for every frame while the D envelope is enabled;
- inactive region text and rules remain hidden;
- D shared footer owns native CTA only while D CTA is active; otherwise the native Challenge PresentationUI owns CTA;
- native CTA owner frame total remains `null` in PREPARE_ONLY because the prior G2 summary did not record it. It must be measured, not inferred, in a later separately authorized run.

A future orchestrator still needs separate design/qualification. The 18 descriptors do not assert concurrent or batched operation.

## 8. Fail-closed and write boundary

- All source paths are relative and contained under the active root; reject traversal, symlinks/reparse points, missing files, bad byte/hash identities and invalid JSON.
- Recheck source identities after outputs are written.
- Create output directory exclusively; refuse existing run paths; JSON output files and `.sha256` sidecars use exclusive-create semantics.
- Write only the contract/report/receipt JSON and sidecars to `artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1/<run_id>/`.
- No E1 intent, D envelope, runtime log, Godot process, renderer, QImage, screenshot, pixel hash, FFmpeg, FFprobe, audio, mux, encode, media, BatchId, dispatch or project-release state is produced or changed.

## 9. Future pixel readback is a distinct gate

A future Godot/QImage/viewport readback requires its own live source preflight, exact command and output allowlist, process/concurrency/timeouts/failure handling, independently reconciled receipt and separate narrowly scoped one-shot operator authorization. The G2 authorization has already been consumed. V1.5.0 provides no such authority.

## 10. Governance

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
