# C11-E Smoke18 Challenge Visual Runtime Route Overlay V1.7.1 — 2026-12-02

## Purpose

This direct ADD_ONLY overlay installs one static Challenge visual-runtime route reconciliation helper, its 31 focused tests, a DRAFT policy proposal and current continuity documentation. It follows V1.6.0 geometry PREPARE_ONLY PASS and does not install or run a renderer.

## Evidence already closed (do not repeat)

- V1.5.2 Challenge consumer contract PREPARE_ONLY PASS: 6 rows, 18 probes, six slots, 117 sample points.
- V1.6.0 geometry PREPARE_ONLY PASS: 32/32 tests, 27/27 source checks, logical 540×960 reconciled; 1080×1920 transform not runtime verified.
- CH004 human audio review PASS.
- Drill A/C source human review PASS 6/6; B_REPEAT hash-identical to A and not relistened.
- G2 one-shot consumed, LSEQ and all prior Drill source/readback/visual checks closed. Do not repeat.

## Package contents

- `tools/c11d/d9/c11e_e6_challenge_visual_runtime_route_prepare_only_v1.py`
- `tests/c11d/d9/test_c11e_e6_challenge_visual_runtime_route_prepare_only_v1.py`
- `definitions/c11e/test_only/C11E_E6_CHALLENGE_VISUAL_RUNTIME_ROUTE_POLICY_PROPOSAL_V1.json`
- Current Authority V258, Roadmap V176, Ledger V67, Document Index V189, Gap Matrix V13, Status Delta V4, route design, field reconciliation, Drill audio disposition, Master Prompt V32, Next Window Prompt V264, and source copies D1.1/D1.5/D1.7.

## V1.7.0 collision resolution

The first V1.7.0 Verify stopped correctly on the already-installed V1.6.0 Roadmap V175 destination. It wrote only an external preflight receipt and did not mutate the checkout. This V1.7.1 package does not overwrite that file: all eight shared documentation destinations have fresh monotonic versions (Roadmap V176, Authority V258, Ledger V67, Gap Matrix V13, Status Delta V4, Drill disposition V4, Master Prompt V32, Next Window Prompt V264), while the Document Index advances to V189.

## Install workflow

1. Copy the ZIP, sidecar and this package's direct installer to `Downloads`. Do not unzip or extract over the checkout.
2. Run installer `-Mode Verify` first. Verify is read-only on the checkout and writes only the external preflight receipt + sidecar under `CE1_DIRECT_INSTALL_RECEIPTS`.
3. Only after Verify passes, run `-Mode Apply` with the exact returned preflight receipt, sidecar hash and approval token. It adds 18 new files directly to the single active checkout. It does not create a clone, stage or full checkout copy.
4. Audit the external plan/receipt/preflight links, 18 exact postimages and 24 protected pins once. Do not repeat Apply.
5. Run helper `c11e_e6_challenge_visual_runtime_route_prepare_only_v1.py --project-root <active-root>` once, after audit PASS. It writes a one-shot marker and plan/report/receipt under `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v1`.

## Expected helper disposition

`PASS_STATIC_ROUTE_GAP_RECONCILED_EXECUTION_HELD` means the D1 mapping, D renderer gaps, current consumer/generator/adapter sources, and MovieWriter argv scan were statically reconciled. It does **not** mean pixels were captured or that runtime is ready. `runtime_route=BLOCKED_NOT_EXECUTABLE` is the intended safe result until geometry/windows and a visual-only six-selector executor have exact approval.

Expected cardinality: six selectors, 18 nested probes, 18 future sequential consumer instances (one envelope per process, concurrency one), 117 sample points. Godot/QImage/renderer/pixels/FFmpeg/FFprobe/audio/mux/encode/media/dispatch all remain zero.

## Key technical findings

- D renderer checkpoint evidence: 14/14 review-chain parity, visual payload consumption 0/14, approved Challenge universal-field windows 0/5, zero evaluated windows.
- The E4A pixel runner and pinned E4A policy are CHALLENGE_004-only. Do not generalize or change them.
- `validate_only` calls the audio-export hook in disabled mode and exits before frame processing; it is not a pixel path. Non-validate `GeneradorMaestro` has audio/export behavior and is not safe as an unguarded visual-only path.
- D9 scan has three `--write-movie` references in forbidden/reference contexts and zero actual argv invocation candidates.
- Keep D9.9 fields distinct from `hook/reveal/cta`. `player_name` and `challenge_label` stay not-drawn until geometry is approved; `language` is metadata only.
- Logical 540×960, delivery 720×1280 and master 1080×1920 remain distinct transforms. Safe areas, CTA geometry, typography and asset fit remain unknown.

## Governance

TEST_ONLY engineering only. No Godot pixel runtime, D3 generation, FFmpeg, FFprobe, mux, encode, generated media, BatchId, dispatch, G4, G5, production or release authority. C11-C freeze manifest and D4.8 V2 are immutable. Global state remains `E6_ACCEPTED=0/18`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`.
