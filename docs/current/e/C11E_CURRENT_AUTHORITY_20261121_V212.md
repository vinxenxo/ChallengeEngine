# C11-E current authority — 2026-11-21 V212

## Active gate

E6 L4 six-selector capture is at a corrected execution-overlay handoff. V1.6 installation and its 134/134 focused tests were observed PASS, but its read-only auditor failed because it referenced the wrong L3 receipt leaf. The actual L3 writer emits `C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json` (SHA-256 `da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52`). V1.7 restores this exact filename and creates a project-closure handoff for the new executor.

The V1 executor is TEST_ONLY and remains hash-approval gated. It requires a separate operator authorization record approving both successor-policy SHA-256 `947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867` and execution-manifest SHA-256 `c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701`. The supplied template is PENDING and does not authorize execution.

## Execution boundary

After approvals, the executor is limited to six ordered Loop selector frame-zero captures and six QImage compositions. Maximum two Godot processes; QImage in-process. No full-duration video, historical MP4 decode, color transform, audio/music, FFmpeg/FFprobe, mux, production renderer, dispatch, BatchId, Smoke18 execution, E6 acceptance or release.

C11-C baseline remains immutable at SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. D4.8 V2 remains immutable/BLOCKED at SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. `GIT_CHECKS=SKIPPED`; `COMMITS=OPERATOR_MANAGED`; source pins enforced. Renderer/media/dispatch OFF outside the narrow approved TEST_ONLY process. `E6_ACCEPTED=0`; `RELEASE_AUTHORITY=NONE`.
