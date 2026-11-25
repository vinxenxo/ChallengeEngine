# Attempt 5 QImage Recovery V6 — Package Closure V1 Runbook — 2026-11-24

## Purpose
This is an install-package correction only. V6's runtime adapter, tests, runner and compositor contract are unchanged. The correction closes one missing archive member exposed by the actual Windows installation attempt.

## Evidence and root cause
The operator's V6 run reported predecessor pins 10/10, the V5 source audit 6/6, and 23/24 focused tests. The one failure was `test_actual_pinned_function_signature_is_exact` with `FileNotFoundError` for:

`tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py`

The test computes `Path(__file__).resolve().parents[4] / QIMAGE_REL`, so it intentionally reads the source from the extracted package root. The original V6 ZIP did not contain that member, even though the installer separately validated the same pinned file in the checkout. V6 aborted before its copy stage.

## What changed
- The closure package adds the exact 6,483-byte compositor source as package member and manifest item 16.
- Expected SHA-256: `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`.
- Package path and checkout target path are the same `QIMAGE_REL`.
- Installer explicitly requires that exact manifest path, target path, byte count and SHA. It still pins the checkout copy before the payload loop. Since the destination already has the pinned bytes, ADD_ONLY must classify it `IDENTICAL`; no overwrite occurs.
- The test source and the runtime compositor are not modified. Runner and adapter remain V6.

## Install
1. Extract the closure ZIP into its own temporary Downloads folder; never extract over checkout.
2. Verify the ZIP SHA-256 sidecar.
3. Run `INSTALL_C11E_E6_L4_ATTEMPT5_QIMAGE_RECOVERY_V6_PACKAGE_CLOSURE_V1.ps1` under Windows PowerShell 5.1 with `ProjectRoot`, `PackageRoot`, and Python 3.13.14.
4. Expected gates: predecessor pins 10/10; package payload 16/16; V5 saved-frame audit 6/6; focused tests 24/24; ADD_ONLY install. The compositor entry should be `IDENTICAL`, not overwritten.
5. Installer is test-before-copy. Any failed gate must abort before any payload copy. Do not run the defective original V6 installer again.

## Run after a successful install
Use the installed `tools/c11d/d9/RUN_C11E_E6_L4_ATTEMPT5_QIMAGE_RECOVERY_V6.ps1` with ProjectRoot and PythonExe. It reuses the six V5 frames, requests the exact existing Policy V4/Manifest V4 approvals and fresh V6 QImage-only consent, and creates a distinct narrowed authorization only after preflight.

Acknowledgement: `ACKNOWLEDGE_ATTEMPT_5_V5_QIMAGE_SIGNATURE_GUARD_REJECTED_AFTER_SIX_SUBVIEWPORT_FRAMES_CAPTURED`
Operator: `Vicente`
Policy approval: `APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`
Manifest approval: `APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`
Fresh consent: `AUTHORIZE_ATTEMPT5_QIMAGE_RECOVERY_V6_SIX_QIMAGE_ONLY_REUSE_EXISTING_SIX_SUBVIEWPORT_FRAMES`

## Explicit non-goals
No Godot launch, no new captures, no FFmpeg/FFprobe, audio, mux, dispatch, BatchId, full-duration video, Smoke18 or release. After QImage execution, human review of all source/composite images remains required. `E6_ACCEPTED=0`; `release_authority=NONE`.
