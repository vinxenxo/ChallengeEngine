# Challenge six-selector visual-consumer contract — V3 — 2026-12-02

## 1. Purpose and status

This version specifies the D-owned `PREPARE_ONLY` readback plan for six Smoke18 Challenge rows. It transforms the already-reconciled V1.4.2 binding manifest into 18 independently identifiable one-envelope consumer descriptors and six logical visual-source slots. V1.5.1 corrected two consumer-helper defects, and V1.5.2 corrects the subsequent source-lineage count without changing any source envelope, Matrix identity, binding source, G2 evidence, D consumer, C11-C or D4.8 file.

This is not a Godot runner, renderer, QImage compositor, viewport capture, pixel hash, MovieWriter, muxer, multi-selector orchestrator, media generator or human visual approval. V1.5.2 must stop after writing JSON contract/report/receipt and sidecars.

## 2. Upstream evidence

Input run: `CHALLE6ROWBIND_20261201T230115Z_BAE38A63`.

- Manifest SHA-256: `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`.
- Report SHA-256: `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`.
- Receipt SHA-256: `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.
- Shape: six Challenge rows, 18 nested probes, six logical visual-source slots, 18 current bound envelopes, 18 source E1 intents, 18 source D envelopes, 38 prior G2 logs rehashed, Matrix 18/18.

The three V2 producer JSON files and their adjacent `.sha256` sidecars are mandatory. The 18 E6-bound envelope JSON files and sidecars are mandatory. The original source E1/D envelope content hashes are checked; absent historical optional sidecars remain absent and are recorded. Present invalid sidecars fail closed.

## 3. Six-row structure

Rows, exact order: `CHALLENGE_001`, `CHALLENGE_002`, `CHALLENGE_004`, `CHALLENGE_005`, `CHALLENGE_006`, `CHALLENGE_007`.

Each row has exactly three nested descriptors in order: `A`, `B_REPEAT`, `C_CHANGED_MUSIC_SEED`. Each row has one logical visual-source slot shared by the triplet. A/B/C share canonical definition, gameplay seed, source timebase, phase windows and visual editorial projection. Music seed metadata is A/B `840001`; C `840002`; music seed and E1 intent identity are excluded from the visual projection digest. Digest equality is planned-input equivalence, not pixel identity.

Reuse remains: CH001/002/005/006/007 `FRESH_REQUIRED`; CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY`.

## 4. Timebase, fields and zero-window semantics

All Challenge sources use 60 fps, with contiguous half-open source-frame phases `HOOK`, `GAME`, `REVEAL`, `CTA`. Counts must cover the exact source frame count; negative, non-integer, boolean or missing ranges fail.

| Field | Region | Source window | Projection role |
|---|---|---|---|
| `title` | HEADER | HOOK | Drawable display field |
| `subtitle` | HEADER | HOOK | Drawable display field |
| `player_name` | CHALLENGE_OVERLAY | HOOK + GAME | Overlay field; geometry remains blocked |
| `challenge_label` | CHALLENGE_OVERLAY | HOOK + GAME | Overlay field; geometry remains blocked |
| `call_to_action` | FOOTER | CTA | Drawable display field |
| `language` | METADATA | none | Metadata only |

Only `title`, `subtitle`, and `call_to_action` participate in `suppressed_zero_window_fields`. A display field is included in that set only when its disposition is `OMITTED_EMPTY` and **every declared source range has zero width**. `player_name` and `challenge_label` are never reclassified as header/footer zero-window suppressions merely because their value is empty. They remain subject to the overlay geometry policy. `language` is metadata and is never part of visible or zero-window display projection.

A/B/C target projections must exactly match the binding's visible and suppressed field lists. No zero-width HOOK or CTA value may be moved into GAME. CH005 intentionally suppresses title, subtitle and CTA.

The helper derives the full six-field record from each validated current envelope. The V2 producer supplies `probe.editorial.visible_fields` and `probe.editorial.suppressed_zero_window_fields`; it does not supply `probe.editorial_fields.fields`. Visual projection hashing therefore consumes the derived validated field records returned by the envelope validator, not a field absent from the V2 schema.

## 5. Sampling plan

Each probe includes first/midpoint/last frame of each non-empty phase, both sides of each phase boundary and the first/final source frame. Out-of-range candidates are omitted; duplicate frame indexes merge reason tags. Empty phases produce no interior sample. Every sample is labelled with its expected half-open phase or `OUTSIDE_PHASE_RANGE` and expected visible-field/region-owner state.

These are future QA sample targets only. They do not create an image or prove what Godot draws.

## 6. Expected consumer state

The pinned D consumer is a single-envelope instance. The contract records one C11C shared-layer mount per envelope consumer, D header/footer owner frame counts cross-checked against the existing G2 summary, opaque-black reserved header/footer backgrounds, hidden inactive text/rules, and D shared-footer ownership of CTA only while D CTA is active. Native CTA owner total remains `null` because the prior G2 report did not record it; it must be measured, not inferred, in a later separately authorized run.

Eighteen descriptors do not prove a multi-selector orchestrator.

## 7. Fail-closed/write boundary

All paths remain root-contained and reject traversal, symlinks/reparse points, missing files, bad hashes/sizes and invalid JSON. Inputs are rechecked after outputs are written. Output directories and files are exclusive-create; a previous run is never overwritten.

V1.5.2 writes only contract/report/receipt JSON and SHA-256 sidecars below:

`artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2/<run_id>/`

No E1 intent, D envelope, runtime log, Godot process, renderer, QImage, screenshot, pixel hash, FFmpeg, FFprobe, audio, mux, encode, media, BatchId, dispatch or release state is produced or changed.

## 8. Separate future pixel gate

A future Godot/QImage/viewport readback requires separate live preflight, exact command/output allowlist, process/concurrency/timeout/failure policy, independently reconciled receipt and separate narrow one-shot operator authorization. G2 authorization is consumed.

## 9. Governance

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.


## 10. Source lineage accounting (V1.5.2)

There are 18 nested probes and two source-content files per probe: 18 E1 source intents + 18 D source envelopes = 36 content files. Each is paired with one `.sha256` sidecar check. When all sidecars are present the validation ledger therefore contains 72 records, but exactly 36 of those records represent source content. The helper classifies sidecars by `expected_content_sha256`, requires 36 unique content paths/hashes, 36 sidecar checks, and exact one-to-one matching of each sidecar's expected content SHA to its source. All 72 original records are preserved and checked again after output creation; no sidecar is generated or repaired.
