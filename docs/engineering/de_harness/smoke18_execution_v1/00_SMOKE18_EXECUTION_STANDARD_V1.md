# D+E Harness — Smoke18 Execution Standard V1

**Status:** additive process extension to the existing `ACTIVE_PROCESS_GATE` harness. It does not replace or rewrite the 12-file base harness manifest.

## Mandatory invocation model

Smoke18 operator packages must ship one `RUN_*.cmd` entrypoint and one PowerShell 5.1 orchestrator. Operators must not paste a long sequence of independent commands into an interactive prompt. An interactive session continues after a terminating error returns control to the prompt; this is not a reliable transaction boundary.

The `.cmd` entrypoint invokes the explicit Windows PowerShell executable at `%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`. The orchestrator confirms version 5.1 and calls native `System.Management.Automation.Language.Parser.ParseFile` on itself before tests, project reads or checkout writes. A nonzero child exit terminates the single orchestrated run. No later stage executes after a hard failure.

## Python test hygiene

For every package test run:

- Set `PYTHONDONTWRITEBYTECODE=1` in the orchestrator process.
- Invoke Python with `-B` for `unittest`, self-checks and audits.
- Package integrity checks hash every declared member and reject every undeclared non-cache file.
- Only `.pyc`/`.pyo` files located under a `__pycache__` directory may be excluded from physical-member inventory comparison. An undeclared `.pyc` outside a cache directory remains a hard failure. They are never payloads and are never added to bundle manifests.
- Build the ZIP manifest and sidecar only after the package payload, docs, tests and scripts are final. Rebuild and revalidate the whole ZIP after any content change; never patch a shipped archive in place.

## Transaction and output boundaries

The Smoke18 hardening orchestrator performs, in order: native PS5.1 ParseFile; package integrity; package self-checks; focused tests; live base-harness and two-anchor preflight; ADD_ONLY installation and receipt for this process-control extension; then read-only five-row R1V existing-WAV identity, L06 delivery-PCM and LOOP22 JSON-lineage audits; final base-harness and anchor rehash. Once the documentation transaction is committed, a later source-asset blocker preserves the installed harness extension and emits a failure receipt rather than rolling the process-control update back.

The only permitted checkout writes in this package are the new documentation files under `docs/engineering/de_harness/smoke18_execution_v1/`, the dated status/roadmap/master-handover deltas and next-window prompt under `docs/current/e/smoke18/20261208/`, and a versioned installer receipt under `artifacts/tests/c11e/smoke18_harness_extension_install/`. No existing file is replaced. A differing destination collision blocks the transaction.

The two protected project anchors are rehashed before and after. The original 12-file harness manifest and its 12 content pins are also rehashed before and after. `AGENTS.md` and `.continue/rules/CONTINUE.md` are excluded from required continuity and anchor checks.

## Media and authorization invariants

This iteration does not launch Godot, QImage, FFmpeg or FFprobe; does not draw text; does not bind renderer fields; does not decode, play or generate audio; does not extract AAC; does not mux, encode, render, dispatch or create media. LSEQ remains the sole Loop source branch; historical MP4 and composite manifests remain reference-only. C11-C music remains `C11C_FAMILY_MUSIC_V4`; Challenge D3 V5 is not used for Loop/Drill.

A successful read-only asset audit or static layout validation is not pixel acceptance, row acceptance, Smoke18 acceptance or runtime authorization. `E6_ACCEPTED=0/18`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, and `release_authority=NONE` remain in force until the corresponding independent gates are separately satisfied.
