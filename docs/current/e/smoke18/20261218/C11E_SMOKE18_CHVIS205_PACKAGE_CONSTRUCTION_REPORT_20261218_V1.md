# CHVIS205 package construction and static verification report — V1

## Baseline inspected

- Library file: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip`
- Baseline SHA-256: `eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`
- Archive size: 76,599,794 bytes.
- Project payload entries: 31,774.
- Baseline receipt and sidecar agree with recomputed ZIP SHA.
- G4 receipt SHA: `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`.
- P14-bound final G4 manifest SHA: `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`.

## What was independently checked

- 20 source-file pins have been recalculated from baseline bytes and embedded in the installer manifest.
- All 18 G4 row receipts were located and their bytes matched the SHA-256 in the global G4 receipt; the PowerShell installer also rechecks their live checkout hashes before applying the overlay.
- Global G4 counts/flags were checked against the exact JSON receipt.
- P14 receipt and final binding were read and their SHA-256 values recalculated.
- Matrix V5, D9.10, P08, output contract V2 and policy V6 were read and pinned.
- D3 engine, E1 contract, spec, profile and music parameter decision register were read and pinned.
- Music parameters remain null; no generation was performed.
- 306 PNG media files are not included in this Representative snapshot. The operator's acceptance statement is captured in a separate attestation with this limitation stated.

## Package scope

- Add-only documentation and continuity prompts.
- Read-only Python baseline preflight.
- Focused Python unit tests.
- PowerShell 5.1 installer, which is designed to install directly into the active checkout; no execution against that Windows checkout has occurred in this environment.

## Not performed

- No extraction into active checkout.
- No Windows PowerShell 5.1 execution or AST result; the container has no Windows PowerShell/pwsh executable.
- No C11-C or D4.8 edits.
- No Godot, Qt, D3, FFmpeg or FFprobe execution.
- No WAV/media creation, edit, mux, encode or playback.
- No G5 manifest/one-shot creation or execution.

## Static test status

The 16 unit tests in this overlay passed against a freshly assembled synthetic checkout fixture (16/16). The CHVIS205 static preflight returned `PASS_STATIC_PREPARE_ONLY_G5_BLOCKED` with 41/41 checks passing and 18/18 row receipts verified in that fixture. These are structural checks, not a substitute for the user's active-checkout preflight and native PowerShell 5.1 installer validation.
