# D+E Harness Source Reference Index (V1)

All hashes below refer to the exact file bytes present in the operator snapshot:
`ChallengeEngineV01_STATELESS_AI_WORK_20261129_131325_448_7348e0b3.zip`  
Snapshot SHA-256: `befae503298ddd01678e85290be68307152bf146a721e844ba4744a5d5789065`.

| Source document | SHA-256 | Purpose |
|---|---|---|
| `docs/current/e/C11E_POWERSHELL_RUNNER_STYLE_GUIDE_20261126_V53.md` | `8ac07a16772b3950a71f7669b9619d7459a3101ce8da23e9d7306e23ebc16571` | PS5.1 runner, child process, package preflight, two-pass rehearsal |
| `docs/current/e/C11E_POWERSHELL_INSTALLER_STANDARD_20261121_V16.md` | `59b83a58cbddd1157d1d9407a676eaee2a191428bcd648ad742d7b37ae41bd8d` | Native AST, strict ADD_ONLY, atomic writes/rollback, no Git |
| `docs/current/e/C11E_INSTALLER_INCIDENT_REGISTER_20261126_V90.md` | `394468d31e726f1cc09cd5ca3f468c303d92e6083b24373f229c9b49a9d58225` | Mandatory preinstall gate, CLI-first correction, stale pins/schema incidents |
| `docs/current/e/C11E_INSTALLER_INCIDENT_REGISTER_20261120_V72.md` | `a778b5eea119f9c92c85c2f8ce2a86f393e72722f9ca08c5d86075e5663263d6` | PS syntax, regex, filename, path budget, rollback/temp, receipt and test inventory failures |
| `docs/current/e/C11E_INSTALLER_INCIDENT_REGISTER_20261122_V79.md` | `7aaad77a373bb3be7a96f2a2c119ac32db86382cc1e16f866fd7f584b3db6db8` | Containment, collisions, stage-before-install, CRLF, bootstrap stage, Test-Path boolean, rollback |
| `docs/current/e/C11E_INSTALLER_INCIDENT_REGISTER_20261126_V85.md` | `9cf037aa7537fc5144e930c845fe26df1e56e83897b819a85e1a7e5a881f14a7` | Null backup path, operator continued after error, exact wrapper success gates |
| `docs/current/e/C11E_EXECUTION_HYGIENE_AND_ASSISTANT_ERROR_LOG_20261103_V21.md` | `b7a8e9ba28ccd70a581625fbae19dd27a14c31ba676534e0b3aec0694b24262d` | Separate apply/tests/GUI, exit status, Python path, failure preservation, no Git |
| `docs/current/d/C11D_POWERSHELL_51_TEST_EXECUTION_PLAYBOOK_20261028_V1.md` | `e6a137aec340030c6eaaf69b1ffbe798f2a1dd0b155350135af18fed07a13a52` | D-side PS5.1 test discipline and result gates |
| `docs/current/d/C11D_POWERSHELL_EXECUTION_POLICY_20261016.md` | `b9f25b2afff0aa6ce933486e70e0f1b2e35438f35895c760685099038ede938b` | D-side execution policy, process logs, path/runtime and non-claims |
| `docs/current/e/C11E_CURRENT_AUTHORITY_20261129_V241.md` | `8523fe8bacb7ec46aff532a96524a8e978b9daf7e0f0e0431fbd2344e99455cc` | Current E authority in the harness baseline; must be re-resolved when project advances |
| `docs/current/e/C11DE_DOCUMENTATION_START_HERE_20261129_V3.md` | `a24d1e74c896b6658c9e6d8436e63a6479a83669f6e95ae213a32bf0e9851dd0` | New organized D/E documentation entry point |
| `docs/current/e/C11DE_DOCUMENTATION_REORG_HANDOVER_20261129_V3.md` | `0e113c68513f3ad0e74274b67a8facb481ff807875d126caeac64ae5beed55a4` | Documentation reorganization handover |
| `artifacts/tests/c11e/documentation_reorganization_v3/DOCREORG_20261129_130700_0244d2c3/DOCREORG_TRANSACTION_RECEIPT.json` | `d50ea4980a18047a26625f27c83fafe6902c253f17251d02d7f7ec4dcca40e1c` | Operator-confirmed 182-file byte-preserving archival transaction |

## How to use this index

- These are audit source references, not a request to modify them.
- Recheck each path and hash in the active checkout before relying on it for a live operation.
- If a current successor exists, update the index in a new harness version; retain this version unchanged.
- Incident registers may have superseded historical sections. Use the latest current authority for project state and the incident register for failure causes/controls.
