# D+E Harness Compliance — CHVIS194 exact runtime authorization fix

- Iteration: `C11E-SMOKE18-CHVIS194-RUNTIME-AUTH-TOKEN-CANONICALIZATION-20261217`.
- Profile: `ACTIVE_PROCESS_GATE`; package is ADD_ONLY; active-checkout direct two-pass, no clone/stage checkout copy.
- Harness manifest SHA-256: `71b18845426009eaeb07ad2360b1bd4ecedcb68d86fecd76b0d980bcceefbc0e`.
- Harness entry/control files and previously reconciled hashes:
  - `docs/engineering/de_harness/00_START_HERE.md` — 6108 bytes — `5a8218334d8bbe7a794f8d69d1673b752592a2e822cc247994a0866bc3497fbc`
  - `docs/engineering/de_harness/DE_HARNESS_CONTRACT_V1.json` — 3949 bytes — `9132930301e164e4725cc8a3d33524eb3f48daf826dd2dd015aaa422c2497276`
  - `docs/engineering/de_harness/01_MANDATORY_ITERATION_GATE.md` — 5840 bytes — `1ce9274c314f198c7648cc1b9ae76fd3f049aef7da42aec40b669509597b8966`
  - `docs/engineering/de_harness/02_POWERSHELL_51_RULES.md` — 6893 bytes — `bb063161e611e3fed45e4feb165d524d42f7a36cdf43657641c87ded4d1cb3e3`
  - `docs/engineering/de_harness/03_OVERLAY_AND_INSTALLER_STANDARD.md` — 7231 bytes — `fcb15dfa240717d1c922ec9f236abcd0b4640f630d0dcbe327f7cb4ec879834d`
  - `docs/engineering/de_harness/04_HASH_PATH_AND_EVIDENCE_RULES.md` — 4866 bytes — `90189b4239ba30acfc0c24f2966672b10c2a5849c119cc8b78d7c201ae72a`
  - `docs/engineering/de_harness/05_CODE_TESTING_AND_RUNTIME_GOVERNANCE.md` — 4911 bytes — `7466f875e0b3dc04dd6fab53c09128993427e9c449e822b9400e39b943110d42`
  - `docs/engineering/de_harness/06_INCIDENT_LESSONS_REGISTER.md` — 9065 bytes — `17cf54cb480ea23828efe99fb0f246a66355dfcc0847b435de888a156dc040ba`
  - `docs/engineering/de_harness/07_ITERATION_COMPLIANCE_RECORD_TEMPLATE.md` — 4878 bytes — `6634233dd435441c51fdbc7969d1d9ebf328819a99bcffa82dd52fa3789468d2`

- Task-specific controls applied: Python 3.13.14 materializer; payload SHA/sidecar/member-set/CRC validation; strict path budget; ADD_ONLY with durable journal/receipt; rollback restricted to exact transaction postimages; no clone; no code path that runs Godot during Apply. No PowerShell scripts are added or modified in this iteration, so no new PowerShell AST surface is introduced; the existing PS 5.1 baseline remains untouched.
- Exact incident lesson: the CHVIS193 P13 candidate token used `\` in the project-root token while the controller compared a path globalized by Godot with `/`. The corrected successor candidate token uses lower-case forward slashes only for the signed authorization text. The actual `project_root` JSON field and Godot `--path` argv remain Windows paths with backslashes.
- Only 18 P13 candidate/approval bundles, their plan/registers, new CHVIS194 runner/scene/controller, P14 receipt/binding, execution manifest and continuity/incident documents are added. Previously accepted G0–G3, D-only V3, Loop LSEQ and Drill E4C evidence are reused without rerun.
- CHVIS193 one-shot marker/run-state/output evidence is preserved; no retry or deletion. CHVIS194 is a distinct run id and output root.
- P14 scope: the same previously operator-approved `SMOKE18_G4_VISUAL_ONLY` scope, new P14 ID, new final manifest hash, exactly one run, no automatic retries.
- Runtime remains unstarted by this package. The runner `--preflight-only` is required before the one-shot `--execute`.
