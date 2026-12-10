# Operator prompt V5.1 — one-shot run checklist

- Download V5.1 ZIP and `.sha256` sidecar; verify exact SHA-256 before extraction.
- Extract into a fresh folder under Downloads named `C11E_SMOKE18_LSEQ_SOURCE_EDITORIAL_WINDOW_V5_1_20261209`.
- Never extract over the active checkout or reuse V5/V4 folders.
- Confirm package manifest/sidecars, 44 package payloads, and 18 ADD_ONLY documentation destinations.
- Run only `scripts\RUN_SMOKE18_LSEQ_SOURCE_AND_EDITORIAL_WINDOW_V5_1.cmd` once.
- The package test helper captures both native stdout and stderr. Python unittest verbose lines on stderr are expected; process exit code and final `Ran ... / OK` summary govern test success.
- Preserve the generated `CE1_SMOKE18_LSEQ_SOURCE_EDITORIAL_WINDOW_V5_1_OPERATOR_RUN_<run-id>.zip` and upload it.
- A successful V5.1 result verifies path/PNG headers and static D editorial contracts; it does not verify pixels, render output, E6 acceptance or G4/G5 authorization.
