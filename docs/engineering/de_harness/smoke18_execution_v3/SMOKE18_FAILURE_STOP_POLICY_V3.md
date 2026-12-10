# Smoke18 failure/stop policy V3

1. Stop on any PowerShell 5.1 AST error, Python version mismatch, package/member/hash mismatch, base-harness drift, protected-anchor drift, V4 document postimage mismatch, path escape/reparse point, missing source frame, malformed PNG header, frame-manifest mismatch, or D proposal/pin drift.
2. The documentation transaction is committed before source-specific audits. If an audit fails after commit, preserve all V5 documentation and receipts. Never roll back previously committed documentation.
3. During an uncommitted ADD_ONLY transaction, rollback only exact files created by that transaction whose SHA-256 still equals the transaction postimage. Never delete or overwrite a pre-existing file.
4. Preserve full stdout/stderr, JSON reports, sidecars and the final run ZIP. A failed run must emit a failure summary and a nonzero exit; never emit PASS.
5. Do not retry by pasting command fragments. Do not patch the extracted package or edit the checkout manually to make the gate pass.
6. Any source audit result is evidence, not E6 acceptance. `E6_ACCEPTED=0/18`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE` remain unchanged.
