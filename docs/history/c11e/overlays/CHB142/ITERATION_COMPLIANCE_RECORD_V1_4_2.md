# Iteration compliance record — C11-E Smoke18 Challenge binding V1.4.2 — 2026-12-01

## Correction from V1.4.0

V1.4.0 Verify was blocked by a one-character typo in the manifest SHA-256 for Matrix V4. The active checkout readback and verified snapshot both resolve to `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7` (151,984 bytes). The semantic readback also confirmed 18/18 row identity hashes, matching stored/recomputed/reference root `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`, and `matrix_frozen=false`. The V1.4.0 Verify stopped before writes; V1.4.2 fixes the manifest plus two companion JSON references. The helper implementation and Matrix source file are unchanged.

## Delivered

- D-owned read-only PREPARE_ONLY reconciler for six Challenge rows / 18 nested probes.
- Direct-only ADD_ONLY installer bound to one active checkout; no full checkout copy, clone, mirror, staging or Robocopy.
- Authority, roadmap, phase ledger, gap matrix, contract, receipt schema, Loop decision template, README and all continuity prompts are payloads inside the ZIP.

## Build validation

- Python compile: PASS.
- Focused unit tests: 23/23 PASS.
- Selected-snapshot integration fixture: PASS — 6 rows, 18 nested probes, 6 logical visual source slots, 54 source files, 38 G2 logs and 18/18 Matrix row identities. This is build-fixture validation only, not a live Windows checkout result.
- Optional missing historical source sidecars: recorded; no sidecar synthesized. Present mismatching sidecar: test rejects.
- Installer contract checked at build time: 9 pins (all 9 resolved against the snapshot), 16 ADD_ONLY payloads, unique destinations, 220-char temporary path bound, direct active checkout only. Matrix pin exact bytes/SHA checked against snapshot and operator readback.
- ZIP member SHA/CRC verification and sidecar: performed at package build.

- V1.4.2 ZIP/sidecar, archive-member SHA/CRC, manifest cardinality, safe relative paths, payload destination uniqueness, and max temporary-path bound are checked by the build validation.

## Not executed by the build environment

- Native PowerShell 5.1 AST: pending target Windows Verify.
- Active-checkout V1.4.2 Verify/Apply: pending operator; live destination collision preflight is not known to the build environment.
- Live Challenge binding helper: pending active checkout; the 1-Dec snapshot/selected-fixture integration is not a substitute for live path/hash readback.
- No active checkout writes by build environment.
- No Git checks.
- No Godot, FFmpeg, FFprobe, D3 engine invocation, audio generation/playback, mux, encoding, media creation, BatchId, dispatch or production release.

## Governance

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.


## V1.4.2 correction

V1.4.1 was installed after live direct Verify. Its 16 postimages and 9 protected source pins were rehashed successfully. The first V1.4.1 helper run stopped before output writes because its component-count predicate classified the 54 present optional sidecars as mandatory content files (108 PASS records, 0 absent). V1.4.2 introduces a new helper and new tests as ADD_ONLY destinations; it does not replace V1.4.1 files. Content and sidecar categories are counted separately with explicit exact cardinality and allowed-status checks. Native PowerShell 5.1 live Verify/Apply for V1.4.2 remains pending operator execution.
