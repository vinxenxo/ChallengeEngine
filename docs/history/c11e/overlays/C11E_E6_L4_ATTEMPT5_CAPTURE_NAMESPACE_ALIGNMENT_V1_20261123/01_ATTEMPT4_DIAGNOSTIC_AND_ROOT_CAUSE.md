# Attempt 4 incident — output namespace mismatch

Date: 2026-11-23. Status: `BLOCKED_PARTIAL_EVIDENCE_PRESERVED`; no retry.

## Evidence and hashes

- Library evidence archive: `e6_l4_attempt4_transitive_renderer_closure_and_install.zip` (18,388 bytes; CRC PASS).
- Attempt 4 authorization: `b33531a78c724064a5e04222a623c53f88a8774282d77876c434d819f4b2e0f7`.
- Attempt 4 report: `f2929d25d6492bfe75f6a9fe076e2f6964ccb7a78e5a8c7cd41e0a9ff175747c`.
- Attempt 4 receipt: `7d87f3d79e6ae85b48bcdc9c0f9f300d96b8c6daf4339fa785594aef7fa91cd7`.
- Live Godot log: `3c74a10e3c4f0f2f1213f0fccf1e15446acd59105c28cc57f3169accde9a85c6`.
- Stdout: `9a7f34a8bd16608418dfc34a543afc6d706dc5ecc741cc7c1fa9d624e94dc414`.
- Stderr: `1763a3dd675eb139e840b3488759e1f0b80da67bde5b49827caf82d89955f952`.
- Launch record: `ba28d5cc11aec490a97c9af59f8ab33e54f64b79ab8ddefddc107ddce163d377`.
- Project closure manifest: `11f6f2e03ae5e2e8437c24de977a302b7e9b743b312227e9b206b1aecb84f17a`.
- Attempt 4 installer receipt: `03e8a2c91c798b3df337772bd06129aff355779b41df219ce8294d7351d64425`.

## Actual observed sequence

1. Godot 4.7.1 Mono starts the second process.
2. OpenGL 3.3 Compatibility is initialized on Intel Arc; the Windows DisplayServer starts.
3. The log prints `.NET: Failed to load project assembly`.
4. The log then confirms `CaptureLoopSelectorsAttempt4.gd` loaded and the GDScript runs.
5. The harness emits `C11E_L4_CAPTURE=BLOCKED/CAPTURE_OUTPUT_ROOT_OUTSIDE_APPROVED_TEST_ONLY_NAMESPACE`.
6. Godot exits 2. No selectors complete; QImage attempts and compositions are zero.

The `.NET` message is not the causal exit in this evidence: the capture GDScript loaded and executed after it. Godot upstream explains that project assembly loading need not succeed for non-.NET projects or an editor project whose assembly has not been built; see `https://github.com/godotengine/godot/issues/119802` and `https://github.com/godotengine/godot/blob/master/modules/mono/mono_gd/gd_mono.cpp`. Treat it as a logged non-causal observation for this incident, not as a general error to ignore.

## Root cause

The Attempt 4 adapter rewrites the pinned executor's `run()` source in memory, changing its output namespace from `artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/` to `artifacts/tests/c11e/e6_l4_attempt4_transitive_renderer_closure_v1/`. The Attempt 4 GDScript still allowed only the predecessor namespace `/artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/`. The newly generated Attempt 4 capture root was therefore rejected by the deliberate safety guard.

This is a deterministic contract mismatch, not a renderer/scene/SubViewport failure. Attempt 4 is not retried.
