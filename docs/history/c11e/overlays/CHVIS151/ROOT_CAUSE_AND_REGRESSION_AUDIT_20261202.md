# CHVIS151 — V1.5.0 helper root-cause and regression record — 2026-12-02

## Operator failure signature

The native PS 5.1 install audit passed: plan/receipt/preflight linkage PASS; 16/16 additions; 16/16 postimages; 24/24 protected source pins; no checkout copy/staging/clone. The first V1.5.0 helper invocation then stopped once at:

`ContractError:V2_EDITORIAL_PROJECTION_MISMATCH:E6-CH-001::A`

Do not repeat that V1.5.0 helper invocation. By code order, the exception occurs in `build_contract_rows()` before the helper creates its output root/run directory, so no contract/report/receipt outputs from that failed invocation should exist.

## Snapshot used

`ChallengeEngineV01_STATELESS_AI_WORK_20261201_222244_079_8a6ac3d0.zip` — 71,054,977 bytes; SHA-256 `71eed957d3a78a4c4be7830bb9333e2bb01fc5f97966d8b04e0c263a30b246c3`. The operator supplied `Make_zip.ps1` output with ZIP reopen/entry rehash PASS. Local audit recomputed the archive hash and ZIP CRC. The snapshot is read-only input evidence; not extracted over a checkout.

## Exact CH001-A evidence

Binding output lists `visible_fields = [call_to_action]` and `suppressed_zero_window_fields = [title, subtitle]`. Its source ranges are HOOK `[0,0)`, GAME `[0,420)`, REVEAL `[420,420)`, CTA `[420,540)`. The envelope has non-empty CTA and empty title/subtitle/player_name/challenge_label/language values. `player_name` and `challenge_label` retain HOOK+GAME source windows, so they are not zero-window header/footer suppressions.

## Defects corrected

1. The old consumer computed suppressed fields as all `OMITTED_EMPTY` fields except `language`. This over-classified the two empty challenge-overlay fields. The new helper considers only `title`, `subtitle`, and `call_to_action`, and then only if every declared source frame range is zero-width.
2. The old visual hash accessed `probe.editorial_fields.fields`; inspection of the V1.4.2 V2 producer shows it emits `probe.editorial` field-set summaries and has no `editorial_fields` member. The corrected helper explicitly passes its validated, derived editorial field object into the projection hash.

## Regression results

- 19/19 focused tests PASS; Python compile PASS.
- Three new editorial regressions: CH001-A exact CTA/title/subtitle state; CH005 all three display fields suppressed; omitted but non-zero-window display field not misclassified.
- One schema regression: hash calculation works with the actual V2 producer shape and does not require the absent `editorial_fields` member.
- Actual 18-envelope snapshot integration: 18/18 expected visible/suppressed field sets match; A/B/C visual projections match 6/6; pure contract row builder emits 6 rows, 18 descriptors and 117 sample-frame descriptors.

The snapshot integration wrapper creates synthetic row/probe metadata only to exercise the consumer's deterministic row-builder path against the 18 actual envelope files and the actual binding manifest. It is not a fabricated live V2 manifest/report/receipt, not a target checkout run and not E6 acceptance.

## No-repeat and governance

V1.5.0 helper is closed as a failed version; V1.5.1 helper uses a new file name and output directory. V2 binding, G2, LSEQ and all Drill passes remain closed and are not repeated. The hotfix is no-media PREPARE_ONLY only. `E6_ACCEPTED=0/18`; Matrix V4 unfrozen; G3b incomplete; G4 blocked; G5 not authorized; release authority NONE.
