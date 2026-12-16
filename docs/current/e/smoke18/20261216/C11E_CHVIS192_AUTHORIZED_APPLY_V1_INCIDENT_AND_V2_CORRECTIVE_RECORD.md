# CHVIS192 authorized APPLY V1 — incident and corrective record V1

**Date:** 16 December 2026. **Iteration:** `C11E-CHVIS192-G4-AUTHORIZED-APPLY-V1-INCIDENT-AND-V2-CORRECTION`.

## 1. Operator-observed result

The operator verified both external V1 artifacts and their sidecars:

- ZIP SHA-256: `3be97c4af19320d61341f721e56edf1b0f2bda280f8a572aede0798b1dde13cb`.
- Installer SHA-256: `2683671d396ed4dc2d2c7d7e62073281838bf4fa66d6119170ec01e63fe35090`.
- PowerShell 5.1 native parser accepted the V1 installer; execution reached P13 approval record 001.
- Both `-ValidateOnly` and the attempted `-Apply` stopped at `P13_APPROVAL_PAYLOAD_HASH_MISMATCH: 001`.
- No V1 success status, committed receipt, transaction journal, or payload postimage was produced by those attempts.

The previously printed `$ValidateOutput` was stale data retained from the successful V4 command. In Windows PowerShell, an assignment whose right-hand side throws does not replace the previous variable value. Therefore the downstream test against `$ValidateOutput` was not valid evidence for CHVIS192 V1. This was an additional defect in the supplied operator command guard.

## 2. Proven root cause

The package payload manifest stores `RelativePath` keys with forward slashes, e.g.:

`artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3/CH192_F1A69E6DDED9204903F32E07DCB8DE43/P13_BINDING_APPROVAL_001.json`

The V1 installer built `$approvalFileRel` by appending a backslash to `$ExpectedRunRel`, and used that mixed-separator string as a hashtable key in `$payloadByPath`. As a result, `ContainsKey` returned false even though the approval payload existed and its SHA was correct. The combined condition reported the misleading generic `P13_APPROVAL_PAYLOAD_HASH_MISMATCH`.

Independent package inspection confirmed all 18 approval payloads, their register hashes, their G4-manifest pins, and their `.sha256` sidecars match byte-for-byte (18/18).

## 3. Failure stage and write boundary

The exception occurs during read-only package cross-binding, before live source-pin completion, destination planning, transaction journal creation, directory creation, temp-file creation, or payload installation. Consequently the two reported V1 invocations did not reach the install transaction and did not invoke Godot, QImage, FFmpeg or audio processing. V4 remains the previously committed, verified predecessor. The CHVIS191 incident remains unchanged.

This statement is limited to the exact V1 installer control flow and the reported failure stage; the operator still retains the active checkout as the execution authority.

## 4. Corrective V2 controls

V2:

1. Builds the approval payload key with the same forward-slash convention used by the package manifest.
2. Requires the register's approval leaf name to equal the ordinal-specific `P13_BINDING_APPROVAL_NNN.json` name.
3. Cross-checks each record against the matching G4 manifest approval pin (path, payload SHA and sidecar SHA).
4. Separates `P13_APPROVAL_PAYLOAD_MISSING`, `P13_APPROVAL_PAYLOAD_HASH_MISMATCH`, and sidecar failures, so a missing key cannot masquerade as a byte mismatch.
5. Adds a regression test that inspects the exact installer source and verifies the normalization contract.
6. Clears output variables and catches installer exceptions in the operator's ValidateOnly command before inspecting a success marker. A stale variable can no longer satisfy the gate.

The P13 and P14 source records and the final G4 manifest are unchanged. The P14 one-shot authorization has not been consumed. V2 is a corrective installer/package build, not a new runtime run and not a same-run G4 retry.

## 5. Re-entry and current disposition

- V1 installer: `FAILED_CLOSED_BEFORE_TRANSACTION`; do not reuse.
- V1 ZIP: retained as historical failed delivery input; do not pair with any other installer.
- V2 installer + V2 ZIP: exact pair only; run `-ValidateOnly`, then two ADD_ONLY Apply passes directly on the same active checkout only after that gate succeeds.
- If V2 validation fails, stop and preserve output. Do not execute Apply on a failed or stale PASS variable.
- G4 `--preflight-only` and one-shot `--execute` remain downstream of successful V2 installation and installed-state tests.
- CHVIS191 remains `FAILED_STOP_FIRST_FAILURE_NO_RETRY`; preserve all incident files and its consumed authorization.

## 6. Governance

`E6_ACCEPTED=0/18`; G4 one-shot authorized but **not started**; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. Scope remains visual-only: 18 rows, 18 Challenge processes, 3,990 Loop compositions, 4,380 Drill compositions, 8,370 total compositions and 306 review PNGs. No audio, WAV mutation, D3, FFprobe, mux, encode, dispatch, or release.
