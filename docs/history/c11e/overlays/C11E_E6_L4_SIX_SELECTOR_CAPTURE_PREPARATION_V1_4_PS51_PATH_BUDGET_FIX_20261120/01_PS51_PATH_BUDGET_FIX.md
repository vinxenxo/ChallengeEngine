# V1.4 — PowerShell 5.1 complete path-budget correction

Date: 2026-11-20.

## V1.3 observed failure
V1.3 passed PS5.1 AST, native sidecar-regex probe, package ZIP SHA/sidecar, 28/28 members, all payload/control pins, 14/14 predecessors and 22/22 ADD_ONLY destination preflight. It then emitted `RECEIPT_PATH_BUDGET_EXCEEDED:240`. The installer used a 230-character guard; the standing C11-E installer standard requires a conservative 220-character cap. The final receipt path was still verbose because V1.3 retained a long receipt root and long receipt filename.

The exception was thrown in the receipt path budget loop before `Directory.CreateDirectory($receiptDirectory)`, before the transaction `try` block and before the first payload write. No checkout payload or install receipt was created by this invocation. Preserve V1.3 extraction and log; do not retry it.

## Second defect found by reviewing the complete installer
The V1.3 transaction loop created a destination temp path and only then checked whether it exceeded 230 characters. Since this occurred after receipt-directory creation and potentially after earlier payload moves, a path-length exception could have happened mid-transaction. The complete preflight therefore did not cover every later filesystem path.

## V1.4 changes
- Receipt directory: `artifacts/tests/c11e/e6_l4sp/<short-run-id>`.
- Receipt/sidecar: `r.json` and `r.json.sha256`.
- Receipt temporary names: `r.tmp` and `s.tmp`.
- One conservative 220-character maximum for all absolute source, final destination, destination-temp, receipt-directory, receipt, sidecar and receipt-temp paths.
- Each destination-temp path is budgeted during the full destination preflight by replacing its leaf with `.L4S` + 32 hex placeholders + `.tmp`, exactly matching the later generated length.
- The install preflight marker and receipt-directory creation occur only after the full path plan has passed. The receipt directory is created before the first payload move.
- The runbook uses a short `%TEMP%` extraction root and checks every ZIP member's absolute extraction path <=230 before calling `Expand-Archive`.
- Tests 95–104 cover these conditions, including the exact active checkout root string and the longest actual manifest destination.

## Scope and status
V1.4 retains the corrected L3 receipt predecessor name from V1.3 and all earlier PS5.1 interpolation/regex fixes. Package is ADD_ONLY; 23 destinations, 14 predecessor pins, 29 ZIP members, 104 focused tests. No C11-C/D4.8 source mutation, no Git checks, no Godot/QImage/FFmpeg/FFprobe/audio/mux/dispatch/BatchId. E6 accepted remains zero; release authority NONE.

Receipt hardening also verifies temp and final receipt/sidecar hashes and byte lengths, and rollback removes only explicitly owned exact receipt/sidecar postimages.
