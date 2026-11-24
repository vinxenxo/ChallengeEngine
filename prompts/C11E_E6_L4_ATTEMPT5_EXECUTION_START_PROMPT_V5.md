# C11E E6 L4 — Attempt 5 Pin Correction V3 execution prompt

Continue from active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Active checkout is authoritative; ZIPs are read-only. Do not run Git checks. Operator manages commits. Preserve frozen C11-C manifest and D4.8 V2.

Attempt 5 Pin Correction V2 installer failed before copy because its `Assert-Pin` used `[Nullable[long]]$Bytes` and then `$Bytes.Value`. Replace that helper with `[long]$Bytes=-1` and direct comparison. The expected canonical C11-C manifest is 796318 bytes, SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. Do not alter it.

Install `C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V3_20261124.zip` with its own installer. It adds new V3 adapter and runner paths; ADD_ONLY, no overwrite, no Godot, no authorization during installation. Expect 25 focused tests.

After successful installation, use runner `tools/c11d/d9/RUN_C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V3.ps1`. Responses, exact and with no surrounding spaces:
- `ACKNOWLEDGE_ATTEMPT_5_PIN_CORRECTION_V2_INSTALLER_NULLABLE_LONG_FALSE_MISMATCH_BEFORE_PAYLOAD_COPY`
- `Vicente`
- `APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`
- `APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`
- `AUTHORIZE_ATTEMPT_5_PIN_CORRECTION_V3_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY`

Scope: six Loop frame-zero captures + six QImage compositions. Import headless; capture Windows GL Compatibility; Dummy audio. No full-duration render, no audio/mux/FFmpeg/FFprobe/dispatch/BatchId/Smoke18/release. Stop on first failure and preserve all evidence; no retries.
