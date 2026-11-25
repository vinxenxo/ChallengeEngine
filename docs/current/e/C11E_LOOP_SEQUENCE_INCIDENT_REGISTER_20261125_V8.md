# C11-E Loop Sequence Incident Register — V8 — 2026-11-25

## Runtime incident

`LSEQFULLTIMEBASEV1_20261124T212607Z_F998EB70`: Godot resource import PASS/exit 0; capture process exit 1, GDScript could not infer `source_rgb24` type at line 260; 0 PNG, 0 QImage. Godot startup reached Windows GL Compatibility. Failure is GDScript typing, not proven graphics-driver failure. GDScript now explicitly types the duplicate as `Image`, guards null/empty, converts to RGB8, and types source data as `PackedByteArray`.

## Authorization

The one-shot authorization `ec795dc7241be0d250c21ece3a2b50d144ca58f97bac93875cbf5e87965dd8e1` was consumed by the failed capture attempt; it cannot be reused. A later LSEQV8 install archives this record, sidecar and consumption marker. New policy/manifest exact approvals required.

## Package incidents

V6 installer failure was due to a malformed package digest (62 hex characters) for the unchanged 12,539-byte execution manifest (`834cf160...a76ae9e0`). V7 candidate also had internal operation/member/test count errors and a broken runbook expectation; it was not installed. V8 verifies 64-hex digest width and package cardinality in independent tests.

## Outstanding source predicates

Source Closure V2: 116 PASS / 2 PENDING / 0 FAIL; L2 false. Colorimetry UNDECLARED (no BT.709 assumption), operator/resampler review pending. Real RGB24 buffers must be produced and revalidated; PNG output alone does not close source closure or Smoke18.
