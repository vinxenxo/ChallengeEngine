# Attempt 3 incident: runtime diagnostics and root cause

Date: 2026-11-23. Status: `BLOCKED_PARTIAL_EVIDENCE_PRESERVED`; no retry authorized.

## Evidence pins

- Diagnostic archive: `C11E_ATTEMPT3_RUNTIME_DIAGNOSTICS_20261123.zip` (SHA-256 to be verified against Library artifact on operator side).
- Attempt 3 preparation receipt: `daeffb3c8f14a858844f416776ab6ffe384d9e9bbadba6bd0ed5f2a9c9ee85f4`.
- Preparation report: `8c7663752459024c06f8557035c0d3ebe0f0c796ad3d37d0dde0e6153f7b7659`; 17/17 checks.
- Preparation closure manifest: `5c960e07b453755809609ebedc67a9351ef9d233250cb09fe98907a2ae8ab429`; 49 members.
- Attempt 3 authorization: `8c44d30ae1ac8eb1a415f374b3de00cabfed3c3a82d0661742457a7c9f8766b8`.
- Capture receipt: `e63251c4251d699bec61fdda5cdbb5eb1f5b84bc785e862d4060a8739ff7911e`.
- Capture live log: `f25c9175339a9313e820dfc272220163e4cc5d496af3ba6621461f142bd38637`.
- L01 source PNG: `39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908`.

## Four-way diagnosis

1. Renderer initialization: PASS. Godot 4.7.1 Mono created the Windows DisplayServer; OpenGL 3.3 Compatibility reported Intel Arc.
2. Scene load: L01 PASS; L02 FAIL. `GeometricWavesPrototype.gd` could not preload `GeometricWavesRenderer.gd` because that file was absent from the temporary project.
3. `frame_post_draw`: PASS for L01, demonstrated by a 720x1280 PNG and RGB24 buffer. L02 never reached a valid capture because its scene script failed to load.
4. SubViewport readback: PASS for L01, demonstrated by valid RGBA8 metadata, an opaque alpha channel and exact 2,764,800-byte RGB24 output. L02 was not read back.

The later `Invalid call. Nonexistent 'int' constructor` at capture GDScript line 126 is a secondary error: the script proceeded after the missing prototype script and blindly coerced `scene_instance.get("_seed")`. The process then failed to terminate and hit the 180-second timeout. Attempt 4's E6-only harness checks `get_script()` and `typeof(seed_value)` and calls the existing `_fail()` path immediately.

## Grey-window observation

Operator reported that the visible Godot host window looked uniformly grey. The saved L01 `source_frame.png`, however, is not gray: it has 720x1280 pixels and 12,018 unique sampled RGB values; its RGB-channel distribution is chromatic. The 320x240 host window is only a display shell; the actual sample is the 720x1280 offscreen SubViewport. The source PNG evidence takes precedence for whether L01 itself rendered; operator review of all Attempt 4 PNGs remains required. Do not mark visual review accepted from the host-window impression alone.

## Root cause

Preparation reported a 49-member source closure, but that closure was only the union of 30 R1P pins, 20 L2 V4 presentation/capture pins and selected scene/prototype/harness files. It did not traverse all static `res://` preload references across five Loop selector families. Nine C11-C frozen source files were omitted.

## Correction

Attempt 4 adds nine exact C11-C manifest-pinned resources to the isolated, invocation-owned Godot project, plus a new E6 capture harness. Nothing is copied into the active checkout except the new E6 overlay payload. No C11-C source or frozen manifest is modified. A static `res://` graph check must pass over all selected scenes/prototypes/renderers before Godot launches.

Attempt 3's host mode was windowed GL Compatibility and the old approved Manifest V2 specified `--headless` capture. This exact-process-plan mismatch is documented as a governance mismatch. V3 policy and manifest are new, unarmed drafts; V2 approvals are not reused.
