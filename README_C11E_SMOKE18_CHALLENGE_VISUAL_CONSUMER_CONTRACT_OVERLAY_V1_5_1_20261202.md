# C11-E Smoke18 Challenge visual-consumer contract overlay V1.5.1 — 2026-12-02

This is a surgical ADD_ONLY hotfix for the V1.5.0 visual-consumer PREPARE_ONLY helper. It corrects (1) the zero-window field classification that incorrectly included empty `player_name`/`challenge_label` values, and (2) a hash-function reference to `probe.editorial_fields.fields`, which is not part of the actual V2 producer schema.

## Package contents

- New D-owned helper: `tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_1.py`.
- Focused regression tests (19 total).
- Updated Authority V254, Roadmap V172, Phase Ledger V63, Doc Index V185, Gap Matrix V9, Challenge contract V2, prompts V28/V260, root-cause report, iteration compliance record and install contract.
- Standalone direct installer and `OVERLAY_MANIFEST.json`.

## Evidence at build time

Python compile PASS; 19/19 tests PASS; actual snapshot binding/envelope projection check 18/18; six A/B/C projection matches; six row contracts / 18 probes / 117 sample-frame descriptors from the pure row builder. This is build-time snapshot/test evidence, not target live execution or pixel acceptance.

## Required operator flow

1. Copy the ZIP, matching `.sha256`, and standalone installer to `Downloads`. Do not extract the ZIP.
2. Run the bundled installer in native Windows PowerShell 5.1 with `-Mode Verify` first. It verifies exact ZIP member/sidecar identities, 24 source pins, 16 unique ADD_ONLY destinations, parent/reparse/path/collision controls, and writes only an external preflight receipt/sidecar.
3. Review the exact preflight receipt and sidecar. Apply is not implied by Verify. When authorized, invoke `-Mode Apply` with the exact archive SHA, exact active root, exact preflight receipt SHA and approval token.
4. Independently audit plan/receipt/preflight linkage, all 16 postimages and 24 pins.
5. Run the new V1.5.1 helper once with target Python 3.13.14. Do not rerun the failed V1.5.0 helper or the completed V2/G2/LSEQ/Drill gates.

The installer is direct-active ADD_ONLY only. No staging, checkout copy/clone, mirror, Robocopy or manual ZIP extraction. Maximum path budget 220 characters. Receipt directory must remain external to the checkout.

## Helper command after a successful install audit

`python tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_1.py --project-root C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

The helper writes contract/report/receipt JSON and sidecars only to the distinct `...prepare_only_v1_0_1/<run_id>/` evidence subtree. It does not launch Godot, compose QImages, decode video, generate pixels/media/audio, mux, encode, dispatch or consume a BatchId.

`E6_ACCEPTED=0/18`; Matrix V4 unfrozen; G3b incomplete; G4 blocked; G5 not authorized; `release_authority=NONE`.
