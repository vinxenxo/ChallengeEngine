# C11-E E6 phase ledger — V68 — 2026-12-02

## Latest Challenge visual route delta

| Item | Result | Interpretation |
|---|---|---|
| V1.7.1 direct install | PASS, 18/18 ADD_ONLY | Exact postimages, no copy/stage |
| V1.7.1 external install audit | PASS_READ_ONLY | 18/18 postimages, 24/24 protected pins |
| V1.7.1 unit suite | 31/31 PASS | Tests did not cover route-pin argument ordering |
| V1.7.1 helper | BLOCKED, exit 2 | Reversed tuple/API positional argument order; no helper output marker or route reports |
| V1.7.1 helper one-shot guard | CONSUMED | Never rerun V1.7.1 helper |
| V1.7.2 package tests | 33/33 PASS in build validation | Includes explicit route/execution pin order and fail-closed tests; active checkout test run pending |
| V1.7.2 active install/helper | PENDING | New one-shot guard and V2 output root; TEST_ONLY only |

## Root cause

Pin declarations are `(relative_path, expected_bytes, expected_sha256)`. `verify_file` accepts `(root, relative_path, expected_sha256, expected_bytes)`. V1.7.1 reversed the tuple fields at the route-source precheck for both `ROUTE_PINS` and `EXECUTION_ROUTE_PINS`, and repeated the same error in the route-source post-write rehash. This produced `SOURCE_BYTES_MISMATCH:<path>:2260:<sha-string>` while size 2260 itself matched the snapshot D1.1 source.

## Evidence boundaries

No V1.7.1 helper project artifacts were emitted because the exception occurred before marker creation. V1.7.2 does not modify any existing source file or protected pin. D1.1, D1.5 and D1.7 are repackaged as unchanged source evidence only.

## Global state

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. No Godot, QImage, pixel capture, audio generation/playback, FFmpeg/FFprobe, mux, encode, media, BatchId or dispatch.
