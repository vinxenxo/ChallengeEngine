# C11-E Current Document Index — V192 (2026-11-20)

- `C11E_CURRENT_AUTHORITY_20261120_V211.md`
- `C11E_INSTALLER_INCIDENT_REGISTER_20261120_V72.md`
- `C11D_TO_C11E_FULL_FAMILY_ROADMAP_20261120_V142.md`
- `C11E_POWERSHELL_INSTALLER_STANDARD_20261120_V15.md`
- `C11E_E6_PHASE_LEDGER_20261120_V43.md`
- `C11E_GATES_ACCEPTANCE_MATRIX_20261120_V191.md`
- `C11E_E6_NEXT_GATES_20261120_V22.md`
- `C11E_E6_L4_LOOP_SIX_SELECTOR_CAPTURE_PREPARATION_V1_RUNBOOK.md` — current V1.6 operator runbook.
- `C11E_CONTINUATION_MASTER_PROMPT_20261120_V211.md`
- `C11E_NEXT_WINDOW_START_PROMPT_20261120_V211.md`

The only current L4 candidate is V1.6. Run its one-shot launcher from Windows PowerShell 5.1. GodotExe is optional; no Godot environment variable is required for prepare-only. The gate performs package validation, safe extraction, strict ADD_ONLY installation, 134 tests and one read-only preparation audit. Never repeat L2, L3, readiness or manifest preparation. Preparation PASS does not authorize capture.
