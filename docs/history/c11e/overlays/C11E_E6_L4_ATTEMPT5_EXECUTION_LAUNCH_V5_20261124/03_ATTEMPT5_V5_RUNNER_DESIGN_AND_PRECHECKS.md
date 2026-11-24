# Attempt 5 Execution Launch Runner V5 — design record

- New PowerShell entrypoint: `tools/c11d/d9/RUN_C11E_E6_L4_ATTEMPT5_EXECUTION_LAUNCH_V5.ps1`.
- New adapter path: `tools/c11d/d9/c11e_e6_l4_attempt5_execution_launch_v5/c11e_e6_l4_attempt5_execution_launch_v5.py`.
- V5 adapter is byte-derived from the V4 evidence-contract adapter SHA `f87422bdbf08e42942d2bf4fddec6d06b29546f430a8c3977452a2bb3d9ceee1` / 39232 bytes.
- Exactly three text substitutions are made and cardinality-checked: V5 auth path, V5 auth record ID, V5 fresh-consent token. The V4 adapter itself remains unchanged in checkout.
- New V5 adapter SHA: `347cf71303e178ec40af0762c4dcabd28aa51ca5e4e0b49380c135c00bd8ae5a` / 39216 bytes.
- The runner pins V5 adapter bytes, Policy V4, Manifest V4, Python 3.13.14, PySide6 6.11.2 and Godot SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d` / 179589128 bytes.
- Runner invokes `--mode audit-evidence` before all prompts; audit is read-only and must pass before consent is requested.
- The adapter performs full `verify_preflight`, checks exact approvals and consent, loads/pins the executor and prepares the in-memory namespace patch before creating a new V5 auth record.
- The runner trims accidental surrounding whitespace from input tokens but compares the trimmed tokens exactly. This prevents a leading-space error without weakening token contents.
- No V3 runner is called. No Git commands. No preparation suite rerun. No Smoke18 or media authority.
