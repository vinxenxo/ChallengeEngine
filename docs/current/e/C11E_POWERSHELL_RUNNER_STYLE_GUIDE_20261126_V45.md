# C11-E PowerShell Runner Style Guide V45 — 2026-11-26

Retains V44 and adds the Challenge artifact-scan incident controls.

## PowerShell 5.1 / native children

- PowerShell 5.1 syntax only; parse installer, approval gate and runners with native AST before writes/processes.
- Capture Python/Godot stdout and stderr separately with `Start-Process -Wait -PassThru`; judge actual exit code and explicit semantic outputs. Do not mistake normal `unittest -v` stderr for failure.
- Preserve all logs on failure. A one-shot authorization is terminal once consumed; never retry it.

## Pins and transaction

- SHA-256 + byte pins for package manifest, installer, payload, source preimages/postimages, runtime executable and all runtime support.
- Exact argv/cardinality, executable path/version/size/hash, process/output allowlists and all source pins before authorization.
- Preflight every destination, parent, reparse chain, path length and collision before the first checkout write.
- `ADD_ONLY` by default. `REPLACE_EXACT` only with exact allowed preimage and package-pinned postimage. Roll back only postimages created by the current transaction.
- No Git status/HEAD/branch/commit operations. Commits are operator-managed.

## Challenge import exclusion

- The Challenge editor-import incident demonstrated that historical PNG/WAV/CSV evidence under `artifacts` dominated the import scan (8,230 steps, 300s timeout).
- Use only the empty root file `artifacts/.gdignore`, exact zero bytes and SHA. Do not turn it into pattern text or increase the timeout as a workaround.
- Before preparation/authorization, verify the live envelope consumer uses absolute `FileAccess` and reject static `res://artifacts` references in active Godot resource/source files.
- Bind `.gdignore` exact metadata in policy, manifest and authorization; recheck immediately before one-shot consumption.

## Governance

C11-C and D4.8 V2 immutable/BLOCKED. Renderer, dispatch and media OFF unless an independently governed scope is approved. `E6_ACCEPTED=0` until frozen Smoke18 row predicates and operator review pass.
