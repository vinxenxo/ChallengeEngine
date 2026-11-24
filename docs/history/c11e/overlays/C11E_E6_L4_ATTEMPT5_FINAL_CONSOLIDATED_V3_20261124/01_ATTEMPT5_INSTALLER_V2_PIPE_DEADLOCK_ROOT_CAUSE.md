# Attempt 5 installer V2 — pipe deadlock root cause

Date: 2026-11-24

The user's Windows PowerShell 5.1 output stopped immediately after `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8`. There was no error or completion marker.

## Determined cause

The installer then started Python with both stdout and stderr redirected. It called `StandardOutput.ReadToEnd()` first, followed by `StandardError.ReadToEnd()`. Python `unittest -v` writes its verbose progress to stderr. The same suite generated 21,172 bytes of combined redirected output in the build environment, with the verbose unittest stream on stderr. The OS anonymous pipe buffer can fill before Python exits. PowerShell waits for stdout EOF; Python cannot exit while blocked on stderr; neither side progresses.

## Side-effect boundary

This occurs before the ADD_ONLY payload copy loop, before creation of the install receipt and before any execution authorization. The observed hung instance therefore made no payload install or execution authorization. The operator should stop it with one Ctrl+C if still running.

## Corrective contract in V3

Both redirected streams are drained concurrently via `ReadToEndAsync()` started before `WaitForExit(120000)`. The bounded wait kills the focused Python test process on timeout and fails closed before copying. Results are collected with `GetAwaiter().GetResult()`. Five focused static tests pin the async reads, order, wait bound, timeout path and output collection.

No capture runner or runtime source changes. Policy V4 / Manifest V4 unchanged. No Git checks. Frozen C11-C / D4.8 unchanged. `E6_ACCEPTED=0`; `release_authority=NONE`.
