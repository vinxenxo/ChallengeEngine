# L4OK V1 installer failure and V2 correction — 2026-11-24

## Operator result

The operator ran `L4OK.zip` / installer V1. PowerShell 5.1 AST parsing and package integrity checks passed (`PACKAGE_PAYLOAD=PASS/10`, `PACKAGE_MEMBERS=PASS/15`). Installation then stopped with `QIMAGE_COMPOSITOR_MODULE:MISSING`.

## Exact root cause

Installer V1 checked the incorrect flattened path:

`tools\c11d\d9\c11e_e6_option_c_qimage_frame_compositor_v1.py`

The actual project-relative path, established by the V6 package-closure manifest, is:

`tools\c11d\d9\c11e_e6_option_c_native_qt_probe_v2\payload\tools\c11d\d9\c11e_e6_option_c_qimage_frame_compositor_v1.py`

The pinned module at that path is 6,483 bytes with SHA-256:

`850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`

The exact file is present in the V6 closure package and is recorded by `V6_PACKAGE_CLOSURE_V1_BUILD_VALIDATION.json`. V1 omitted the `c11e_e6_option_c_native_qt_probe_v2\payload` path segments in its checkout pin.

## Write boundary

The failing assertion occurred before evidence rehash, destination preflight, and the first payload copy. Therefore V1 installed **zero** payload files and made no project changes. No rollback is needed. The user-visible `L4OK_INSTALL_FAILED` was the caller's wrapper error after the installer's explicit exception.

## V2 correction

V2 changes only the QImage source-pin path in the installer, increases the package payload cardinality to include this incident record, and versions the current authority / ledger / roadmap / prompts. It does not alter the accepted image record, QImage module, source captures, renderer, C11-C, D4.8, or execution authorization. The corrected installer validates the complete pinned module at its exact existing path; it does not copy or replace that module.

The V2 installer still runs only read-only evidence checks followed by ADD_ONLY copies of the acceptance record and documentation. It does not run Godot, QImage, FFmpeg, FFprobe, audio, mux, media, dispatch, or Smoke18.

## Status after this correction package is built

The package has been rebuilt and statically checked in the build environment. Windows PowerShell 5.1 execution remains pending the operator run. Do not claim installation PASS until the operator output confirms it.
