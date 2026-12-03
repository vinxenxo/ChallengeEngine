# C11-E E6 phase ledger — V70 — 2026-12-02

## Latest Challenge visual route delta

| Item | Result | Interpretation |
|---|---|---|
| V1.7.1 direct install | PASS, 18/18 ADD_ONLY | Exact postimages, no copy/stage |
| V1.7.1 external install audit | PASS_READ_ONLY | 18/18 postimages, 24/24 protected pins |
| V1.7.1 unit suite | 31/31 PASS | Tests did not cover route-pin argument ordering |
| V1.7.1 helper | BLOCKED, exit 2 | Reversed tuple/API positional argument order; no helper output marker or route reports |
| V1.7.1 helper one-shot guard | CONSUMED | Never rerun V1.7.1 helper |
| V1.7.2 package tests | 33/33 PASS in active checkout | Test guard consumed; never repeat |
| V1.7.2 active install/helper | Apply 18/18 PASS; helper exit 0 | Output-root V1/V2 mismatch reconciled; both guards consumed; never repeat |

## Root cause

Pin declarations are `(relative_path, expected_bytes, expected_sha256)`. `verify_file` accepts `(root, relative_path, expected_sha256, expected_bytes)`. V1.7.1 reversed the tuple fields at the route-source precheck for both `ROUTE_PINS` and `EXECUTION_ROUTE_PINS`, and repeated the same error in the route-source post-write rehash. This produced `SOURCE_BYTES_MISMATCH:<path>:2260:<sha-string>` while size 2260 itself matched the snapshot D1.1 source.

## Evidence boundaries

No V1.7.1 helper project artifacts were emitted because the exception occurred before marker creation. V1.7.2 does not modify any existing source file or protected pin. D1.1, D1.5 and D1.7 are repackaged as unchanged source evidence only.

## Global state

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. No Godot, QImage, pixel capture, audio generation/playback, FFmpeg/FFprobe, mux, encode, media, BatchId or dispatch.


## V1.7.2 output-path reconciliation

| Item | Result | Interpretation |
|---|---|---|
| V1.7.2 direct Verify | PASS_READ_ONLY | 24/24 pins; 18/18 absent destinations; no mutation |
| V1.7.2 direct Apply | PASS_ADD_ONLY, 18/18 | 18 postimages and 24 protected pins rehashed; no copy/staging/clone |
| V1.7.2 tests | 33/33 PASS | Active Python 3.13 tests; external test guard consumed |
| V1.7.2 helper | Exit 0 | Static outputs emitted under V1 root; helper guard consumed |
| Post-run route audit | BLOCKED by package path mismatch | Helper declared V1, contract/runner expected V2 |
| Recovery audit | PASS_EXISTING_OUTPUTS_RECONCILED_NO_RERUN | 3/3 report artifacts/sidecars/links; 16/16 sources; 18 instances; 117 samples |
| V1.7.2 guards | 2/2 consumed | Never repeat tests/helper |
| V1.7.3 | BLOCKED_BEFORE_APPLY | Installer Verify found one different-content V2 design-doc collision; scan verified 17 absent / 1 collision; no tests/helper/guards |
| V1.7.4 | PREPARED | Preserve existing V2 design doc; add the new design at V3 path; use exact V1.7.3 scan receipt and fresh 18/18 preflight |

Recovery run `CHVISROUTEPREP2_20261202T222146Z_319A6F35`; audit SHA `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`; sidecar SHA `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`. The V1.7.2 V1 output is historical evidence and is not moved, renamed or overwritten.


## V1.7.3 read-only destination scan and V1.7.4 disposition

| Item | Result | Interpretation |
|---|---|---|
| V1.7.3 runner AST/package integrity | PASS | 19/19 archive members; 18 payloads; 24 manifest pins |
| V1.7.3 installer Verify | BLOCKED, exit 1 | No Apply; exact existing V2 design-doc path collision |
| Active destination scan | 17 absent / 0 exact / 1 collision | 24/24 protected pins and 19/19 members pass; no checkout mutation |
| Collision preimage | 3,583 bytes / `7a0ea16c9e2e266bfee8ee6159a670a5794f8e45b6331f355450b8043ec0982d` | Preserve existing V2 document |
| V1.7.3 payload | 8,321 bytes / `07fb69074c876103acbd4a64e3fb374d41048f21fb05cdb457a58b947f60f0a0` | Re-publish as V3 filename; do not replace V2 |
| V1.7.3 tests/helper | NOT RUN | Verify stopped before Apply; no guards consumed |
| V1.7.4 | PREPARED | New destination V3; unchanged helper/test V3; fresh native Verify required |

Destination-scan run `CHVIS173DESTSCAN_20261203T035809Z_4A85BD5F`; report SHA `723682c55cf08f6e8e84ab4e252be77bffce70a75d6a93a5b445fba3958edeb6`; sidecar file SHA `2f0761a3ea4516c9565ece8ef7acca8979325f0415ea4c1b42f0500e35fbf27a`. The V1.7.4 runner verifies this receipt and then performs a new full 18-destination preflight.


## V1.8.0 — Challenge visual/editorial/layout/music seam

State: package build / PREPARE_ONLY engineering. Upstream accepted inputs: V1.5.2 six-selector contract (18 probes, 117 frames, 24 pins) and V1.7.4 static route reconciliation. New planner validates upstream evidence and produces future invocation/register outputs only. Expected 18 process descriptors, 234 image captures planned, no Godot/QImage/pixel/audio/D3/media execution. Layout safe areas/CTA/typography/asset-fit and master transform remain unknown. Music BPM and music duration remain null. Editorial remains bound-envelope driven; identity fields are blocked and language is metadata only.

Next evidence: native PowerShell 5.1 AST, external archive/installer/sidecar and manifest validation, live preflight of 18 destinations/24 pins, direct ADD_ONLY receipt, 18 postimage rehash, 24 pin rehash, 43/43 tests, one-shot helper plan/report/receipt/marker audit.
