# CHVIS151 V1.5.1 iteration compliance record — 2026-12-02

## Scope

Surgical helper hotfix for the V1.5.0 `V2_EDITORIAL_PROJECTION_MISMATCH:E6-CH-001::A` failure. No change to source envelope content, binding V2, G2 outputs, Matrix V4, D consumer source, C11-C, D4.8, media or family source inputs.

## Defects and fixes

- Zero-window projection previously treated any empty/omitted field as suppressed. Now only `title`, `subtitle`, and `call_to_action` may be counted, and only when every declared range is zero-width. Empty overlay fields `player_name`/`challenge_label` are excluded from header/footer suppression sets.
- Visual hash previously accessed a V2 probe property that V2 does not emit. It now hashes the derived and validated editorial fields explicitly passed from `_derive_probe()`.
- New output root ends in `prepare_only_v1_0_1`; failed V1.5.0 output path is not reused.

## Tests

- Python 3.13.5 compile PASS.
- Focused suite 19/19 PASS.
- Snapshot actual-envelope integration 18/18 projections matched; triplets 6/6; pure builder produced six rows, 18 descriptors and 117 sample frames.
- Native PowerShell 5.1 AST/live Verify are not executed in this build environment. The bundled installer has a PS 5.1 self-parse and target Verify step.

## Install controls

- ADD_ONLY, 16 unique new destinations, 24 existing source pins.
- Direct active-checkout profile; no checkout clone, full copy, stage, Robocopy or manual extraction.
- Native PS 5.1 Verify first; it writes only an external preflight receipt and sidecar. Apply requires that exact receipt, exact active root and exact approval token.
- After Apply independently rehash 16 postimages and 24 pins before running helper.

## Execution limits

PREPARE_ONLY JSON evidence only. No Godot, QImage, renderer, viewport pixels, pixel hash, FFmpeg/FFprobe, audio, mux, encode, media, BatchId or dispatch. The consumed G2 one-shot authorization is not reused. Global E6/G3b/G4/G5/release state unchanged.
