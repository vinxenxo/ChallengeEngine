# C11-E Smoke18 Challenge visual-consumer contract overlay V1.5.2 — 2026-12-02

This is a surgical ADD_ONLY correction for the V1.5.1 Challenge visual-consumer `PREPARE_ONLY` helper. V1.5.1 had already corrected the two V1.5.0 defects: zero-window classification of empty overlay-only fields, and use of a V2 producer property that does not exist. Its one live helper invocation then stopped on a separate lineage-accounting defect: 36 source-content records and 36 successful sidecar-validation records were both counted as content, producing 72.

V1.5.2 creates a new helper and new output root. It distinguishes 36 source-content files from their 36 sidecar checks, requires unique content path/SHA identities and a one-to-one sidecar-to-content SHA link, and retains/rechecks all 72 check records. It does not modify source envelopes, source intents, binding manifest, G2 logs, Matrix, canonical Challenge definitions, D consumer, C11-C or D4.8.

## Package contents

- New D-owned helper: `tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2.py`.
- Versioned tests: `tests/c11d/d9/test_c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2.py` (23 tests total).
- Updated Authority V255, Roadmap V173, Phase Ledger V64, Doc Index V186, Gap Matrix V10, Challenge visual-consumer contract V3, sample descriptor schema V3 and prompts V29/V261.
- Root-cause/regression audit, iteration compliance record, direct install contract, standalone installer and `OVERLAY_MANIFEST.json`.

## Build-time evidence

Python compile PASS; 23/23 focused tests PASS. Synthetic lineage regression verifies 72 records = 36 source files + 36 sidecar checks; optional absent sidecars remain explicit; duplicate paths and mismatched sidecar-content links fail closed. V1.5.1 snapshot envelope/projection evidence (18/18, A/B/C 6/6 and pure builder 6/18/117) is inherited, not repeated. Build-time tests are not a live target execution.

## Required operator flow

1. Copy the ZIP, matching `.sha256`, and standalone installer to `Downloads`. Do not extract the ZIP.
2. Run the standalone installer in native Windows PowerShell 5.1 with `-Mode Verify` first. It verifies exact ZIP/sidecar/manifest member identities, 24 source pins, 16 unique ADD_ONLY destinations, parent/reparse/path/collision controls, and writes only an external preflight receipt/sidecar.
3. Review the exact preflight receipt and sidecar. Apply is not implied by Verify. Use direct `-Mode Apply` only with the exact archive SHA, exact active root, exact preflight receipt SHA and approval token.
4. Independently audit plan/receipt/preflight linkage, all 16 postimages and 24 protected pins.
5. Run the new V1.5.2 helper once with target Python 3.13.14. Do not rerun V1.5.0 or V1.5.1 helpers, the V2 binding run, G2, LSEQ or Drill.

The installer is direct-active ADD_ONLY only. No staging, checkout copy/clone, mirror, Robocopy or manual ZIP extraction. Maximum path budget 220 characters. Receipt directory must remain external to the checkout.

## Helper command after successful install audit

`python tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2.py --project-root C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

Expected scope: six Challenge rows, 18 A/B_REPEAT/C_CHANGED_MUSIC_SEED probe descriptors, six logical visual-source slots, deterministic sample descriptors and separate lineage counts (36 content / 36 sidecar checks / 72 total records). JSON contract/report/receipt and sidecars only.

## No-media and release boundary

No Godot, QImage, viewport capture, pixel hash, renderer, FFmpeg, FFprobe, audio, mux, encode, media files, BatchId, dispatch, G4/G5 or release authority. This helper is a plan/consumer contract and sample schedule; it is not visual pixel acceptance, audio QA, A/V sync or E6 acceptance.

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
