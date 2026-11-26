# C11-E PowerShell Runner Style Guide V48 — 2026-11-26

## PS 5.1 / child-process handling

- Parse installers, wrappers, gates and involved runners with native PowerShell 5.1 AST before execution/approval.
- Use `Start-Process -Wait -PassThru` with separate stdout/stderr logs and inspect the real child `ExitCode`.
- Do not paste a sequence of fail-fast validation commands into an interactive prompt: a top-level `throw` terminates that command, but subsequent pasted commands may still be submitted. Put the sequence in one `.ps1` with an outer `try/catch` and `exit 1`.
- Parse child output line-by-line as exact `KEY=value` records. Avoid fragile multiline regex parsing across redirected console encoding.
- A manually typed `Write-Output PASS` after a failed process is not evidence.
- Keep authorization prompts exact. Verify the authorization record, sidecar and exact policy/manifest binding after gate creation. A consumed one-shot auth is terminal.

## Transaction and pins

- SHA-256 + byte count for package manifest, installer, payload, source pre/postimages, frozen authorities, runtime support, Godot binary and evidence.
- Preflight every destination, collision, traversal, reparse chain and protected destination before checkout writes. `ADD_ONLY` by default; `REPLACE_EXACT` requires exact preimage and package-pinned postimage.
- For `File.Replace`, provide a real non-empty same-directory backup path; verify its exact preimage and preserve rollback until the full transaction/receipt verifies. Never pass `$null` as backup filename.
- Run tests in TEMP before first write. Roll back only exact postimages created by the current transaction. No Git checks.
- Every overlay includes its own installer, current docs and all three continuity prompts. Never overwrite AGENTS/CONTINUE/.continue.

## E6 Challenge

- Empty `artifacts/.gdignore` stays zero bytes and pinned; bound envelopes remain readable through absolute OS paths/FileAccess.
- Empty editorial strings retain standard SHA-256(empty); never pass a zero-length PackedByteArray into `HashingContext.update()` and never skip `value_sha256` comparison.
- Challenge no-media scope: one editor import +18 sequential probes, concurrency one, 300 seconds each, stop at first failure. Report, receipt, logs and evidence ZIP required.

## Governance

C11-C and D4.8 V2 immutable/BLOCKED. Renderer/dispatch/media OFF; Smoke18 false; E6 accepted 0; release authority NONE.
