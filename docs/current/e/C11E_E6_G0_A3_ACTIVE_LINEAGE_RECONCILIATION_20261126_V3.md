# C11-E E6 G0 A.3 Active-Lineage Reconciliation — V1 — 2026-11-26

## Purpose and bounded scope

Close the actual historical Smoke18 G0: verify that the A.3 single-pointer lineage adjudicated by V2.7 still matches the active checkout. This is a read-only source/evidence reconciliation. It is not an E6 runtime, QImage, media or installer task.

## Historical discrepancy — preserve, do not rewrite

The historic Loop Policy V2 evidence reported aggregate `17/18 PASS` and `FAIL=0`, while its A.3 lineage row was `BLOCKED`. The V2.7 adjudication accepted the single-pointer mapping as `PASS_SINGLE_POINTER_LINEAGE_RECONCILIATION`. The current evidence ledger intentionally retains `ACTIVE_LINEAGE_REHASH_REQUIRED`. Preserve the original receipt and all diagnostics byte-for-byte; do not rerun the historic 18-check audit to make its aggregate look consistent.

## Exact comparison set

Read and SHA-256 pin the active versions of:

1. the Loop Policy V2 receipt and exact A.3 row;
2. the A.3 bridge/source-lineage artifact;
3. the historical review manifest;
4. the current review manifest;
5. the D9.8 universal editorial model/contract;
6. the A.3 proposal/decision document;
7. the E4B decision record and V2.7 adjudication receipt.

Validate the specific lineage path `/source_lineage/6/sha256` and the approved one-pointer transition. Compare the before/after manifests structurally and require no unrelated key, value, ordering or payload changes. Rehash every active source file named by the approved pointer set and compare with the recorded exact postimage SHA-256 and byte count. Check C11-C frozen manifest and D4.8 V2 anchors as separate immutable checks.

## Supporting compact exporter

The existing pinned LSEQ metadata exporter is optional and should be skipped unless a specific G1 evidence relationship cannot be inspected directly. If it is needed, run once to package the accepted run's metadata and receipts. Its known omissions (selector uniqueness/order, each frame's source/composite identity, PNG binary hashes, explicit composite geometry/stride, L4 frame-zero/review record) must be supplemented using existing data. The bundle is not the A.3 lineage audit and cannot determine G0 status by itself.

## PASS contract

Return `G0_A3_STATUS=PASS_CURRENT_ACTIVE_LINEAGE_REHASHED` only if every exact source pin, historical-receipt preservation check, pointer transition and no-unrelated-delta check passes. Return `BLOCKED` on any ambiguity, absent evidence, source drift or schema mismatch. Produce a new immutable report/receipt/sidecar; never rewrite historical artifacts. No writes to source or accepted media.

## Explicit non-goals

No Godot, QImage, FFmpeg, FFprobe, audio, mux, renderer, dispatch, BatchId, source edits, GUI adapter changes, media rehash, LSEQ rerun or Smoke18 A/V. E6 remains 0/18 until later gates and authorization.
