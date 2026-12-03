# CHVIS174 runner and installer contract — V1 — 2026-12-03

## Predecessor evidence

The runner requires the already-verified V1.7.2 output recovery receipt and the read-only V1.7.3 destination scan JSON plus sidecar. The scan identity is `CHVIS173DESTSCAN_20261203T035809Z_4A85BD5F`, JSON SHA-256 `723682c55cf08f6e8e84ab4e252be77bffce70a75d6a93a5b445fba3958edeb6`, sidecar-file SHA-256 `2f0761a3ea4516c9565ece8ef7acca8979325f0415ea4c1b42f0500e35fbf27a`. It must say 19/19 archive members and 24/24 protected pins PASS, 17 absent, 0 exact and one different-content collision at the V2 pixel-layout design path with the exact preimage/payload hashes in the README and V3 design document. It must record no checkout mutation and no installer/tests/helper/runtime invocation.

V1.7.3 installer Verify stopped before Apply. Consequently V1.7.3 tests/helper did not run and its one-shot guards were not created. Never rerun V1.7.3 as a workaround; use V1.7.4 only.

## Package-input resolution

The V1.7.4 runner can be launched from the Downloads root or a folder beneath Downloads. Before installer invocation it locates the exact archive, archive sidecar, installer and installer sidecar by fixed filename and expected SHA-256, using the Downloads subtree. If a root copy is absent, it copies the unique hash-matching source to Downloads root. It does not overwrite differing root files, accepts no ambiguous duplicate sources, and writes nothing to the active checkout during this input reconciliation. It then verifies sidecar content and all archive member hashes.

## ADD_ONLY collision resolution

V1.7.3 expected an 8,321-byte document at `docs/current/e/smoke18/20261202/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261202_V2.md`, but the active checkout has a different 3,583-byte V2 file. This is a true content collision, not an idempotent install. V1.7.4 preserves the existing V2 file and maps the preserved 8,321-byte V1.7.3 design content plus its V1.7.4 disposition appendix to `docs/current/e/smoke18/20261202/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261202_V3.md`. All other 17 destination paths remain as the audited V1.7.3 manifest paths. The old V2 file is never edited, deleted, moved or overwritten.

The exact V1.7.3 scan receipt is evidence only; it does not authorize an Apply. The V1.7.4 installer performs an independent direct read-only preflight against the active checkout and must return 18/18 absent/addable destinations, 0 exact postimages, 0 collisions and 24/24 exact protected pins. The expected V3 design destination must be one of those absent rows, and the old V2 path must not appear in the payload list. Any new mismatch blocks execution.

## Execution order and one-shot rules

Native Windows PowerShell 5.1 AST parse → package-input hash resolution → V1.7.2 recovery receipt and V1.7.3 collision-scan receipt verification → archive/installer/sidecar/member rehash → direct installer Verify → exact preflight receipt/sidecar audit → explicit `-Apply` direct ADD_ONLY → plan/receipt link audit → 18 postimage rehash → 24 protected pin rehash → fresh V1.7.4 test guard and 36 tests once → fresh helper guard and helper V3 once. Preserve the V1.7.2 V1 output and marker; require the V2 output root absent before helper execution. Do not rerun a stage after its guard has been created.

Helper contract is unchanged from the uninstalled V1.7.3 package: output root `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2`, marker `PREPARE_ONLY_CONSUMPTION_MARKER_V2.json`, run-ID prefix `CHVISROUTEPREP3_`, six rows, 18 nested probes, 18 future consumer instances and 117 sample descriptors. This is static PREPARE_ONLY only.

No Git/HEAD/status/branch, checkout clone/copy/staging/mirror, Robocopy, manual extraction into checkout, Godot, QImage, pixels, renderer, FFmpeg/FFprobe, audio, mux, encode, media files, dispatch or release authority. `E6_ACCEPTED=0/18`, G4 blocked, G5 not authorized and `release_authority=NONE` remain unchanged.
