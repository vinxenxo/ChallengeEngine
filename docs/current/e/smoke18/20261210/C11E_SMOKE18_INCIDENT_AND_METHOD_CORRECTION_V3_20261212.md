# Smoke18 incident and method correction V3 — 12 December 2026

## Decision

Operator has explicitly rejected the new Media Foundation/Foundation route and reconfirmed the established C11-E testing method: Godot for the applicable visual runtime and FFmpeg decode-only for Drill source frames, followed by PySide6/QImage composition. Phase B Media Foundation V1–V5 is abandoned. Do not execute, repair, extend or create any further Phase B/Media Foundation helper. These helper attempts are engineering detours, not a C11-C media regression and not E6 row results.

## Phase B evidence retained as incident history only

- V1: rejected `S_OK` from `GetNativeMediaType` due incorrect HRESULT handling.
- V2: detected and selected video stream index 0, then failed `SetCurrentMediaType` RGB32 with `0xC00D36B4`.
- V3: successfully negotiated RGB32 720×1280 at 30/1, then failed because `PropVariantInit` was looked up as an exported DLL function although it is a macro.
- V4: not run by operator; static review caught a ctypes `.raw` misuse before it was delivered.
- V5: negotiated RGB32 and validated 270,000,000 HNS duration for DR-01; then failed closed on `UNEXPECTED_READSAMPLE_FLAGS_0x00000020` at the ReadSample stage. This is not a successful source readback. The source hash/bytes before and after matched.

No version produced a valid six-row acquisition receipt or E6 acceptance. Do not repeat any of these scripts.

## Established path restored

Historical accepted run: `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`.

- Result: `PASS_TEST_ONLY`, 4,380/4,380 in-memory QImage compositions over six Drill rows.
- Phase counts: PRE_ROLL 540; GAME 3,300; END_CTA 540.
- FFmpeg: six decode-only invocations; RGB24 frame acquisition for in-memory QImage composition.
- Report SHA-256: `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`.
- Receipt SHA-256: `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`.
- No FFprobe, Godot, audio, encode, mux, media-file output or dispatch in that historical full-frame test.

The above proves the established read/decode/QImage technique and phase composition predecessor. It does not prove that the current Matrix V5 E6 fixture/semantic requests have been consumed by a current D-only pixel renderer, nor does it accept the six current Smoke18 rows. Preserve it; do not rerun it.

## Current live source evidence

The 12-Dec operator PowerShell result confirms all six native Drill MP4 path/byte/SHA pins `PASS_6_OF_6`. Reuse the six MP4 and 18 existing WAV sources. Do not regenerate gameplay or family music. Rehash source components at the execution boundary in the final hash-bound run, not by repeating the closed broad audits.

## Next technical closure

1. Implement or complete the E6-specific six-row Drill plan adapter over the pinned E4C `compose_frame()` consumer; do not change E4C consumer/executor, C11-C or source assets.
2. Add focused tests for derived-plan immutability, Matrix V5 bindings, variable 690/810 frame lengths, PRE_ROLL/GAME/END_CTA ownership, native body preservation, text-line attestations and stop-first-failure.
3. Reuse the established FFmpeg decode-to-RGB24-pipe seam; exact executable/version/SHA/argv must be read from the established runner and pinned in the G4 manifest. No new decoder foundation.
4. Continue Loop and Challenge independently. Loop remains blocked from text pixel drawing until Loop-specific color/style authority is hash-pinned; do not transfer Drill R6 colours to Loop. Challenge G2 and 114/114 preflight remain closed; 18 individual G4 authorizations are still pending.
5. Finalize Policy V6 and Output Contract V2 exact-hash approvals, D-only QImage compositor, and the final G4 manifest. G4 one-shot approval is separate. G5 audio/mux/FFprobe is separate again.

No E6 row is accepted by this incident update. `E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
