# C11-E Master Handover V1 — Smoke18 method correction — 12 December 2026

## Project authority and objective

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. It is the only implementation authority. Objective: complete Smoke18 (18 top-level Matrix V5 rows: 6 Challenge, 6 Loop, 6 Drill), then E7 Matrix101 and E8 full historical C→D+E regression/freeze before a separate production cutover. C11-C remains the production authority until E8 and cutover approval.

## Permanent operating rules

Review actual logs, receipts, source hashes and historical/current documentation before changing code or diagnosing failures. Continue the current phase until its technical predicates close. Never repeat accepted gates absent a concrete source-drift reason. Consult the current E roadmap and historical baseline-freeze C pipeline. Keep this master handover, master continuation prompt, next-window start prompt, first prompt, incident log, status and roadmap current at each material checkpoint. Progress independent safe workstreams in parallel; never merge authorization gates.

Windows PowerShell 5.1; Python 3.13.14 x64; PySide6 6.11.2; Godot 4.7.1 Mono. No Git bookkeeping, full checkout copy/clone/stage, ZIP extraction over checkout, dependency installation or Visual Studio/C++. Operator manages commits. Protected C11-C manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` remain immutable. No C11-C mechanics/generator/timeline/RNG/seeds/core-audio/E1/binder changes; no parallel Producer/renderer/service.

## Method correction

The operator explicitly rejected the newly proposed Media Foundation/Foundation Phase B route and reaffirmed the established Godot + FFmpeg + PySide6/QImage test process. Phase B V1–V5 are abandoned incident history; do not rerun, repair or extend them. No more Media Foundation or alternate decoder experiments.

The approved historical Drill predecessor is `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`: 4,380/4,380 in-memory QImage compositions; six sequential FFmpeg decode-only invocations; PRE/GAME/END counts 540/3300/540; report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`; receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`. This establishes the existing decode-to-RGB24-memory-pipe + QImage route. It does not, by itself, prove current Matrix V5 E6 fixture consumption or accept any row. The 12-Dec live native MP4 hash preflight is 6/6 PASS. Reuse native MP4/WAV, no gameplay or family-music regeneration.

## Current frozen/accepted controls — do not repeat

- Matrix V5 SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`, canonical row root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`; identity/freeze approved; active combined Matrix/D9.10 read-only preflight 9/9 PASS.
- D9.10 integration tests 22/22; D9.11 tests 33/33 (global D9.11 policy remains proposal only); Challenge descriptor/source/envelope/output preflight 114/114 PASS.
- G0, G1 LSEQ, G2 Challenge, G3 CLI, historical E4C Drill, Drill audio readback and Drill full-frame QImage predecessor evidence retained. Do not recapture/retest.
- Approved Policy V5 SHA `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57` and Output Contract V1 SHA `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de` remain byte-immutable; however, they prohibit FFmpeg in Drill. New drafts V6/V2 make a narrow FFmpeg decode-only exception and require fresh exact-hash approvals.

## Current Smoke18 dispositions

### Challenge

G2 accepted 18/18 nested no-media probes; do not rerun. 114/114 challenge descriptor preflight closed. Remaining: 18 sequential windowed Godot visual invocations (A, B_REPEAT, C_CHANGED_MUSIC_SEED), 117 sample pairs, 234 PNG captures, six row receipts. Individual runtime authorizations remain 0/18 and must be satisfied before the Challenge launches. Do not use headless; Godot 4.7.1 Mono; 180-second per invocation; concurrency 1; stop first failure; no retry.

### Loop

LSEQ direct capture accepted; 3,990 canonical `source_frames` only. Keep 720×1280 canvas, 504×896 viewport at (108,192), 192px top/bottom bands, `QImage_SmoothTransformation`, no crop/stretch/time remap. Historical MP4 and `composited_frames` reference-only. Six D-only full-duration QImage row compositions and 18 review PNGs remain. Visible Loop text color/style remains `UNDECLARED`; find/hash-pin the Loop-specific C11-C source or obtain a versioned explicit style decision. Do not borrow Drill R6 role colors or draw Loop text until resolved.

### Drill

Six source MP4s rehashed 6/6 on 12-Dec; 18 existing family WAVs and six receipts are reuse-only. Existing full-frame predecessor test 4,380/4,380 is preserved. Remaining: current Matrix V5 E6 fixture plan bridge/consumption, D-only QImage composition with phase/per-frame preservation assertions, 54 review PNGs, six receipts. Use only established FFmpeg decode-to-RGB24 stdout/pipe and QImage path; exact binary/version/SHA/argv are bound into final G4 manifest, not guessed. R6 styles only. PRE_ROLL reserved title mask; GAME additive native frame; END_CTA native passthrough.

## Shared contracts and delivery gates

G4 visual only: in-memory QImage RGBA8888 720×1280; raw packed RGBA SHA every frame; 306 review PNGs total (234 Challenge, 18 Loop, 54 Drill), 18 row receipts and one global receipt. No video encode, FFprobe, AAC, audio decode/playback/generation, mux, dispatch or release in G4. Existing Loop/Drill family WAV sources are reused for later G5; G5 is separate exact policy/manifest/one-shot for audio binding, mux/sync/FFprobe/human review.

Policy V6 and Output Contract V2 drafts allow only Drill FFmpeg video decode to RGB24 stdout/pipe. Both require exact hash approval. Pixel compositor implementation/integration, Loop color/style closure, final G4 manifest, Challenge 0/18 individual runtime approvals and separate G4 one-shot approval remain pending.

## Gate and roadmap state

`E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED_PENDING_V6_V2_APPROVAL_COMPOSITOR_AND_FINAL_MANIFEST`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

After Smoke18: E7 Matrix101 (54 Challenge +27 Loop +20 Drill; CH_008/009 held until 11s/12s phase reconciliation, 99 provisional executable); then E8 full C→D+E historical regression, independent acceptance/freeze, separate production cutover. CLI-first, shared service, existing GUI as thin QProcess dispatcher; prove CLI/GUI semantic parity. Replacement GUI/GUI-only workflow is downstream of E8/cutover.
