# Challenge six-row current-binding reconciliation contract — V1 — 2026-12-01

## Purpose

Create a single, row-level current-binding record for the six Smoke18 Challenge rows by reconciling evidence that already exists. This fills the row-binding/receipt seam; it is not a capture runner or a visual renderer.

## Inputs (read-only)

1. Matrix V4 candidate: all 18 row identities recomputed; root `matrix_identity_sha256` verified; six Challenge canonical definitions rehashed.
2. E6 editorial binding run `E6CHEDITORIALBIND_20261119T074340Z_361029B4`: binding manifest/receipt, 18 original source intent files, 18 source D-envelope files, and 18 E6-bound envelope outputs. The content files are mandatory and SHA-256 checked against the binding manifest/G2 runtime evidence. Their adjacent source sidecars are verified when present; absent historical sidecars are recorded as optional and are never synthesized.
3. G2 runtime run `E6CHALLENGERB_20261126T162227Z_8A803EE5`: report/receipt, 18 nested runtime summaries and 38 referenced editor/runtime stdout/stderr logs. No process is run again.
4. Immutable anchors and read-only Challenge/D3 metadata dependencies: C11-C freeze, D4.8 V2, AGENTS/CONTINUE, live Challenge editorial consumer, Challenge music profile/engine/contract/spec, E6 family fixture and Matrix V4.

The Matrix `historical_static_e1_intent_sha256` / `historical_static_d_envelope_sha256` values are a separate historical lineage. They are not required to equal the binding manifest's current source-intent/source-envelope hashes. The adapter records both lineages separately and joins the current E6-bound envelope to G2 through exact envelope SHA and embedded intent hash.

## Required result shape

- Six top-level Challenge row records, in Matrix order: CH001, CH002, CH004, CH005, CH006, CH007.
- Three nested probes per row: A, B_REPEAT, C_CHANGED_MUSIC_SEED.
- Six logical visual-source slots (one per top-level Challenge row; A/B/C share the logical gameplay source slot).
- Eighteen current E6-bound envelope identities, eighteen original source intent identities, eighteen source D-envelope identities, and eighteen G2 runtime cross-links.
- All 18 Matrix row identity hashes re-computed and checked.
- 38 G2 stdout/stderr log files rehashed without rerunning G2.

## Fail-closed predicates

- Exact path containment under the active checkout; reject symlinks/reparse points, traversal, missing files, digest/byte mismatches and invalid JSON.
- Verify every source E1 intent, source D-envelope and current E6-bound envelope by its exact content SHA-256. Verify an adjacent sidecar when present; absence is recorded as `OPTIONAL_ABSENT_NOT_SYNTHESIZED`, not repaired. A present but mismatched sidecar is a hard failure. The upstream binding manifest/receipt and G2 report/receipt sidecars remain mandatory.
- Verify Matrix V4 identity and six canonical definitions. Rehash source inputs and all 38 G2 logs again after JSON output writing.
- Verify each A/B/C row shares the gameplay seed; A and B_REPEAT share music seed `840001`; C uses `840002`; the domains remain independent.
- Verify current envelope hash and embedded `e1_intent.identity.intent_hash` against the corresponding G2 runtime summary and Matrix nested probe.
- Verify row timebase, phase-window ownership counters, editorial visible/suppressed field lists, and fixture text.
- Any zero-width HOOK/CTA field stays `OMITTED_EMPTY`; it must have no positive-width drawing range and must never fall back into GAME.
- D3 music contract/profile/engine/spec are pinned/read only; `tempo_bpm` and `duration_seconds` stay null; engine remains uninvoked.
- G2 remains a historical one-shot readback. This tool cannot launch Godot or regenerate G2.

## Outputs

Under `artifacts/tests/c11e/e6_challenge_six_row_binding_prepare_only_v2/<run_id>/`:

- `CHALLENGE_SIX_ROW_BINDING_MANIFEST_V1.json` + SHA-256 sidecar;
- `REPORT_V1.json` + SHA-256 sidecar;
- `RECEIPT_V1.json` + SHA-256 sidecar.

All outputs are test-only JSON. No screenshot, viewport pixel, image, audio, WAV, MP4 or other media file is written. The helper requires all 54 source content files (18 intents + 18 source envelopes + 18 bound envelopes), rehashes 38 runtime logs, and reports optional sidecar presence/absence without writing any missing sidecar.

## Explicit non-actions

No new E1 intent; no D envelope; no G2 rerun or authorization reuse; no GDScript/scene/source mutation; no Godot; no MovieWriter; no D3 invocation; no FFmpeg/FFprobe; no audio generation/playback; no mux/encode; no BatchId; no renderer; no dispatch; no G4/G5 transition; no release authority.

## Result interpretation

`PASS_SIX_CHALLENGE_ROWS_18_CURRENT_BINDINGS_RECONCILED_PREPARE_ONLY_TEST_ONLY` proves current row/variant/source/runtime binding consistency. It does **not** prove viewport pixels, human visual acceptance, CH004 audio listening, A/V sync, final media, E6 acceptance or Smoke18 completion.

## Matrix V4 file identity

The exact candidate file is 151,984 bytes with SHA-256 `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`. Its expected semantic matrix root is `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`; all 18 row identities must recompute exactly. The file remains a candidate and must report `matrix_frozen=false`. These checks are independent: the file SHA pins exact bytes, while the row/root calculations verify its declared semantic identities.


## V1.4.2 accounting clarification

The current binding source index has 108 records: 54 mandatory content files and 54 adjacent optional-sidecar records. Content files must always exist and match their manifest SHA-256. A present sidecar must match exact text/hash; an absent sidecar is recorded as `OPTIONAL_ABSENT_NOT_SYNTHESIZED`. The helper must never add sidecars. Do not count present sidecars as mandatory content files. The expected report counts are `binding_source_files_rehashed=54`, `optional_sidecars_present_and_verified` from 0 to 54, and `optional_sidecars_absent_not_synthesized` as the complement to 54.
