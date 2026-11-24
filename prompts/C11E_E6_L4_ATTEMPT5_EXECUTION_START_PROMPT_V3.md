# Attempt 5 execution start prompt — consolidated installer V2

Use only `C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V2_20261123.zip`; the original Attempt 5 ZIP is superseded because its installer raw-SHA-pinned a mutable Godot stdout log and failed before copying any payload. Verify the ZIP checksum, install once through `INSTALL_C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V2.ps1`, and require: 17/17 immutable pins, 8/8 semantic runtime evidence checks, 9/9 frozen C11-C dependency pins, 33/33 tests, and `PASS_ADD_ONLY`. It asks no questions and creates no execution authorization. Then run the Attempt 5 runner once. Acknowledge Attempt 4 namespace rejection, identity `Vicente`, approve Policy V4 SHA `1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`, approve Manifest V4 SHA `9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`, and authorize only six Loop frame-zero captures + six QImage compositions. Namespace: `artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1`. Preserve any failure evidence; no retry. No Smoke18/full-duration/audio/media/release.


## Update 2026-11-24 — Attempt 5 Final Consolidated V3

Attempt 5 installer V3 is the only installer to run. It fixes V2 pipe deadlock by concurrently draining stdout/stderr and bounding tests at 120s. V3 installation does not launch Godot or authorize capture. If installation passes, runner still requires the exact Policy V4 SHA, Manifest V4 SHA, operator identity and Attempt 5 fresh consent. Scope: six Loop frame-zero captures + six QImage only; not Smoke18.
