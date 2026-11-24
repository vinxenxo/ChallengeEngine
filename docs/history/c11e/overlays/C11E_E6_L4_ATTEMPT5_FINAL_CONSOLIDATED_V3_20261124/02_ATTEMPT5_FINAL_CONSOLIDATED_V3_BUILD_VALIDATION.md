# Attempt 5 Final Consolidated V3 — Build Validation

- V2 failure localized to sequential redirected stdout/stderr reads in installer focused-test invocation.
- V3 changes installer process orchestration only: async concurrent stream drains + 120s bounded timeout.
- Added five installer contract tests; total focused suite: 38 tests.
- Policy V4 SHA remains `1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`.
- Manifest V4 SHA remains `9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`.
- Attempt 5 runner, GDScript, adapter and nine frozen C11-C dependency pins unchanged.
- Installer is ADD_ONLY, no delete/overwrite, no authorization and no Godot invocation.
- Runtime installation still requires Windows PowerShell 5.1 + Python 3.13.14 + PySide6 6.11.2 native preflight.

Package build checks are recorded separately in the generated sidecar validation report. No claim of native Windows execution is made here.
