# D+E Baseline Harness — Start Here (V1)

**Status:** mandatory engineering control for C11-D and C11-E  
**Created:** 2026-11-29  
**Baseline reference:** `ChallengeEngineV01_STATELESS_AI_WORK_20261129_131325_448_7348e0b3.zip`  
**Baseline snapshot SHA-256:** `befae503298ddd01678e85290be68307152bf146a721e844ba4744a5d5789065`

## 1. Purpose

This folder is the mandatory working harness for every C11-D/C11-E programming change, overlay, installer, runner, audit, test gate, or handover. It turns repeated, documented failures into explicit preconditions and acceptance evidence. It is not optional reference reading.

The governing rule is simple:

> **No design, code edit, package build, installer recommendation, or execution instruction begins until the D+E Harness Entry Gate has been completed for that iteration. No iteration is called complete until its compliance record is complete.**

The harness is intentionally documentation-only. This overlay adds no executable code, installer, PowerShell script, test registration, runtime dependency, media, or release authorization.

## 2. Mandatory reading order — every iteration

1. Read this file and `DE_HARNESS_CONTRACT_V1.json`.
2. Complete `01_MANDATORY_ITERATION_GATE.md`.
3. For an overlay or installable package, apply `03_OVERLAY_AND_INSTALLER_STANDARD.md`.
4. For any PowerShell, launcher, installer, bootstrap, or operator command, apply `02_POWERSHELL_51_RULES.md`.
5. For source changes, tests, or runtime work, apply `05_CODE_TESTING_AND_RUNTIME_GOVERNANCE.md`.
6. For paths, hashes, snapshots, receipts, and source lineage, apply `04_HASH_PATH_AND_EVIDENCE_RULES.md`.
7. Consult `06_INCIDENT_LESSONS_REGISTER.md` before implementing a mechanism that has failed before.
8. Create and complete a copy of `07_ITERATION_COMPLIANCE_RECORD_TEMPLATE.md`. For overlays, include a populated copy of `08_OVERLAY_COMPLIANCE_RECORD_TEMPLATE.json` in the package/evidence set.

The rules are conjunctive. A local PASS in one section does not waive another section.

## 3. Source-of-truth hierarchy

1. **Active checkout** at `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` is the only authority for current files, current destinations, and execution state.
2. The exact snapshot identified above is a read-only reference image for this harness build. It is not the active checkout and must never be restored/extracted over it.
3. Current authority and branch-specific documents in the active checkout establish task and phase scope. Read the current `docs/current/e/C11E_CURRENT_AUTHORITY_20261129_V241.md`, the D documentation index/policy, and the current `docs/current/e/C11DE_DOCUMENTATION_START_HERE_20261129_V3.md` before phase decisions. Re-resolve their current successors when the repository advances; do not assume these revisions stay current forever.
4. Accepted receipts, immutable policy manifests, source pins, and actual writer/consumer source define evidence identity. A filename or old prompt does not override them.
5. Historical documents explain prior decisions and incidents. They do not automatically represent current authorization.

## 4. Protected project invariants

The following exact snapshot pins are reference values and must be rechecked against the active checkout before and after each D+E iteration:

| Protected item | Snapshot SHA-256 | Rule |
|---|---|---|
| `release/C11C_FREEZE_PACKAGE_MANIFEST.json` | `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` | Immutable; never edit, replace, regenerate, or restore from a ZIP |
| `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` | `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` | Protected D4.8 V2 policy; no mutation |
| `AGENTS.md` | `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5` | Protected assistant/project rules; do not modify in this harness |
| `.continue/rules/CONTINUE.md` | `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728` | Protected continuity rules; do not modify in this harness |

A hash mismatch is a STOP condition. Do not "repair" an anchor from a snapshot. Reconcile the actual authority through a separate explicit decision.

Global controls remain: `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Do not run Git/HEAD/branch/status checks. The user manages commits.

## 5. Active operation mechanism

This is an active process gate, not a claim that the repository already has an automatic CI hook:

- At the start of each iteration, explicitly report `DE_HARNESS_READ=PASS` only after reading the applicable harness sections and current authority.
- Fill the iteration record before writing or issuing a run command.
- For a source or overlay change, include the completed compliance record in its documentation/evidence payload. A missing record means the package is not ready to deliver.
- Before delivery, re-run the relevant checklist against the final bytes and record the actual hashes and exit codes.
- In the next conversation/iteration, load this directory first. Do not rely on memory, an old prompt, or an earlier assistant summary instead of the files.

The assistant must state the harness gate outcome and any `NOT_APPLICABLE` reason in the response. A blank field is not a pass. If a required control cannot be performed, record `BLOCKED` and stop at that boundary.

## 6. No ambiguity about completion

A complete code/overlay iteration requires all relevant fields in the compliance record, the actual artifact identities, source and protected hashes, target PowerShell AST evidence where applicable, test process exit/count, destination and transaction evidence, and governance state. "The script printed PASS" is not sufficient. Neither is a local simulation when target Windows execution is required.

For this harness overlay specifically: unzip directly into the checkout root because it contains only new, versioned Markdown/JSON documents under this new directory. No installer is included by explicit design. If extraction requests any overwrite, cancel; do not force it.
