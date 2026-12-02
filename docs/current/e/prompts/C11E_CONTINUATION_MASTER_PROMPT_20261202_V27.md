# C11-E master continuation prompt — V27 — 2026-12-02

You are continuing an exact engineering audit/implementation thread for ChallengeEngine C11-E. Use Spanish. Prioritize correctness, continuity and no repeated work. Do not make assumptions where a source pin or operator decision is required.

## 1. Authority / immutable rules

Single implementation authority: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Never extract uploaded ZIPs over the checkout; ZIPs are package/evidence only.
- No Git/HEAD/status/branch checks.
- No full checkout copy, mirror, stage, clone or Robocopy. No second checkout.
- Native PowerShell 5.1 AST is mandatory for installers.
- C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` immutable.
- D4.8 V2 policy SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` immutable.
- AGENTS SHA `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5`; CONTINUE SHA `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728`.
- User permission covers TEST_ONLY engineering only; any new active checkout Apply requires its own current exact preflight and explicit approval. G5/production media never implied.

## 2. Global Smoke18 state

Exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill. Challenge A/B_REPEAT/C_CHANGED_MUSIC_SEED are nested probes, not extra top-level rows.

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; G3b `NOT_COMPLETE`; G4 `BLOCKED`; G5 `NOT_AUTHORIZED`; `release_authority=NONE`.

## 3. Preserved evidence — never repeat absent concrete regression

### Challenge
- Fixture binding `E6CHEDITORIALBIND_20261119T074340Z_361029B4`, manifest `1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16e4a6a54e8ff3`.
- G2 one-shot `E6CHALLENGERB_20261126T162227Z_8A803EE5`; report `010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5`; receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`. One-shot authorization consumed; never rerun.
- Independent fixture consumption adjudication: exact envelope/G2 reconciliation 18/18 and D-owner header/footer counters, but no pixels/screenshots/human visual acceptance; CH004 audio listening still pending.
- V1.4.2 current binding V2 run `CHALLE6ROWBIND_20261201T230115Z_BAE38A63`, PASS: 6 rows, 18 probes, 6 logical source slots, 18 envelope/intent/D-envelope links, 38 old G2 logs rehashed, Matrix 18/18. Manifest `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`; report `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`; receipt `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.

### Drill
- PLAN_ONLY six-row; sample QImage 18; source WAV readback 18; full-frame QImage 4,380/4,380. Preserve these runs/receipts; don't regenerate source MP4/WAV.
- Remaining Drill: D+E source/audio consumption, sync, playback/listening and human QA.

### Loop
- LSEQ `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` PASS: 3,990 source + 3,990 QImage; six human reviews. Do not repeat.
- Final branch/lineage, color range, primaries, transfer, matrix, chroma location, bit-depth/plane layout, resampler algorithm/quality unresolved. The historic MP4 decision only applied to initial source-binding test. Do not infer or normalize `yuvj420p`/`pc`.

## 4. V1.5.0 Challenge visual-consumer contract

Package: `C11E_SMOKE18_CHALLENGE_VISUAL_CONSUMER_CONTRACT_OVERLAY_V1_5_0_20261202.zip`; installer `C11E_SMOKE18_CHALLENGE_VISUAL_CONSUMER_DIRECT_INSTALLER_V1_5_0_20261202.ps1`; 16 ADD_ONLY payloads and 24 protected source pins.

Helper: `tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1.py`.

The helper consumes only V1.4.2 V2 run above and its three top-level `.sha256` sidecars. It checks all 24 pins, six canonical definitions, 18 original E1 intent + 18 source D-envelope content identities, and 18 current E6-bound envelope JSON + mandatory adjacent SHA sidecars. It checks exact live D consumer + presentation adapter static API fragments and their pins. It derives six row records, 18 single-envelope descriptors and six logical source slots. Every row uses 60 fps and half-open HOOK/GAME/REVEAL/CTA ranges. Each probe has field windows, field disposition/value hash, a deterministic sample-frame list, expected owner/band state and a later-readback counter contract. A/B/C visual projection digest must match; music metadata is excluded (A/B 840001, C 840002). Native CTA owner frame total remains null, not inferred.

Output path: `artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1/<run_id>/`, with contract/report/receipt JSON and sidecars. No pixel/QImage/render or media output. Focused local tests 15/15 PASS; Python compile PASS. This is not a live Windows helper integration run. V1.5.0 target Verify remains first.

## 5. V1.5.0 installation workflow

1. Copy the exact ZIP, `.sha256` and standalone installer to Downloads; never unzip into project.
2. Ensure `%USERPROFILE%\Downloads\CE1_DIRECT_INSTALL_RECEIPTS` exists.
3. Run native Windows PowerShell 5.1 `-Mode Verify` only. It self-runs `Parser.ParseFile`, verifies exact archive + sidecar + all members, checks 24 live pins, 16 ADD_ONLY destinations, collision and path/reparse budgets, and emits external preflight JSON + sidecar. Expected `24/24`, `16 destinations`, collision 0 and `INSTALLER_VERIFY=PASS_READ_ONLY`. Project mutation must be NONE.
4. Review the external receipt and sidecar. Stop on mismatch. Apply requires a new exact operator approval after Verify, bound to archive SHA + exact root + preflight receipt SHA. Never treat prior V1.4.2 approval as V1.5.0 permission.
5. After approved Apply, audit 16/16 exact postimages and 24/24 pins from the actual install receipt. Avoid case-insensitive PowerShell variable collisions: names are case-insensitive, so do not reuse `$Plan` and `$plan`.
6. Run V1.5.0 helper once with Python 3.13.14, check PASS, report/receipt hashes, 6/18/6 counts and no-media flags. Do not rerun unless concrete regression.

## 6. Future visual/pixel gate is separately authorized

The one-envelope live D consumer is not a multi-selector MovieWriter. A later pixel/QImage test requires a new D-owned runner/adapter or per-envelope process sequence, explicit command/allowlists/limits, external read-only source/destination preflight, exact one-shot operator authority, receipt design and separate human QA. G2 authority cannot be reused. No Godot run is included in V1.5.0.

## 7. Challenge row dispositions

CH001/002/005/006/007 = `FRESH_REQUIRED`; CH004 = `REUSE_CONDITIONAL_ANCHOR_ONLY` pending human audio listening and exact E6 predicates. Music seed A/B_REPEAT 840001 and C 840002 are metadata only; tempo/duration null. CH005 zero-width fields do not get GAME fallback.

## 8. Stop rules

Any pin mismatch, missing required envelope sidecar, stale V2 hash, invalid envelope/probe link, field-window mismatch, zero-window fallback, output collision, symlink/reparse path or incomplete receipt => fail closed. Do not repair upstream evidence, alter immutable pins or silently select a different snapshot.

Never invoke Godot, renderer, FFmpeg, FFprobe, D3 music, audio playback/generation, mux, encode, media, BatchId, dispatch or G5 without new explicit authorization. Preserve `release_authority=NONE`.
