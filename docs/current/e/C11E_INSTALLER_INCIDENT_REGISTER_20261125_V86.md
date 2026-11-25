# C11-E installer incident register — V86 — 2026-11-25

## LSEQ evidence exporter pin fix V1

- Preflight passed wrapper/exporter pins, protected authorities, five baseline paths, 12 ADD_ONLY destinations and one exact wrapper preimage.
- The installer invoked `python -m unittest ... -v 2>&1` directly under Windows PowerShell 5.1 with `$ErrorActionPreference='Stop'`. `unittest -v` emits normal per-test status lines to stderr; PS 5.1 promoted the native stderr record into a terminating error.
- User log showed `test_stale_v2_digest_is_absent ... ok`, but the installer did not reach the regression PASS banner, staging or transaction. Treat the test suite as incomplete, not failed. No checkout writes occurred because the transaction starts only after all tests and staging.
- V2 installer uses Start-Process with separate temporary stdout/stderr files, waits for the process, checks ExitCode, prints both captured logs and removes the temporary directory. Regression suite guards this invocation contract.

## Permanent installer rule

Do not merge verbose Python unittest stderr into PowerShell 5.1's terminating error stream. Use file redirection or another explicit native-process capture mechanism, and gate all project writes on the actual native exit code. Keep exact source and authority hashes.
