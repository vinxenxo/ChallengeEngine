# C11-E E6 Loop Full-Timebase Runbook — V9 — 2026-11-25

## Closed execution

`LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` is a completed PASS. Import exit 0; GDScript `--check-only` exit 0; capture exit 0; six selectors PASS; 3,990 source PNG + 3,990 QImage compositions; three Godot processes; no report failure; invocation-owned temp project cleanup PASS. Operator confirmed complete-sequence visual review PASS 6/6.

Report SHA `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`; receipt SHA `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`; consumed authorization SHA `69ea855b0205aec33b0e3f6601ab31cf1b406d228846b473c080903608776650`.

## Evidence export

Run `tools/c11d/d9/RUN_C11E_E6_LSEQ_EVIDENCE_EXPORT_V1.ps1` with Python 3.13.14. The exporter:

- verifies report/receipt and exact authorization lineage;
- validates all six selector receipts and hashes;
- validates six source and six composite JSONL manifest hashes;
- checks sequential frame indices, PTS `index × 512`, duration ticks 512, time base `1/15360`;
- validates RGB24 SHA-256 fields and 2,764,800 bytes/frame, and source 720×1280 RGB24 declaration;
- checks all 7,980 referenced PNG files exist, but does not copy them or rehash their 2GB bytes;
- validates source metadata/snapshots and the four Godot logs;
- exports a compact ZIP with the JSON/log evidence and zero PNGs.

Expected: `LSEQ_EVIDENCE_RECONCILIATION=PASS` (the script prints `LSEQ_EVIDENCE_RECONCILIATION=PASS_EVIDENCE_RECONCILED_NO_PNG_COPIES` in its JSON status and `LSEQ_EVIDENCE_EXPORT=PASS` in wrapper output). If any receipt/hash/path/PTS/PNG is missing, stop and preserve all artifacts. Do not rerun capture.

## Residuals

Source colorimetry remains UNDECLARED; no BT.709 assumption or color transform. The synthetic resampler qualification gate is separate from the operator's 6/6 real-sequence review. Source Closure V2 remains an immutable historical 116 PASS/2 PENDING/0 FAIL receipt until a new reconciliation is issued.

## Next

Challenge and Drill read-only evidence/source preparation, then separately scoped runtime readbacks. No Godot/media without exact one-shot TEST_ONLY approvals. LSEQ itself is closed; do not repeat.
