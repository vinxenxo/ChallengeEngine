# Smoke18 E6 — phase state and next actions V10 — 18-12-2026

## Executive state

**G4 visual execution: PASS. Human visual review: accepted by operator.**  
**Editor/Layout/Music preparation: authorized and in progress.**  
**G5 execution: not yet authorized; must remain a separate gate.**  
**C11-C remains production authority. Release authority: NONE.**

Baseline: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip` (`eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`).

## What is actually closed

1. Matrix V5 frozen, 18 rows (6 Challenge, 6 Loop, 6 Drill), with unchanged identity and root SHA.
2. G4 challenge capture evidence completed: 18/18 invocations, 117 sample pairs, 234 PNG.
3. G4 Loop: six rows, 3.990 compositions, 18 review PNG.
4. G4 Drill: six rows, 4.380 compositions, 54 review PNG using video-only FFmpeg/QImage.
5. Aggregate: 8.370 Loop+Drill compositions, 306 review PNG, 18 row receipts, no first failure.
6. Operator has explicitly attested the 306-image review as perfect/accepted.
7. C11-C and D4.8 protected hashes match the frozen values in this baseline.

## Current blockers

### B1 — Music parameters not decided
The source register is unchanged and still has `tempo_bpm=null` and `music_duration_seconds=null` on all six Challenge selectors. Required decisions: BPM; duration policy (source duration or another explicit rule); variation-index confirmation; and later a separately authorized exact D3 test-only run.

D3 CLI defaults of 104 BPM and 4 seconds are not accepted parameter decisions. A historical 104 BPM pilot is context only, not a family default.

### B2 — G5 manifest/one-shot not created
No final G5 manifest or binding exists. The G4 P14 is specific to G4 and cannot authorize G5. Preflight can pass its static checks while correctly reporting G5 blocked.

### B3 — End-to-end editorial consumption still needs its own evidence
D9.10 provides the approved D-only semantic mapping for Loop and Drill, with P08 and source pins. Challenge retains its own existing six-selector/18-variant envelope and Challenge consumer path. Do not equate G4 sample captures or a static D9.10 JSON with proof that the full editor has consumed every approved field in a final G5 output.

## Immediate next sequence

1. Install the CHVIS205 ADD_ONLY overlay into the **active checkout** after ValidateOnly. Do not clone or extract a new checkout.
2. Run the package Python static tests.
3. Run `c11e_smoke18_editor_layout_music_preflight_chvis205_v1.py` in read-only mode. Expected output: baseline/editor/layout PASS; music parameters blocked; G5 execution not run.
4. Read the decision template. Ask the operator only for unresolved tempo and music-duration policy (and variation-index confirmation if not already explicitly approved). Do not ask for G4 or visual-review reapproval.
5. Create a versioned operator decision record; preserve the source register unchanged.
6. Build a separate G5 PREPARE_ONLY manifest with exact inputs, A/B/C request matrix, output allowlist, hashes, executable versions, argv, timeouts, and stop-first-failure handling.
7. Run G5 preflight only. If any blocker remains, stop.
8. Present the exact G5 manifest hash, scope and side effects; obtain explicit one-shot approval bound to that hash.
9. Only then execute G5 once. If a runtime marker is created and execution fails, preserve evidence and never retry the same run.
10. After G5 QA and separate human audiovisual acceptance, close E6. Then proceed to E7 Matrix101, E8 regression and independent cutover review.

## Do not do

- Do not rerun G4 or inspect/render the 306 PNG again absent a concrete discrepancy.
- Do not rerun accepted G0/G1/G2/E4C/G3/D9.10/P08 audits absent source drift.
- Do not re-execute CHVIS204 or any consumed CHVIS191–204 one-shot.
- Do not use Media Foundation/Phase B for Drill.
- Do not modify Matrix V5, C11-C source, D4.8, D9.10 pins, D-only V3, core audio/timeline/RNG or canonical gameplay seeds.
- Do not run D3, FFprobe, mux, encode, audio playback, dispatch or release during CHVIS205 preflight.
