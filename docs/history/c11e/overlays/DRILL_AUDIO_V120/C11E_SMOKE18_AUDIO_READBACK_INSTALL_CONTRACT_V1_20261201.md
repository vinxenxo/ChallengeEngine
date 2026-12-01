# Smoke18 Audio Source Readback Overlay V1.2.0 — Direct Install Contract

## Target

Only `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` is permitted. This package installs fifteen declared ADD_ONLY payloads. The ZIP is read and hashed directly; payload contents are streamed to declared destinations only after receipt-bound approval.

## Mandatory prohibitions

- Full checkout copy, clone, mirror, staging checkout, `robocopy`, or project snapshot extraction: forbidden.
- No Git/HEAD/status/branch checks.
- No overwrite or replace. Every payload destination must be absent at Verify and immediately before Apply. A collision stops the operation.
- No destination temp path may exceed 220 characters. Atomic `.GUID.tmp` writes remain inside the active checkout and are moved to final destinations only on success.
- No active Apply based solely on a preflight receipt. Apply requires a separate exact token bound to archive SHA, exact active root and preflight receipt SHA.
- Rollback is separate and requires an independently bound token; only exact postimages owned by this install run may be removed.

## Direct Verify

Use native Windows PowerShell 5.1. Verify parses the current script AST, validates ZIP + sidecar + every member/payload digest, checks nine protected source pins and all fifteen absent destinations/parents/path budgets directly against the active checkout. It writes only a preflight receipt and sidecar outside the checkout. It creates no project files.

## Direct Apply

Apply is allowed only after the operator has reviewed a PASS direct Verify receipt for this exact archive and explicitly approved the token template:

`AUTHORIZE_C11E_SMOKE18_DRILL_AUDIO_READBACK_DIRECT_ACTIVE_ADD_ONLY_V1_2_0|<archive_sha256>|C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS|<preflight_receipt_sha256>`

The installer rechecks pins and all absent destination preimages immediately before the first write. It writes only the fifteen declared payloads to the single active checkout and emits an external plan/receipt/sidecars. It does not create any second checkout or stage.

## Rollback

Separate token template:

`AUTHORIZE_C11E_SMOKE18_DRILL_AUDIO_READBACK_DIRECT_ACTIVE_ROLLBACK_V1_2_0|<install_receipt_sha256>|C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

Rollback removes only files recorded as created by that exact run when their current SHA-256 still equals the recorded postimage; it removes only empty directories created by the run.

## Package and execution boundary

The package includes the versioned installer, executable, tests, README, compliance record, authority, roadmap, index, phase ledger, contracts and continuity prompts. The installer member name is `C11E_SMOKE18_AUDIO_SOURCE_READBACK_DIRECT_INSTALLER_V1_2_0_20261201.ps1`.

No audio/video media, source assets, WAVs, MP4s, or snapshots are packaged as payloads. The next Python gate only reads existing WAV and evidence files and writes JSON evidence under `artifacts/tests`; it performs no playback, generation, encode, mux, FFmpeg/FFprobe/Godot invocation or dispatch.
