# CHVIS171 helper argument-order diagnosis — V1 — 2026-12-02

## Incident evidence

The V1.7.1 installer/postimage audit passed 18/18 ADD_ONLY destinations and 24/24 protected pins. All 31 focused tests passed. The one-shot helper then exited 2 with:

`SOURCE_BYTES_MISMATCH:docs/current/d/D1.1_CHALLENGE_VISUAL_EDITORIAL_MAPPING_V1.0.md:2260:7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`

## Root cause

- `ROUTE_PINS` and `EXECUTION_ROUTE_PINS` rows are `(path, bytes, SHA)`.
- `verify_file` signature is `(root, path, expected_sha, expected_bytes)`.
- V1.7.1 route and execution precheck comprehensions passed `(bytes, SHA)` into `(expected_sha, expected_bytes)`.
- The route post-write rehash repeated that reversal.
- Actual `size=2260` was equal to D1.1's declared size; the second operand was a 64-character SHA string, so the byte-count comparison correctly failed closed before the SHA check.

Independent latest-snapshot cross-check:
- D1.1: 2260 bytes / SHA `7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`.
- All route and execution pin records: 16/16 match declared bytes and SHA in that snapshot.

## Project-state impact

The exception happens before the helper creates its internal V1 marker or route plan/report/receipt. The V1.7.1 external helper guard was already created by the wrapper and is consumed. Never rerun V1.7.1. No source or protected project file was altered by the failed helper. Preserve the external stdout/stderr logs and guard receipt for evidence.

## Remediation

V1.7.2 centralizes tuple conversion in one verifier and exercises it with two regression tests. It uses a new helper filename, new output root, new internal marker name and new external one-shot guard. It does not modify D1.1 or any source pin.
