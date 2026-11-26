# C11-E PowerShell Runner Style Guide V53 — 2026-11-26

## Execution and control flow

- Target Windows PowerShell 5.1; parse the complete script using native `Parser::ParseFile()` before execution.
- Never deliver a multi-line `if / elseif / else` block for separate interactive submissions. Put it in a standalone script and invoke with `-File`.
- For children use `Start-Process -Wait -PassThru`, unique stdout/stderr files and check the actual child `ExitCode`. Capture process status immediately.
- Outer runners preserve logs and exit nonzero on failure. Do not infer success from text alone or continue success checks after a failed child.
- Parse exact `KEY=value` status lines; avoid fragile multiline regexes and mixed stdout/stderr.

## Package preflight

- Verify external ZIP sidecar/hash; ZIP CRC; safe, unique, case-insensitive paths; exact archive-vs-extracted inventory; manifest schema/cardinality; every payload and root-control SHA-256/byte count.
- Restrict destinations to explicit allowlists; reject undeclared writes, path traversal, reparse points and protected paths.
- Check active destination parents and collisions before writes. Snapshot immutable anchors/source pins/destination state.
- Rehearse the exact installer twice in an isolated checkout: first exact ADD postimages; second exact idempotent reuse. Verify receipts/sidecars, exact sandbox inventory, protected anchors and unchanged active snapshot. `REPLACE_EXACT` additionally requires preimage/postimage, backup and failure-injected rollback proof.
- Preflight must be standalone, write its receipt outside the active checkout and fail closed. A PASS preflight does not itself install.

## Project controls

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Keep C11-C and D4.8 V2 unchanged unless a separately approved successor explicitly governs a new test-only scope. Never replay consumed one-shot authorizations or repeat accepted tests absent a specific regression.


## Current Smoke18 overlay delivery

Use the complete standalone `RUN_C11E_SMOKE18_CLI_FIRST_OVERLAY_PREFLIGHT_V5.ps1` via native Windows PowerShell 5.1 `-File`. Do not paste compound `if/elseif/else` fragments into separate console submissions. The preflight re-hashes evidence-backed active E1/D9 service/resolver pins, captures current CLI/producer entrypoint hashes for G3 without assuming historical E4B pins remain current, verifies ADD_ONLY destinations and rehearses the exact packaged installer twice in an isolated TEMP checkout. It does not execute any production CLI request, renderer, audio, mux or Smoke18 row.
