# LSEQV5 — Loop full-timebase repair and re-entry runbook — 2026-11-24

## Verified starting point

L4 visual frame-zero compositions accepted 6/6. LSEQV3 installed on Windows PowerShell 5.1 with 39/39 tests on Python 3.13.14, 16 additions and zero replacements. Godot executable pin verified at 179,589,128 bytes and SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. None of this is repeated here.

## Incident chain

1. Runner V1 stopped before authorization verification/consumption and before Godot/QImage because it read flat `capture_script_sha256`; the manifest schema is nested under `capture_script.sha256/bytes`. V4 runner repairs that lookup; test 40 locks it.
2. V4 installer stopped before destination preflight or checkout writes because its QImage expected digest had a one-character typo. Canonical module: 6,483 bytes, SHA `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`.
3. Static review also found V4's null `File.Replace` backup path and two missing test fixtures (`CaptureLoopFullSequence.gd`, authorization template). These are addressed in V5 before the next Windows attempt; they were not additional observed runtime failures.

## V5 contents and exact limited validation

- 12 declared payload operations: four REPLACE_EXACT and eight ADD_ONLY documentation/prompt files.
- Four package root entries: installer, README, and two package-only fixtures. The fixtures are SHA-verified but never installed into the active checkout.
- Tests 40–42 only. Test 40 validates nested capture-script manifest lookup; test 41 compares installer QImage hash/bytes with runner constants; test 42 rejects null File.Replace backup and requires the atomic preflight marker. Accepted tests 1–39 and L4 are not repeated.
- Six-check disposable `File.Replace`/backup/move/cleanup preflight in `%TEMP%` before any checkout write.
- Six predecessor anchors: frozen C11-C, D4.8 V2, QImage module, L4 acceptance record, 59-member project closure manifest and Loop source closure receipt.
- Four exact replacements and eight documentation/prompt additions. Six preimages/auth files archived. Distinct V5 receipt and sidecar.

## Install

Download LSEQV5.zip and `LSEQV5.zip.sha256` to Downloads, verify the ZIP SHA exactly as printed with the package, extract to a fresh `%TEMP%\LSEQV5` folder, then invoke `I.ps1` under Windows PowerShell 5.1 with `ProjectRoot`, `PackageRoot` and Python 3.13.14 executable. Never extract over the active checkout. Accept only: `POWERSHELL_5_1_AST_PARSE=PASS/LSEQV5_INSTALLER`, package 12/12 and root 4/4, package-only fixtures verified, six anchors PASS, tests 3/3, atomic I/O 6/6, destination preflight, exact replacement/add-only counts, `LSEQV5_REPAIR=PASS`, receipt/sidecar PASS and protected anchors unchanged.

The installer archives old authorization SHA `f9758af2554b5d7e2abe805e81004c2c7f5302cf49a44d68cd9180a797071656` and its sidecar with exact V3 preimages. It invalidates that authorization because policy/manifest pins changed. Do not reuse it. If the installer fails before writes, preserve its log; if it fails after writes, preserve receipt/journal/archive and do not rerun until exact postimages and transaction state are reconciled.

## After V5 installation

Use the fresh policy/manifest hashes printed by the installer; run the approval gate once, enter both exact approvals, operator identity and exact final consent. Then run the sequence runner once, not twice. It targets six Loop selectors, 3,990 source PNGs and 3,990 QImage PNGs; at most two Godot processes; minimum 32 GiB free. No MP4 decode, FFmpeg, FFprobe, audio, mux, dispatch, BatchId, Smoke18 authorization or release is included.

If a consumed marker appears, never rerun the authorization. Preserve all partial outputs/logs. Review all six receipts, 3,990-frame cardinality, 30fps, time base 1/15360, PTS step 512, frame order/index, source/composite hashes, exact L4 frame-zero parity and human full-sequence visuals. Do not call any Smoke18 row accepted based on PNG sequence alone.
