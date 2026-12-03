# C11-E Smoke18 status delta — V7 — 2026-12-02

## Added in this delta

- V1.7.1 direct install and postimage audit were PASS: 18/18 ADD_ONLY results, 18/18 postimages, 24/24 protected pins, no copy/staging/clone.
- V1.7.1 unit tests were 31/31 PASS.
- V1.7.1 PREPARE_ONLY helper exited 2 due a defect in the helper itself: pin tuples `(path, bytes, SHA)` were passed to `verify_file(root, path, SHA, bytes)` with `bytes` and `SHA` swapped. The first thrown error was `SOURCE_BYTES_MISMATCH` on D1.1, showing the actual size 2260 followed by the SHA string where the expected byte count should have been. This is not a D1.1 source-drift finding.
- Failure occurred before the internal marker and route plan/report/receipt were created. V1.7.1 external helper guard is consumed and must not be reused.
- Latest snapshot's 16 route-specific files all match their declared size and SHA-256. D1.1 remains unchanged at 2260 bytes / `7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`.
- V1.7.2 centralizes tuple conversion for route and execution pin groups and for the post-write source rehash; adds two regression tests. Build suite 33/33 PASS; active-checkout execution remains pending.

## Not changed

No source documents, canonical definitions, renderer, consumer, generator, E4A route, policy semantics, layout geometry or protected pins are changed. All UNKNOWN fields remain UNKNOWN. V1.7.2 remains static PREPARE_ONLY; no Godot, pixels, audio, media, mux, encode, FFmpeg/FFprobe or dispatch.

## State

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.


## V1.7.2 actual active-checkout outcome

- Verify PASS_READ_ONLY: 24/24 protected pins, 18/18 destinations absent.
- Apply PASS_ADD_ONLY: 18 additions; 18/18 postimages and 24/24 pins rehashed; no clone/stage/copy.
- Unit suite 33/33 PASS; helper exit 0. Both V1.7.2 one-shot guards are consumed.
- Runner failed at post-helper path assertion: helper wrote below `...prepare_only_v1` although the runner expected `...prepare_only_v2`.
- Read-only recovery audit PASS: run `CHVISROUTEPREP2_20261202T222146Z_319A6F35`, SHA `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`, sidecar `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`; 3/3 plan/report/receipt and sidecars/links, sources 16/16, future consumers 18, samples 117. No helper/test rerun and no checkout mutation by recovery audit.

## V1.7.3 prepared correction (preflight blocked)

New helper/test/policy paths only. `OUTPUT_REL` is V2, marker V2 under same root, unique run prefix `CHVISROUTEPREP3_`, and 36 tests including three path regressions. New runner verifies the recovery receipt and preserves the historical V1 marker. No existing file is replaced.

## State unchanged

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. No runtime, pixels, audio, media, encode, mux or dispatch.


## V1.7.3 direct Verify result and V1.7.4 correction

V1.7.3 runner AST and external package checks passed: ZIP/installer sidecars, 19/19 members, 18 payloads and 24 manifest pins. Direct installer Verify exited 1 on one `ADD_ONLY_COLLISION` at `docs/current/e/smoke18/20261202/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261202_V2.md`. Read-only destination scan: 17 absent, 0 exact and 1 different-content collision; protected pins 24/24; archive members 19/19; checkout mutation NONE. Existing V2 preimage 3,583 bytes / `7a0ea16c9e2e266bfee8ee6159a670a5794f8e45b6331f355450b8043ec0982d`; V1.7.3 payload 8,321 bytes / `07fb69074c876103acbd4a64e3fb374d41048f21fb05cdb457a58b947f60f0a0`. The runner stopped before Apply; tests/helper were not run and V1.7.3 one-shot guards were not created.

Scan run `CHVIS173DESTSCAN_20261203T035809Z_4A85BD5F`; JSON SHA `723682c55cf08f6e8e84ab4e252be77bffce70a75d6a93a5b445fba3958edeb6`; sidecar file SHA `2f0761a3ea4516c9565ece8ef7acca8979325f0415ea4c1b42f0500e35fbf27a`. V1.7.4 preserves the V2 preimage and reissues the new design content at a V3 destination; all other 17 destination names are retained. The V1.7.4 direct Verify remains mandatory and must independently see 18 absent/addable destinations and 24 exact pins.


## V1.8.0 — next Challenge evidence contract

The V1.7.4 PASS closes static route reconciliation only. V1.8.0 prepares the next Challenge validation schema: 6 rows, 18 envelopes, 117 sample frames, 234 intended pre/post image captures, source/layout/music/editorial registers, without execution. It does not close Challenge visual pixel review, music, layout qualification, E6 acceptance or Smoke18.

Challenge layout: 540×960 logical regions known; 720×1280 delivery transform pending; 1080×1920 master transform unverified. Safe area, CTA, font policy and asset fit unknown. Editorial: title/subtitle HOOK, CTA FOOTER/CTA, player_name/challenge_label blocked/not drawn, language metadata-only; zero-window values remain suppressed. Music: A/B seed840001, C seed840002 metadata only; BPM and music duration null, D3 not invoked.

The next user-visible gate is V1.8.0 native PS5.1/package/preflight/ADD_ONLY/43-test/one-shot helper audit. A future visual runtime route and D3 music generation require separate exact one-shot authorities. Existing CH004 human listening does not imply E6 acceptance; five other Challenge rows remain fresh-required. No Loop or Drill state changes.
