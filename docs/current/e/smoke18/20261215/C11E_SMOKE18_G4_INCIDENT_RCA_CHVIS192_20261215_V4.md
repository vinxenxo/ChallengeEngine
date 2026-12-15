# C11-E Smoke18 — G4 incident RCA and CHVIS192 APPLY V4 transaction rebuild

**Checkpoint:** 15 December 2026. **Disposition:** CHVIS191 failure isolated; CHVIS192 controller correction prepared; APPLY V1/V2/V3 validation incidents diagnosed; APPLY V4 rebuilt as one coherent transaction implementation; target Windows execution pending.

## 1. CHVIS191 G4 root cause — closed diagnostically

CHVIS191 G4 manifest SHA `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b`; run `CHVIS191PREP_20261215T164800Z_8D3F2B1A`. G4 preflight passed. Challenge invocation 1 launched Godot and exited 2 before runtime capture:

`CHVIS190_PRE_RUNTIME_BLOCK=GODOT_VERSION_AUTHORIZATION_MISMATCH`

Godot's banner included the abbreviated Git hash, whereas `Engine.get_version_info().string` excludes it. The controller compared different representations. The API exposes the Git hash separately. No capture, Loop, Drill, QImage, FFmpeg or audio work began. `completed_stages=[]`; same-run retry prohibited.

CHVIS192 corrects the identity contract: `string=4.7.1.stable.mono.official`, `.hash` begins `a13da4feb`, and full executable SHA remains `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. The CHVIS192 scene is included directly in each P13 process argv; no late rewrite.

## 2. APPLY V1: signed ZIP attributes — closed

V1 `-ValidateOnly` failed because `ZipArchiveEntry.ExternalAttributes` is a signed Int32 and value `-2119958528` was directly cast to UInt32. This failed during central-directory inspection, before destination planning and before any mutation. V1 was never applied.

## 3. APPLY V2: sidecar temporary path exceeded 220 — closed

V2 used the correct byte-preserving Int32→UInt32 conversion and retained symlink mode `0xA000` rejection. It then failed in `-ValidateOnly` at control-path planning because it generated the temporary path by appending `.tmp` to the journal sidecar name:

`...\CHVIS192_APPLY_TRANSACTION_JOURNAL_V1.json.sha256.tmp`

The full absolute path measured 222 characters against the 220-character contract. This occurred before the `ValidateOnly` return, before `Ensure-SafeDirectory`, before the journal write and before any project mutation. No V2 Apply pass or transaction journal was created by this attempt. Do not retry V2.

## 4. APPLY V3: protected-anchor transcription failure — closed

V3 `-ValidateOnly` stopped at `PROTECTED_ANCHOR_PIN_IDENTITY_INVALID`, before destination preflight completed and before any checkout write. The independently curated V5 row-identity reconciliation record carries both a historical `superseded_transcription` value (65 characters) and a corrected `verified_sha256` value (64 characters). The V3 builder selected the former for its manifest; its build test repeated the same incorrect literal, so its 35/35 PASS was not an independent oracle. This is a package/test construction defect, not evidence that the D4.8 anchor changed. The V3 test suite's 35/35 result must not be cited as independent verification of the D4.8 anchor.

The canonical D4.8 SHA is `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (64 lowercase hex characters; 12,996 bytes). It is sourced from `authority_pin_correction.verified_sha256` and cross-checked against both `source_rebind_verification.protected_anchors.expected_sha256` and `.actual_sha256`. The superseded transcription is explicitly rejected. V3 was never applied.

## 5. APPLY V4: unified transaction and independent anchor contract

V4 is rebuilt from the complete V2 source package, not patched from V3. The V5 reconciliation record is the independent D4.8 oracle at build time. Its source SHA, source field name, verified hash, byte count and rejected superseded transcription are recorded in the package manifest and build report. Installer, manifest and target installed-state test are generated from that oracle and cross-checked against one another before packaging.

Control paths are precomputed once and the identical variables are used both for preflight and for file writes:

| Control | Target | Same-directory temp |
|---|---|---|
| Journal | `CHVIS192_APPLY_TRANSACTION_JOURNAL_V1.json` | `.c192ctl_001.tmp` |
| Journal sidecar | journal `.sha256` | `.c192ctl_002.tmp` |
| Outcome | `CHVIS192_APPLY_TRANSACTION_OUTCOME_V1.json` | `.c192ctl_003.tmp` |
| Outcome sidecar | outcome `.sha256` | `.c192ctl_004.tmp` |
| Install receipt | `CHVIS192_APPLY_INSTALL_RECEIPT_V1.json` | `.c192_123.tmp` |
| Receipt sidecar | receipt `.sha256` | `.c192_124.tmp` |

The exact paths are checked in preflight; a single helper constructs the paths, and no `.json.sha256.tmp` suffix is formed. ZIP entry attributes remain bit-preserving and symlink rejection remains active. ADD_ONLY file temps retain `.c192_NNN.tmp` in each target's directory, with `CreateNew`, `Flush(true)`, byte count/hash verification and atomic same-directory `File.Move`.

V4 has 122 payloads (the 120 prior verified CHVIS192 payloads plus the installed-state audit test). The transaction journal is written durably before payload mutation. Rollback removes only transaction-owned exact size+SHA postimages/temps; divergent or reparse objects are preserved. Empty directories are retained. The second Apply verifies the first receipt, journal, sidecars and all 122 installed postimages before reporting idempotence.

## 6. Direct active-checkout verification — no clone

Per the operator's clarification and C-branch precedent, the test sequence runs on the real active checkout:

- `-ValidateOnly`: read-only; exact package/member/pin/anchor/incident/path/reparse/collision preflight; zero writes.
- Apply pass 1: writes the actual 122 ADD_ONLY payloads and transaction records into active checkout.
- Apply pass 2: reuses same installer and exact ZIP; verifies receipt/journal and 122 postimages, reports zero new files, performs no payload writes.
- Installed-state test: reads the actual ZIP/manifest, journal, install receipt, 122 payloads, 32 source pins, 2 anchors and preserved CHVIS191 evidence.

No checkout clone, full copy or staged checkout is created. V4 does not claim native PowerShell AST, two Apply passes or installed-state tests until the operator supplies the target results.

## 7. Authority and remaining scope

CHVIS191 consumed state and first runtime authorization/log remain immutable evidence. CHVIS192 has 18 pending P13 candidates; no P13 approvals, P14 or G4 authorization. G4 remains visual-only and no Godot/QImage/FFmpeg/audio process is started by APPLY V4. `E6_ACCEPTED=0/18`; G5 not authorized; release authority NONE. C11-C, D4.8, core audio, timeline, RNG, canonical seeds and WAV bytes remain untouched.
