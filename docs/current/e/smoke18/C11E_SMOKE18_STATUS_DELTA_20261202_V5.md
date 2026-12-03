# C11-E Smoke18 status delta — V5 — 2026-12-02

## Added in this delta

- V1.7.1 direct install and postimage audit were PASS: 18/18 ADD_ONLY results, 18/18 postimages, 24/24 protected pins, no copy/staging/clone.
- V1.7.1 unit tests were 31/31 PASS.
- V1.7.1 PREPARE_ONLY helper exited 2 due a defect in the helper itself: pin tuples `(path, bytes, SHA)` were passed to `verify_file(root, path, SHA, bytes)` with `bytes` and `SHA` swapped. The first thrown error was `SOURCE_BYTES_MISMATCH` on D1.1, showing the actual size 2260 followed by the SHA string where the expected byte count should have been. This is not a D1.1 source-drift finding.
- Failure occurred before the internal marker and route plan/report/receipt were created. V1.7.1 external helper guard is consumed and must not be reused.
- Latest snapshot's 16 route-specific files all match their declared size and SHA-256. D1.1 remains unchanged at 2260 bytes / `7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`.
- V1.7.2 centralizes tuple conversion for route and execution pin groups and for the post-write source rehash; adds two regression tests. Build suite 33/33 PASS; active-checkout execution remains pending.

## Not changed

No source documents, canonical definitions, renderer, consumer, generator, E4A route, policy semantics, layout geometry or protected pins are changed. All UNKNOWN fields remain UNKNOWN. V1.7.2 remains static PREPARE_ONLY; no Godot, pixels, audio, media, mux, encode, FFmpeg/FFprobe or dispatch.

## State

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
