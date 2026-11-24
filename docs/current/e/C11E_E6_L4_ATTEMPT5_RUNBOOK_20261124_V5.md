# C11E E6 L4 — Attempt 5 Pin Correction V3 Runbook

Date: 2026-11-24

## Status

Attempt 5 Pin Correction V2 installer stopped at `PREDECESSOR_BYTES_MISMATCH` for the frozen C11-C manifest. This was a PowerShell implementation bug: `[Nullable[long]]$Bytes` was read through `.Value`. V3 uses a plain `[long]$Bytes=-1` sentinel and compares the actual file length directly. It keeps the same frozen manifest SHA and byte count; it does not alter C11-C.

## Installation

Use `INSTALL_C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V3.ps1`. It validates Windows PowerShell 5.1 AST, Python 3.13.14, PySide6 6.11.2, exact frozen/predecessor pins, runtime log semantics, nine transitive C11-C dependencies, package manifest and focused tests. It is ADD_ONLY and does not launch Godot or create authorization. The installer requires the Attempt 5 auth target to be absent.

Expected pin helper: `[long]$Bytes=-1`, with `-1` meaning no byte predicate. The C11-C freeze manifest is still pinned to bytes `796318`, SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. Do not edit or normalize it.

## Execution after successful install

Runner: `tools/c11d/d9/RUN_C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V3.ps1`. The runner and adapter are new ADD_ONLY V3 paths. The adapter pins the Attempt 5 capture harness at 16,278 bytes, SHA-256 `80e03f99f98bb8a4f14a1800dcf05bcf7b523df4a87f01c0b62e1b076c787c1e`, checks V4 policy/manifest exact hashes, verifies the 59-resource closure and performs deterministic executor patch checks before creating the authorization record.

Prompts:
- Acknowledge installer false byte mismatch: `ACKNOWLEDGE_ATTEMPT_5_PIN_CORRECTION_V2_INSTALLER_NULLABLE_LONG_FALSE_MISMATCH_BEFORE_PAYLOAD_COPY`
- Operator: `Vicente`
- Policy V4: `APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`
- Manifest V4: `APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`
- Fresh consent: `AUTHORIZE_ATTEMPT_5_PIN_CORRECTION_V3_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY`

Type tokens without leading/trailing whitespace. The V3 runner re-requests exact approvals and consent; prior prompt entries do not silently carry forward.

## Scope

Six Loop selector frame-zero captures and six QImage compositions only. Import headless; capture Windows DisplayServer + GL Compatibility + Dummy audio. No full-duration render, audio, FFmpeg, FFprobe, mux, dispatch, BatchId, Smoke18 execution or release. Any post-launch failure is a one-shot stop; preserve authorization and partial evidence; no retry.
