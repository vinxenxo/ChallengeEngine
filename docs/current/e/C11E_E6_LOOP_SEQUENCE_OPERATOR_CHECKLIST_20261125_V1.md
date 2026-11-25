# LSEQ Operator Checklist — V1 — 2026-11-25

## Before install

- Use a new extraction folder for LSEQV8 outside the active checkout.
- Verify ZIP SHA against sidecar.
- Run installer only under Windows PowerShell 5.1 and Python 3.13.14.
- Require package 29 payload / 2 root / 33 total; protected anchors 6/6; preimages 9/9; ADD_ONLY 20/20; tests 43–55 13/13; atomic I/O 6/6; destination preflight; archive and receipt/sidecar PASS.
- Do not repeat tests 1–42 or L4 visual acceptance.

## Before runtime

- Read and approve the exact current successor-policy SHA and execution-manifest SHA printed by the gate. Operator identity must be explicit.
- Final consent must match the exact token in the current manifest and runbook.
- Confirm Godot path/hash and at least 32 GiB free.
- Do not run the runner twice. Preserve run root/logs on any failure.

## Runtime order

Import → GDScript `--check-only` → one-shot authorization consumption → windowed capture/QImage. A failure before consumption leaves authorization unused; a failure after consumption requires review and a new authorization.

## Review

Check 6 selectors, 3,990 source PNG, 3,990 QImage PNG, per-frame PTS/order/hash, exact L4 frame-zero identity, RGB24 buffers and complete-sequence human review. Keep colorimetry UNDECLARED unless proven. Do not label PNG-only success as Smoke18 acceptance.
