# C11-E Current Authority — V255 — 2026-12-02

**Authority:** TEST_ONLY engineering continuation. This revision records the completed V1.5.1 direct ADD_ONLY installation and independent postimage/pin audit, its one PREPARE_ONLY helper stop at lineage cardinality, and the V1.5.2 surgical accounting correction candidate. It grants no Godot, pixel, media or release authority.

## Global Smoke18 state

Exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill. Challenge A/B_REPEAT/C_CHANGED_MUSIC_SEED are 18 nested probes, not additional Smoke18 rows.

| Control | State |
|---|---|
| E6 accepted | `0/18` |
| Matrix V4 | `CANDIDATE_NOT_FROZEN` |
| G3b | `NOT_COMPLETE` |
| G4 | `BLOCKED` |
| G5 | `NOT_AUTHORIZED` |
| Renderer / dispatch | `OFF` / `FALSE` |
| Release authority | `NONE` |

## Latest read-only snapshot

Operator snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261201_222244_079_8a6ac3d0.zip`.

- SHA-256: `71eed957d3a78a4c4be7830bb9333e2bb01fc5f97966d8b04e0c263a30b246c3`
- Size: 71,054,977 bytes; 29,549 ZIP members.
- Operator evidence: 44,096 source files scanned; 29,547 included; representative media mode; six representative media samples; no complete scoped media payloads; 8,673 scoped media hashes inventory-only.
- Operator evidence: ZIP reopen and entry rehash PASS. This audit independently recomputed the archive SHA and checked ZIP CRC/member readability.
- Snapshot is read-only context, not a live checkout mirror. Never extract it over the active checkout.

The snapshot contains the 18 current 19-Nov E6-bound D envelopes and their binding manifest. The V2 current-binding run below was produced after the snapshot and is independently pinned by the V1.5.1/V1.5.2 helper lineage; do not rerun it.

## Completed evidence — preserve, do not repeat

### Challenge current binding V2

Run `CHALLE6ROWBIND_20261201T230115Z_BAE38A63`:

- `PASS_SIX_CHALLENGE_ROWS_18_CURRENT_BINDINGS_RECONCILED_PREPARE_ONLY_TEST_ONLY`
- 6 rows, 18 nested probes, 6 logical visual-source slots.
- 18 current envelopes, 18 source intents, 18 source D envelopes.
- 38 prior G2 runtime logs rehashed; Matrix identities 18/18.
- Manifest SHA `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`.
- Report SHA `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`.
- Receipt SHA `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.

This PASS is source/binding/runtime identity reconciliation, not pixel or human acceptance.

### V1.5.0 direct installation and audit

The V1.5.0 archive SHA was `6ba5c32ecbeedf73eb86e0f17e85b931e0b6b9458bfa8bb46b3762943bf0372d`. The operator's native PowerShell 5.1 Verify reported 24/24 source pins and 16/16 destinations absent; no project mutation/copy/staging. Apply then reported 16 additions, zero idempotent, target `PRIMARY_CHECKOUT_ONLY`, and `PASS_ADD_ONLY_DIRECT_ACTIVE_CHECKOUT`.

The following independent read-only audit passed:

- plan/receipt link and preflight link: PASS;
- ADD_ONLY journal results: 16/16;
- postimages rehashed from the active checkout: 16/16;
- protected source pins rehashed: 24/24;
- copy, staging and project clone: FALSE.

Plan SHA `4e6aa908a5295a1dfc1f682aa8c014c337c349d317da5ea2e206f89313e23a36`; receipt SHA `b9361aa7bdf71820a706471ef5597f712250f8cbc1abe4a25b1a49961bb57a08`; receipt sidecar SHA `53f36ec8c9988d0bbf899c8ec5b9bb7bd29506f4f60ebcc7e92930f25737d5c2`.

### V1.5.0 helper attempt — BLOCKED, do not repeat

The V1.5.0 helper was invoked once with `PREPARE_ONLY` and the installation audit passed first. Console result:

`ContractError:V2_EDITORIAL_PROJECTION_MISMATCH:E6-CH-001::A`

The helper failed while building the first row, before it creates its output subtree. Its code creates the output root/run directory only after all six contract rows have passed validation, so this failed invocation cannot have written the contract/report/receipt outputs. Do not rerun V1.5.0.

## Root cause and exact correction

Two defects were found by comparing the V1.5.0 consumer helper with the actual V2 producer schema and the latest snapshot's 18 binding envelopes.

1. **Over-broad zero-window classification.** V1.5.0 treated every field with disposition `OMITTED_EMPTY` (except language) as `suppressed_zero_window_fields`. CH001-A has empty `player_name` and `challenge_label` values, but those are challenge-overlay fields whose declared source windows include `GAME` and are not zero-window suppression slots. The binding manifest correctly expects CH001-A to show `call_to_action` and suppress only `title` and `subtitle`. The consumer helper's set therefore disagreed with the correct binding result.
2. **Latent V2 probe-shape mismatch.** The V2 producer emits `probe.editorial` as `{visible_fields, suppressed_zero_window_fields}`. It does not emit `probe.editorial_fields`. V1.5.0's `visual_projection_hash()` attempted to read the nonexistent `probe.editorial_fields.fields` key. This was not reached because defect 1 stopped the first probe. Without correction, it would have caused a later `KeyError`.

V1.5.1 changes only the new helper implementation and its versioned output directory. It now classifies zero-window suppression only for `title`, `subtitle`, and `call_to_action`, and only when every declared source range for that field is zero-width. `player_name` and `challenge_label` remain governed by their overlay geometry policy and are not classified as header/footer zero-window suppressions. The projection digest now consumes the derived and validated editorial field projection returned by `validate_editorial_fields()`, not a nonexistent V2 producer property. The V2 input files, their hashes, G2 logs, envelopes, Matrix, fixture, C11-C and D4.8 are unchanged.

## V1.5.1 regression evidence — build-time, no checkout writes

- Python compile: PASS (Python 3.13.5).
- Focused unit tests: 19/19 PASS, including CH001-A exact classification, CH005's three zero-window display fields, an omitted field with a non-zero window, and V2 producer-shape compatibility.
- Snapshot integration check against all 18 actual envelopes: 18/18 binding visible/suppressed projections matched; six A/B/C visual triplet projections matched 6/6; `build_contract_rows()` completed 6 rows / 18 descriptors / 117 sample-frame descriptors.
- The snapshot integration check uses actual snapshot envelopes and binding manifest plus a synthetic V2 row wrapper for the schema-bound function path. It is not a live active-checkout run and does not replace V1.5.1 Verify/Apply or the target helper execution.
- No Godot, QImage, pixel hash, renderer, FFmpeg/FFprobe, audio, mux, encode, media, BatchId or dispatch was invoked.

## V1.5.1 package and installation boundary — historical, completed

V1.5.1 was an ADD_ONLY hotfix with helper path `tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_1.py` and unique output subtree `artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_1/`. Its direct installation and independent postimage/pin audit are complete (16/16 postimages, 24/24 pins; no copy/staging/clone). Its one helper invocation then stopped before output creation at `SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:72`; the exact diagnosis and V1.5.2 correction are recorded in the later section below. Do not invoke the V1.5.1 helper again. This historical package is superseded for the current Challenge visual-consumer step by V1.5.2.

## Remaining family predicates

- Challenge CH001/002/005/006/007: `FRESH_REQUIRED`; CH004: `REUSE_CONDITIONAL_ANCHOR_ONLY`, human audio listening pending.
- Visual Loop: six rows BLOCKED pending exact source branch/lineage, colorimetry and resampler decisions. Preserve LSEQ; do not repeat it or infer `yuvj420p`/`pc` semantics.
- Visual Drill: preserve PLAN_ONLY, sampled QImage, 18 WAV source readback and 4,380-frame full-frame visual PASS. Future sync/listening/human QA reuses existing MP4/WAV; do not regenerate.

## V1.5.1 execution outcome and V1.5.2 exact correction

V1.5.1 Verify/Apply and the subsequent independent receipt audit passed: plan/receipt/preflight links PASS, ADD_ONLY journal 16/16, active-checkout postimages 16/16, protected pins 24/24, and no copy/staging/clone. Its helper was invoked once and stopped before output creation at `SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:72`.

This is an accounting-type error, not 72 source files or 36 duplicate files: 18 probes × (source intent + source D envelope) = 36 content files; `_rehash_source_lineage()` also records 36 sidecar checks. Present sidecars correctly return status PASS, so the former predicate counted both record types. V1.5.2 helper v1_0_2 separates records using `expected_content_sha256`, checks 36 unique content path/SHA identities and 36 one-to-one sidecar links, and retains/rechecks all 72 records. The failed v1_0_1 helper is not repeated and its output root is not reused.

## Next order

1. V1.5.2 native PowerShell 5.1 Verify only; review 24 pins, 16 destinations, zero collisions and exact external preflight receipt/sidecar.
2. After exact preflight binding, direct ADD_ONLY Apply to the active checkout; independently audit plan/receipt linkage, 16 postimages and 24 pins.
3. Run V1.5.2 helper v1_0_2 once with target Python 3.13.14; review 36 content files / 36 sidecar checks / 72 total lineage records, 6 rows / 18 probes / 6 slots, samples and evidence hashes.
4. Keep pixel/QImage/Godot consumer execution as a separate gate requiring its own exact live preflight and one-shot authorization; G2 authorization is consumed.
5. Close CH004 listening, five fresh Challenge A/V rows, six Loop source/color/resampler decisions and Drill D+E sync/listening; only then reconcile all 18 rows and complete G3b/Matrix V4 review. G4/G5 remain separate.

## Protected boundaries

C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 policy SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` are immutable. No Git/HEAD/status/branch checks. ZIP snapshots are read-only; never extract them over the active checkout. No clone, stage, mirror, full checkout copy or Robocopy.
