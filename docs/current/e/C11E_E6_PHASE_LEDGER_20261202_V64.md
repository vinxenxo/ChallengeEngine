# C11-E E6 Phase Ledger — V64 — 2026-12-02

## Global

- Smoke18: exactly 18 top-level rows = six Challenge + six Visual Loop + six Visual Drill.
- `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; G3b `NOT_COMPLETE`; G4 `BLOCKED`; G5 `NOT_AUTHORIZED`; `release_authority=NONE`.
- C11-C freeze and D4.8 V2 remain immutable; no Git/HEAD/status/branch checks; no clone/stage/checkout copy.
- Latest read-only snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261201_222244_079_8a6ac3d0.zip`; 71,054,977 bytes; SHA `71eed957d3a78a4c4be7830bb9333e2bb01fc5f97966d8b04e0c263a30b246c3`.

## Challenge evidence — no-repeat register

| Evidence | Run / identity | Status |
|---|---|---|
| E6 fixture binding | `E6CHEDITORIALBIND_20261119T074340Z_361029B4`; manifest `1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16e4a6a54e8ff3` | PASS_PREPARE_ONLY |
| G2 runtime | `E6CHALLENGERB_20261126T162227Z_8A803EE5`; receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94` | PASS_TEST_ONLY; one-shot auth consumed; never rerun |
| Fixture consumption adjudication | `CHALLENGE_E6_FIXTURE_CONSUMPTION_ADJUDICATION_20261201.json` | 18/18 envelope/readback reconciliations; no pixels or human visual pass |
| Six-row binding V2 | `CHALLE6ROWBIND_20261201T230115Z_BAE38A63` | PASS; six rows, 18 probes, six slots, 38 prior logs rehashed, Matrix identities 18/18 |

V2 hashes: manifest `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`; report `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`; receipt `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.

## V1.5.0 installation and failed helper — recorded once

- Installer archive SHA `6ba5c32ecbeedf73eb86e0f17e85b931e0b6b9458bfa8bb46b3762943bf0372d`.
- Apply: 16 added, zero idempotent, direct active checkout only.
- Independent install audit: plan/receipt/preflight linkage PASS; 16/16 ADD_ONLY journal results; 16/16 postimages rehashed; 24/24 protected pins rehashed; copy/staging/clone FALSE.
- Installation receipt SHA `b9361aa7bdf71820a706471ef5597f712250f8cbc1abe4a25b1a49961bb57a08`; sidecar SHA `53f36ec8c9988d0bbf899c8ec5b9bb7bd29506f4f60ebcc7e92930f25737d5c2`.
- V1.5.0 helper hash `7b794a6d2d0a76238b9ecacea301c1147b0e879f39eebebee4653fa3c11c78a4`; one invocation; BLOCKED at `V2_EDITORIAL_PROJECTION_MISMATCH:E6-CH-001::A`. Do not repeat.

## Root cause and V1.5.1 correction

The actual V2 producer schema stores `probe.editorial.visible_fields` and `probe.editorial.suppressed_zero_window_fields`; it does not store `probe.editorial_fields.fields`. V1.5.0 also computed suppressed fields as every `OMITTED_EMPTY` value except language, incorrectly including `player_name` and `challenge_label` even though they are not header/footer zero-window fields.

CH001-A envelope source projection is `visible_fields={call_to_action}` and `suppressed_zero_window_fields={title, subtitle}`. `player_name` and `challenge_label` are empty but retain HOOK/GAME source windows; they are not zero-window suppressed display fields.

V1.5.1 uses only `title`, `subtitle`, and `call_to_action` in the zero-window suppression set and requires every declared source range for a suppressed field to be zero-width. `visual_projection_hash()` now accepts the validated editorial fields explicitly from `_derive_probe()`; no access to the absent V2 probe member remains. A separate versioned output subtree prevents collision with the V1.5.0 failed attempt.

Build-time regression evidence:

- Python 3.13.5 compile PASS.
- Unit tests 19/19 PASS.
- Snapshot actual envelopes: 18/18 visible/suppressed projection matches.
- A/B/C visual projection equality: 6/6 selectors.
- Pure contract-row builder: six rows, 18 descriptors, 117 sample-frame descriptors.
- This check is snapshot-based, not a live Windows helper execution. No G2 rerun or media process.

## V1.5.1 install/execute boundary — historical, completed

Helper: `tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_1.py`; output root: `artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_1/`. The V1.5.1 overlay was directly installed ADD_ONLY (16 additions); independent receipt audit confirmed plan/receipt/preflight linkage, 16/16 live postimages and 24/24 pins, with no copy/staging/clone. Its helper was run once and stopped before output creation at `SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:72`. Do not rerun. V1.5.2 is the current successor for this step.

## Remaining Challenge predicates

CH001/002/005/006/007 remain `FRESH_REQUIRED`; CH004 remains `REUSE_CONDITIONAL_ANCHOR_ONLY`, human audio listening pending. No Challenge audio/music/pixels/media have been produced. G2 is closed and consumed; do not repeat.

## Visual Loop

LSEQ `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` remains PASS_TEST_ONLY: report `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`; receipt `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`. Final branch/lineage and all colorimetry/resampler decisions remain open; do not repeat LSEQ or infer `yuvj420p`/`pc` semantics.

## Visual Drill

Preserve PLAN_ONLY `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`; sample `DRILLE6VISUALTEST_20261201T195905Z_AB887645`; WAV source audit `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463`; full-frame visual `DRILLE6FULLFRAME_20261201T213314Z_349D64B4` (4,380/4,380 QImages; report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`; receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`). Do not repeat; next is A/V sync/listening/human QA against existing MP4/WAV assets.

## V1.5.1 helper result and V1.5.2 correction

V1.5.1 install and independent receipt audit passed: 16/16 postimages and 24/24 pins. Its helper was run once and stopped before output creation at `SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:72`. The 72 records consist of 36 source-content files plus 36 PASS sidecar checks; no duplicate source or bad SHA was established. V1.5.2 helper v1_0_2 classifies the two record types separately, validates 36 unique content path/SHA identities and 36 one-to-one sidecar links, and retains/rechecks all 72. Build checks: 23/23 tests PASS, Python compile PASS. No previous helper or closed gate is rerun.

## Next order

1. V1.5.2 native PowerShell 5.1 Verify only; review external preflight receipt/sidecar, 24 pins and 16 new destinations.
2. After exact preflight binding and direct ADD_ONLY Apply, audit plan/receipt linkage, all 16 postimages and 24 pins.
3. Run the new V1.5.2 helper once under target Python 3.13.14; inspect 36 content + 36 sidecar checks (72 total), contract/report/receipt hashes and six-row/18-probe counts.
4. Later pixel consumer readback is a distinct authorization; do not reuse G2.
5. Close remaining Challenge/Loop/Drill predicates, then G3b/Matrix freeze, G4, separate G5.
