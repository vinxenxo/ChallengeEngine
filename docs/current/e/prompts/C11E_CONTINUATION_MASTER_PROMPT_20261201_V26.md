# C11-E Continuation Master Prompt — V26 — 2026-12-01

## Sole project authority and operating constraints

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Do not create another checkout, clone, mirror, full checkout copy, staging directory or Robocopy run. Installers operate directly against this single checkout; Verify is read-only, Apply is exact ADD_ONLY. Never extract ZIPs over the checkout. No Git/HEAD/status/branch checks. Operator-managed commits. PowerShell 5.1 AST required. Project pins are SHA-256 enforced; C11-C and D4.8 V2 remain immutable.

## Smoke18 target

Exactly 18 top-level audiovisual rows: six Challenge, six Visual Loop, six Visual Drill. Challenge A/B_REPEAT/C are nested probes (18 total) within six Challenge rows. Target outcome requires family editorial fixture, layout/typography, family music, full-duration visual, audio/video sync, QA and per-row receipts.

Governance: `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. General continuation approval applies to TEST_ONLY engineering, not G5 or production media.

## Completed evidence — immutable/no-repeat list

### Challenge

- Binding run `E6CHEDITORIALBIND_20261119T074340Z_361029B4`: manifest `1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16a4e6a54e8ff3`; receipt `ef0e2b7b6c3efdbb6a715730b783da79c0c13f5ca9df34e00e2ce6cbfcbc6b83`.
- G2 run `E6CHALLENGERB_20261126T162227Z_8A803EE5`: report `010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5`; receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`; 18/18 nested probes, one-shot consumed. Do not repeat.
- Fixture consumption adjudication: 18/18 bound envelope hashes and 18/18 D-owner frame counters. No viewport pixel hash/human review. CH004 listening remains pending.

### Drill

- PLAN_ONLY `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`, receipt `6d00285750ed98787a1268899ecb7fe25cab2026801973194e716fcf0a46152`.
- 18 sampled QImages `DRILLE6VISUALTEST_20261201T195905Z_AB887645`, receipt `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`.
- 18 existing WAV readback `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463`, receipt `9c035c98807b29b04649c530f5941a331b40bfae9385b1cbd476ab8843678b16`; six A/B same-source pairs; six C changed variants.
- Full-frame visual `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`, report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`, receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`, 4,380/4,380 QImages; 30 components and 11 pins pre/post. Silent/in-memory. Do not repeat.
- No media written; do not regenerate six native MP4s or 18 WAVs. D+E consumption/sync/listening QA remain open.

### Visual Loop

LSEQ full-timebase run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`, report `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`, receipt `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`. PASS_TEST_ONLY; do not repeat.

## V1.4.2 — Challenge row-level current-binding PREPARE_ONLY

New D-owned helper: `tools/c11d/d9/c11e_e6_challenge_six_row_binding_prepare_only_v1.py` (failed and superseded by V2).

It consumes only existing 19-Nov binding, existing 26-Nov G2 evidence, six Challenge definitions, 18 Matrix row identities and static authority pins. It reconciles six Challenge rows, three nested probes each, six logical visual-source slots, 54 source content files and 38 runtime logs. It stores Matrix historical static E1/D hashes separately from current binding E1/D input hashes; current E6-bound envelope + embedded intent hash must match G2 runtime. It does not generate E1/E2 outputs, D envelopes, capture plans, Godot commands, MovieWriter args, audio, media, BatchId or dispatch. Outputs are JSON manifest/report/receipt + SHA sidecars.

Sidecar rule: upstream binding manifest/receipt and G2 report/receipt sidecars are required. For each of 54 nested source content files, an adjacent sidecar is checked if present; absence is recorded, never synthesized; a present mismatch blocks. All 54 source content SHA hashes are mandatory. All upstream records and 38 G2 logs are rehashed after output writing.

Expected status: `PASS_SIX_CHALLENGE_ROWS_18_CURRENT_BINDINGS_RECONCILED_PREPARE_ONLY_TEST_ONLY`. This does not prove pixels, human visual review, music, sync, final media or E6 acceptance.

## Loop operator decisions remain mandatory

Provisional `HISTORICAL_MP4_FOR_ALL_SIX_ROWS` applies only to first source-binding test, not final Matrix/E6 source freeze. Final source branch/lineage, range, primaries, transfer, matrix coefficients, chroma location, bit depth/plane/stride and resampler settings are null in the included template. Do not infer from `yuvj420p`, decoded `yuv420p` or `pc`; do not silently normalize; do not use LSEQ as fallback.

## Next order

1. Verify/Apply V1.4.2 directly on the single checkout, then run its helper once.
2. Build the D-owned six-selector Challenge pixel consumer contract/no-media tests. CH004 human audio listening remains pending; five rows remain fresh-required.
3. Complete the Loop decision values and live source-binding preflight before full-duration D consumer work.
4. Build Drill D+E audio consumption/sync/listening using existing sources.
5. Reconcile all 18 row predicates, G3b, Matrix V4 review and G4 contract. Only later consider G5 separately.

No repeats of G0/G1/LSEQ/G2/E4C/G3/completed Drill tests. No production media/renderer/dispatch, FFmpeg/FFprobe, audio playback/generation, mux, encode, BatchId or G5 authorization under this package.

## V1.4.1 Matrix pin correction

V1.4.0 direct Verify stopped read-only on a package-manifest SHA typo for Matrix V4. Exact active/snapshot file SHA is `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7` (151,984 bytes); the user's semantic readback is PASS for 18/18 row identities and root `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`, with `matrix_frozen=false`. V1.4.1 corrects that manifest pin and the two companion JSON references; do not use V1.4.0. No project files were written by the failed Verify. First run the V1.4.2 native PowerShell 5.1 Verify on the single active checkout; Apply only if it passes its live 9-pin and 16-destination preflight and receives the exact archive/receipt-bound approval.


## V1.4.2 corrective state — 2026-12-01

V1.4.1 installed directly: 16/16 ADD_ONLY files; active postimage audit 16/16 PASS; protected pins 9/9 PASS; no staging/copy. Its helper was run once and failed before writing outputs with `BINDING_SOURCE_COMPONENT_COUNTS_INVALID:files=108:optional_sidecars_absent=0`. Root cause: it counted 54 mandatory source files plus 54 present optional sidecars together. The V1.4.2 package adds a new helper path `tools/c11d/d9/c11e_e6_challenge_six_row_binding_prepare_only_v2.py` and tests, no overwrite. New predicate requires 54 content PASS records separately from 54 optional sidecar records whose state is PASS or OPTIONAL_ABSENT_NOT_SYNTHESIZED. Present mismatches fail; no sidecars are synthesized. First V1.4.2 live Verify (9 pins / 16 destinations), then explicit direct Apply; only afterward run the new helper once with `PYTHONDONTWRITEBYTECODE=1`. Do not rerun V1.4.1 helper, G2, LSEQ or completed Drill evidence. All media/Godot/FFmpeg/FFprobe/audio/mux/encode/BatchId/dispatch remain prohibited; G4 blocked, G5 not authorized, release authority NONE.
