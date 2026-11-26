# C11-E Current Authority V234 — 2026-11-26

## Active checkout and immutable authority

- Sole active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; ZIPs/snapshots are evidence only. Never extract overlays over checkout.
- `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.
- Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2; Godot 4.7.1 Mono pinned.
- C11-C 2.19.12 frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` immutable.
- D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` immutable/BLOCKED.
- Never modify `AGENTS.md`, `CONTINUE.md` or `.continue/`.

## Accepted/no-repeat work

E4A/B/C accepted (E4C 20/20); E5 `PASS_CLOSED_TEST_ONLY`. Loop LSEQ full-timebase and human review 6/6; no regeneration/recomposition. Drill E4C six accepted/reviewed A/V receipts; no rerun. Challenge static audit 18 envelopes / 117 vectors / 9 route dependencies; no rebuild absent a concrete regression.

## E6 Challenge runtime incident

Run `E6CHALLENGERB_20261126T124713Z_DC4CA2DC`, report SHA `52335fb6263aca8667fca4e09d8a9e5774da531d77a3e025171abfe271cf514b`, evidence ZIP SHA `3dec9c6c5a8e8da63560d9468e16873580e998f07fffb0857f4355562d8f363b`. Godot editor import PASS in 50.758s; 7/7 global classes. First probe `CHALLENGE_001_A` failed on five zero-length `HashingContext.update()` calls; 1/19 processes, 0/18 probes, no media/audio/mux/FFmpeg/FFprobe/dispatch.

The actual envelope SHA is `be8ef0d780cf2a886473953d14b9d13603f4f1df220c1461919c952cdc1ae802`; the five `OMITTED_EMPTY` values have valid SHA-256(empty). This is a consumer helper defect, not envelope corruption.

## Installer diagnosis

- V1 failed destination preflight at V232 collision before writes.
- V2 staged tests passed 9/9, then failed at installer line 220 on `File.Replace(...,$null,$true)`: a null backup path caused `ArgumentException` (“path format invalid”). The source remains at preimage `eba81fff4c24ca75033c8f963665df1961136046c41fee0e88681fe55a631203`. The transaction catch attempts to remove exact ADD_ONLY postimages, but the supplied log does not attest every rollback row.
- The follow-on PREPARE_ONLY `E6CDPREP_20261126T153314Z_FC3795F6` ran despite the failed installer because the shell continued after a top-level `throw`. It is invalid for approval: Consumer was still preimage. Its manifest `fe585fe688458211c05c834286426ae56a406dd48a15c106856aefd6e70b44fe` is retired; do not use it.

## Surgical repair in V3

One source target: `tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd`.
- preimage `eba81fff4c24ca75033c8f963665df1961136046c41fee0e88681fe55a631203` (26,367 bytes)
- postimage `c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc` (26,627 bytes)

The helper returns standard SHA-256(empty) before `HashingContext.update()`; nonempty hashing is unchanged and every field hash comparison remains mandatory. Nine fixture-backed regressions remain the only source-focused tests for this patch.

V3 changes the installer transaction only: `File.Replace` receives a unique same-directory backup path; backup SHA must equal the exact preimage; rollback restores that backup; backup is removed after the transaction and receipt are verified. A single fail-fast runner executes install then fresh PREPARE_ONLY, checking real child exit codes and receipt/source pins. V3 installer runs no Godot/media/Git.

## Immediate sequence

1. Extract V3 into a new TEMP folder, never into the checkout.
2. Run the single `RUN_INSTALL_AND_PREPARE.ps1` entry point. Require exit 0, staged 9/9, transaction V3 PASS, Consumer postimage, install receipt + sidecar, a fresh PREPARE_ONLY report, and exactly 12 dependency pins including the Consumer postimage.
3. Only after that result, build a new approval/launch runner against those exact fresh hashes/paths. Approve exact new policy/manifest and create a new one-shot TEST_ONLY authorization.
4. Launch one editor import +18 sequential Challenge no-media probes, max concurrency 1, 300 seconds each, stop at first failure. Capture stdout/stderr independently, check real process exit and validate report/receipt/evidence ZIP.

No old policy/manifest or consumed authorization is reusable. `CHALAUTH_20261126T124709Z_22DD98C1` (SHA `61a80eb70682e4c66965d0b181f0fad3c8c333136b2eb6166a421021ac75b9de`) is consumed permanently.

## Smoke18 / downstream

Smoke18 remains exactly 18 top-level rows: 6 Challenge / 6 Loop / 6 Drill; A/B/C Challenge probes are nested. After Challenge, complete G0 Loop compact evidence export and G1 Drill reuse qualification; then freeze the exact matrix and require separate Smoke18 A/V authorization. E7 Matrix101 remains 99 provisional; CH_008/009 held at 11s versus 12s. E8 later.

## Locks

E1 PREPARE_ONLY; renderer OFF; dispatch/media OFF; D9.10 PREPARE_ONLY; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION; E6 accepted 0; `SMOKE18=FALSE`; `RELEASE_AUTHORITY=NONE`.
