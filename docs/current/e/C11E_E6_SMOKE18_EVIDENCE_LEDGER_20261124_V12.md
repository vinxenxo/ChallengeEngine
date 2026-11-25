# Smoke18 Evidence Ledger V12 — 2026-11-24

## L4 source capture — V5
- Run root: `artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1/E6L4EXECV1_20261124T160455Z_2A2F7CE3`.
- Authorization SHA-256: `bd635c636de505771c64b069866766e1eebebc63f339bdba0a1cee749ccdb7f2`.
- V5 reports six frame captures; QImage compositions remained zero. V6 independently audited six `source_frame.png`, `source_frame.rgb24` and metadata triplets, with 720x1280 RGB24 and chromatic/nonblank checks 6/6.

## V6 installer failure — exact boundary
- Operator-observed V6: predecessor pins 10/10; package files 15/15; read-only source audit 6/6; 23/24 focused tests.
- The only failing test was `test_actual_pinned_function_signature_is_exact`. Its relative path resolves from the test file to the extracted package root. The V6 ZIP omitted the required compositor member. The installer aborted before copy.
- The checkout compositor pin had already passed: 6,483 bytes, SHA-256 `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`.

## V6 Package Closure V1
- Adds that exact compositor file inside the archive and manifest as item 16.
- Destination is the same pinned checkout file and must be classified `IDENTICAL`; no overwrite or source mutation.
- Local validation runs the 24-test suite from the actual extracted package tree. This is package validation only; Windows PowerShell 5.1 installation remains operator-executed.
- No QImage compositions, V6 authorization or Godot run has occurred in the closure step.

Human visual review remains pending. `E6_ACCEPTED=0`; `release_authority=NONE`; no Smoke18 media/audio/mux/dispatch.
