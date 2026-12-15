# C11-E Continuation Master Prompt — V170 — 12-12-2026

Continue from the sole active Windows checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Do not extract ZIPs over checkout, clone/copy/stage the full checkout or run Git. Operator-managed commits. Enforce exact SHA-256 pins. Target PowerShell 5.1, Python 3.13.14, PySide6 6.11.2.

## Mission

Complete Smoke18 (18 top-level rows: 6 Challenge, 6 Loop, 6 Drill), then E7 Matrix101 and E8 full historical C11-C→D+E regression/independent acceptance/freeze; only then separate production cutover. C11-C remains immutable and production authority until cutover approval.

## Latest exact approvals

Policy V6 SHA `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d` and Output Contract V2 SHA `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a` are approved by exact hash on 2026-12-12. Verify separate record `docs/current/e/smoke18/20261210/C11E_SMOKE18_EXACT_HASH_APPROVAL_BINDING_V2_20261212.json`. Predecessors Policy V5 `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57`, Contract V1 `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de`, D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` and C11-C manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` remain unchanged. Exact document approval is not G4 or G5 authorization.

## Accepted evidence — do not repeat

- Matrix V5 `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f` / root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`, identity frozen, combined active 9/9.
- D9.10 22/22; D9.11 33/33; Challenge preflight 114/114; G2 Challenge 18/18; G0/G1/G3 accepted.
- Loop LSEQ 3,990 source + 3,990 manifest records; six frame-zero reviews.
- Drill historical full-frame `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`, 4,380/4,380 QImage, FFmpeg decode-only; report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`, receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`.
- Drill source hash preflight 6/6 PASS (12-Dec). Reuse 6 MP4 + 18 WAV; don't rerun wide audits or regenerate.

## Method lock

No Media Foundation/Foundation Phase B. Established route only: Challenge windowed Godot 4.7.1 Mono; Drill FFmpeg video-only RGB24 rawvideo stdout/pipe into in-memory PySide6/QImage; Loop LSEQ `source_frames` only + QImage SmoothTransformation. FFmpeg G4 scope is Drill decode only; no audio decode, FFprobe, encode, AAC, mux, dispatch or production.

## Current outstanding

- P08 Loop text color/style unresolved; no text draw or color inference.
- P09 D-only QImage compositor/adapter tests open for 12 Loop/Drill requests.
- P12 final G4 exact manifest open; recover FFmpeg path/version/SHA/argv from established runner, never invent.
- P13 Challenge 18 individual authorizations 0/18; no new Challenge processes until authorized.
- P14 one-shot G4 not approved; G4 blocked.
- G5 separate and not authorized.
- E6 accepted 0/18.

## Immediate work

Install the V7 ADD_ONLY bundle after ZIP/hash checks. Run the new V6/V2 contract validator/test suite once; don't rerun prior gates. Then implement the E6-specific Drill plan bridge/composition adapter around the pinned `compose_frame()` API without changing E4C; focused tests: Matrix V5 row/fixture binding, cloned-plan immutability, 690/810 frames, phase boundaries 90/90, native body preservation, passthrough END_CTA, stop-first-failure, receipts. Loop is parallel but remains text-draw-blocked pending color authority. Challenge is parallel authorization readiness, not G2 rerun.

No G4 pixels/runtime before P08/P09/P12/P13/P14 closure and separate G4 approval; no G5 before its separate policy/manifest/one-shot approval.

## Working habits

Always inspect logs/evidence before diagnosis; complete the current phase; never repeat accepted tests absent drift; consult current/historical docs and roadmap before technical decisions; keep master handover, master prompt, start prompt and first prompt synchronized; take safe parallel steps per iteration; never lose Smoke18→E7→E8 objective.
