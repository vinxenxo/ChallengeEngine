# C11-D → C11-E Smoke18 full-family roadmap — V176 — 2026-12-02

## Objective and governance

Close Smoke18 as exactly 18 audiovisual top-level rows: six Challenge, six Visual Loop and six Visual Drill. CLI-first remains mandatory; replacement GUI is deferred until Smoke18, Matrix101, E8 acceptance/freeze and separately approved cutover.

Global state: `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## Newly closed evidence

### Challenge

- V1.5.2 six-selector consumer contract: `PASS_PREPARE_ONLY`, run `CHALLESIXVISCONTRACT_20261202T102621Z_3C23022A`. Six rows, 18 probes, six source slots, 117 frame samples, 6/6 A/B/C projections, 36 content files + 36 sidecars = 72 checks, 24/24 pins. No pixels or media.
- V1.6.0 pixel/layout geometry helper: `PASS_PREPARE_ONLY_GEOMETRY_RECONCILED_NOT_RENDERED_TEST_ONLY`, run `CHPIXELLAYOUTPREP_20261202T202922Z_F4CC4FF1`. 32/32 unit tests; six rows, 18 probes, six slots, 117 samples; 18 envelopes + 18 sidecars; lineage 36; canonical configs 6/6; protected pins 24/24; additional layout dependencies 3/3; 27/27 layout sources. Logical 540×960 reconciled; 1080×1920 transform not runtime-verified. Policy remains draft.
- CH004 E4A7 historical A/B/C human audio listening: operator PASS 2026-12-02. A/B byte-identical; C distinct. Listening only, not E6 acceptance.

### Drill

- Existing A/C source audio human listening: operator PASS for all six rows (12 unique variants); B_REPEAT skipped because identical to A. Existing 30/30 source rehash and 18-WAV readback were not repeated.
- Preserve prior PLAN_ONLY, 18 sampled QImages and 4,380 full-frame QImage composition PASS. Do not repeat.
- Final D+E composed A/V, sync, final playback and visual QA remain open; source listening is not final A/V acceptance.

## Challenge — latest static route reconciliation

The next implementation unit is a separate D-owned visual runtime successor, but the live route is not yet executable. The installed V1.6.0 geometry plan is only a logical PREPARE_ONLY result.

- D1.1: nine mapping rows; selected six video/presentation/assets are recovered, but native timing and logical geometry remain UNKNOWN. D1.7: nine unique mappings; selected six inherit `instagram_reels_v1` at 540×960 with 720×1280 delivery, while timing, geometry, copy, typography, safe areas, CTA geometry and asset-fit remain UNKNOWN.
- D1.5 defines logical regions Header (0,0,540,144), Body (0,144,540,672) and Footer (0,816,540,144). It does not supply safe-area insets, CTA geometry, typography constraints or asset crop/fit rules. Delivery 720×1280 is a post-capture transform; 1080×1920 master is a separate, unverified transform.
- D renderer checkpoints establish 14/14 canonical-to-review-chain parity but 0/14 visual payload consumption; five Challenge universal D9.9 fields have 0/5 approved visibility windows and zero evaluated windows. `title`, `subtitle`, `call_to_action`, `player_name`, `challenge_label` are not aliases for phase keys `hook`, `reveal`, `cta`.
- `player_name` and `challenge_label` remain blocked from drawing until geometry is explicitly approved. `language` remains metadata only.
- The current `C11EChallengeLiveEditorialConsumer.gd` is identity/timebase-aware but hard-pins an E4A policy scoped to CHALLENGE_004 only. Its adapter allows title/subtitle/CTA only; it rejects the other visual fields.
- The legacy E4A pixel runner exists only for CH004. It is not a six-selector executor. G2's 18-probe runtime readback one-shot is already consumed and is not pixel capture.
- `GeneradorMaestro.gd` `validate_only` calls the audio export hook in its disabled mode and then exits before frame processing; it is not a pixel capture path. The non-validate route contains audio/export behavior and must not be used as an unguarded visual-only path.
- D9 static scan: three source files contain `--write-movie` only in prohibited-token/reference contexts; zero actual argv invocation candidates. No six-selector MovieWriter coordinator is present in the scanned D9 surface.

This overlay's helper will reconcile the above static route gap, bind it to the closed V1.6.0 run and write a proposal only. It will not execute Godot, QImage, pixels, audio, MovieWriter, FFmpeg or media.

## Challenge fresh A/V

CH001/002/005/006/007 remain `FRESH_REQUIRED`. A/B seed 840001 and C seed 840002 are metadata only. `tempo_bpm` and `duration_seconds` remain null. Do not invoke D3 or copy historical CH004 defaults.

## Visual Loop — six rows

Preserve LSEQ PASS_TEST_ONLY; never repeat it. Final source branch/lineage, range, primaries, transfer, matrix, chroma location, bit depth/plane layout and resampler algorithm/quality require explicit operator values. Do not infer or normalize `yuvj420p` / raw `pc`. Loop uses the native C11-C family music route.

## Visual Drill — six rows

Reuse six native gameplay MP4s and 18 existing A/B/C family WAVs. Source inventory/readback 30/30, sample QImage, 4,380 full-frame QImage compositions and A/C operator listening are PASS. No regeneration. D+E composition, A/V sync, mux, FFprobe, final playback and visual/audio output review remain separate future gates.

## Cross-family closure order

1. Reconcile Challenge D1.1/D1.5/D1.7, D9.9 field consumption and exact visual runtime route; preserve the V1.6.0 pass and do not rerun G2.
2. Obtain explicit editorial visibility-window and geometry decisions; do not infer them from phase names or recovered historical source coordinates.
3. Design a D-owned successor consumer + one-envelope-per-process sequential coordinator. Exact Godot version/path/SHA, project argv, capture mechanism, per-probe output allowlist, timeout/process limits, stop-on-first-failure and receipt schema must be fixed in a future separately approved manifest.
4. Resolve Challenge BPM/duration before any fresh D3 audio.
5. Prepare Drill D+E composition/sync manifest against existing assets; no regeneration.
6. Obtain Loop source branch/lineage, explicit colorimetry and resampler decisions; qualify its six-row consumer.
7. Reconcile all 18 row predicates, then G3b/Matrix V4. G4 successor policy/manifest preparation follows; G5 remains independent.
8. Matrix101, E8 regression and GUI cutover remain later stages.

No production media, Godot pixel capture, QImage runtime, D3 generation, FFmpeg/FFprobe, mux, encode, dispatch or BatchId is authorized by this roadmap.
