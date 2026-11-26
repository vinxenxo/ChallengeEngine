# C11-E E6 Challenge empty-value SHA-256 repair V3 — runbook

**Date:** 2026-11-26. **Active checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

## Defect and source correction

Runtime `E6CHALLENGERB_20261126T124713Z_DC4CA2DC` imported Godot (50.758s; 7/7 classes), launched `CHALLENGE_001_A`, then failed on five zero-length `HashingContext.update()` calls. The real envelope SHA `be8ef0d780cf2a886473953d14b9d13603f4f1df220c1461919c952cdc1ae802` proves the five empty fields are intentional and have the correct SHA-256(empty); the CTA hash is also valid.

One exact source path: `tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd`.
- preimage: `eba81fff4c24ca75033c8f963665df1961136046c41fee0e88681fe55a631203` / 26,367 bytes
- postimage: `c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc` / 26,627 bytes

`_sha256_bytes()` returns the standard SHA-256(empty) digest before `HashingContext.update()`. Nonempty hashing is unchanged. The per-field `value_sha256` comparison is not bypassed. Nine focused tests verify helper ordering/digest, nonempty path, UTF-8 delegation, mandatory comparison, and the archived real fixture.

## Installer incident isolation

- V1 stopped before writes on an ADD_ONLY documentation collision.
- V2 correctly staged and passed all nine Python regressions, then failed during the transaction at `INSTALL.ps1:220`: `[IO.File]::Replace($TempPath,$Row.destination,$null,$true)`. The empty/null backup file path is rejected by .NET as an invalid path.
- The Consumer stayed at preimage. The V2 catch attempts to roll back exact ADD_ONLY postimages, but there was no per-row rollback receipt; V3 preflights every destination afresh.
- Because the operator pasted the old orchestration sequence directly into an interactive shell, later commands still ran after a `throw`; PREPARE_ONLY run `E6CDPREP_20261126T153314Z_FC3795F6` used the unchanged preimage. Its manifest `fe585fe688458211c05c834286426ae56a406dd48a15c106856aefd6e70b44fe` and policy are retired. Never approve or launch from that run.

## V3 transaction correction

`File.Replace` now receives a unique same-directory backup path. Installer verifies backup SHA/length equals the manifest preimage. On transaction error it restores that backup (and verifies the restored preimage) while removing only exact ADD_ONLY files created in this transaction. On success it verifies all postimages and immutable authorities, writes the install receipt and sidecar, then removes the backup. No null backup path is used.

## Single safe execution entry point

Extract the package outside the checkout to a new TEMP folder. Then invoke `RUN_INSTALL_AND_PREPARE.ps1` as one PowerShell 5.1 script. It:

1. Runs installer in a child PowerShell process with separate stdout/stderr and checks actual exit code.
2. Requires transaction/status markers, actual Consumer postimage SHA, V3 install receipt + sidecar and 9/9 regression receipt.
3. Only after these pass, invokes the existing Challenge+Drill PREPARE_ONLY runner once.
4. Parses stdout as exact line-based key/value records; verifies fresh policy/manifest file hashes and sidecars, report and evidence ZIP, 12 `source_dependency_pins`, and exactly one Consumer pin to the postimage SHA.
5. Exits nonzero immediately on any failure. It does not emit a PASS marker on a failed child process.

No user-level authorization gate is invoked, no authorization marker is created or consumed, and no Godot/media/FFmpeg/FFprobe/audio/mux/renderer/dispatch is run.

## After V3 passes

Only then generate a fresh approval/launch wrapper bound to the output policy/manifest paths and SHA values. Require explicit exact approvals and a new one-shot TEST_ONLY authorization. The previous authorization `CHALAUTH_20261126T124709Z_22DD98C1` is consumed and retired. Launch exactly one editor import +18 sequential Challenge no-media probes, one at a time, 300s per process, stop on first failure; capture stdout/stderr separately and validate process exit, report, receipt and evidence ZIP.

## Smoke18 remains the destination

Exactly 18 top-level rows: 6 Challenge, 6 Loop, 6 Drill. Challenge A/B/C are nested probes. After Challenge readback, complete G0 Loop compact evidence export and G1 Drill reuse qualification without regenerating accepted media, freeze the exact matrix, then obtain separate A/V authorization. E7 99 provisional; CH_008/009 held at 11s vs 12s. E6 accepted 0; Smoke18 false; release authority NONE.
