# D+E Harness Iteration Compliance Record — TEMPLATE

Copy this file once per engineering iteration. Replace every placeholder. Use `NOT_APPLICABLE` only with a reason; blank means incomplete.

## A. Identity and task

- Iteration ID: `<unique-id>`
- Date/time (local + offset): `<timestamp>`
- Task type: `<DOCS_ONLY | ADD_ONLY_OVERLAY | REPLACE_EXACT_OVERLAY | SOURCE_CODE_CHANGE | AUDIT_ONLY | RUNTIME_EXECUTION>`
- Branch/profile: `<C11-D | C11-E | shared D+E>`
- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`
- Operator-supplied snapshot: `<exact filename>`
- Snapshot SHA-256 / bytes: `<full digest> / <bytes>`
- Snapshot receipt SHA-256: `<full digest>`
- Snapshot omissions relevant to this task: `<none or exact list/count>`

## B. Mandatory harness entry

- `DE_HARNESS_READ`: `<PASS | BLOCKED>`
- Harness sections read: `<exact file names>`
- Current authority/documentation entry point read: `<exact path + SHA>`
- Relevant D/E policy / gate matrix read: `<exact path + SHA>`
- Incident lessons consulted: `<DH-IDs>`
- Exact goal and non-goals: `<text>`

## C. Protected pins

| Path | Pre-change bytes | Pre-change SHA-256 | Post-change bytes | Post-change SHA-256 | Status |
|---|---:|---|---:|---|---|
| `release/C11C_FREEZE_PACKAGE_MANIFEST.json` | 796318 | `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` | `<value>` | `<value>` | `<PASS/BLOCKED>` |
| `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` | 12996 | `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` | `<value>` | `<value>` | `<PASS/BLOCKED>` |
| `AGENTS.md` | 4181 | `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5` | `<value>` | `<value>` | `<PASS/BLOCKED>` |
| `.continue/rules/CONTINUE.md` | 2176 | `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728` | `<value>` | `<value>` | `<PASS/BLOCKED>` |

## D. Exact change allowlist

| Path | Operation | Preimage SHA/bytes | Postimage SHA/bytes | Why required | Verification |
|---|---|---|---|---|---|
| `<path>` | `<ADD_ONLY/REPLACE_EXACT/READ_ONLY/NO_TOUCH>` | `<value>` | `<value>` | `<reason>` | `<result>` |

- Unlisted paths changed: `<0 or exact explanation>`
- Existing collisions: `<none or exact path and stop decision>`
- Reparse/containment checks: `<result>`
- Full path budget maximum and path tested: `<value>`

## E. PowerShell / process results (if applicable)

- Target runtime: `<Windows PowerShell 5.1 or NOT_APPLICABLE>`
- AST script paths and result: `<exact paths, parse status>`
- Child executable and version: `<exact path/version>`
- Child command/arguments identity: `<exact or logged argv hash>`
- Process exit code captured at boundary: `<integer>`
- stdout path/SHA: `<value>`
- stderr path/SHA: `<value>`
- Exact success marker and test count: `<value>`

## F. Tests and runtime

| Layer | Command/artifact | Exit code | Count/status | Evidence path + SHA | Result |
|---|---|---:|---|---|---|
| Compile/static | `<...>` | `<...>` | `<...>` | `<...>` | `<PASS/FAIL/NOT_RUN>` |
| Focused tests | `<...>` | `<...>` | `<...>` | `<...>` | `<...>` |
| Integration/consumer | `<...>` | `<...>` | `<...>` | `<...>` | `<...>` |
| Runtime/renderer/media | `<...>` | `<...>` | `<...>` | `<...>` | `<PASS/FAIL/NOT_RUN>` |
| Human review | `<reviewer/decision>` | `N/A` | `<status>` | `<record>` | `<PASS/PENDING/NOT_APPLICABLE>` |

- Accepted tests not rerun and reason: `<IDs + reason>`
- One-shot authorization status: `<NOT_USED | NOT_AUTHORIZED | CONSUMED + ID>`
- Media created: `<0 or exact files>`

## G. Package / transaction (if applicable)

- ZIP name/SHA/bytes: `<...>`
- Sidecar exact match: `<PASS/FAIL>`
- CRC/member inventory/manifest: `<PASS/FAIL + counts>`
- Destination operation plan: `<...>`
- Staged compile/tests before installer: `<...>`
- Isolated clone pass 1 / pass 2: `<...>`
- Divergent collision negative control: `<...>`
- Failure-injected rollback proof: `<...>`
- Real install operator authorization: `<yes/no, exact scope>`
- Install receipt/sidecar: `<path + full SHA>`
- Postimage count: `<n/n>`
- Files deleted/overwritten: `<must be 0 unless separately approved exact scope>`

## H. Governance and disposition

- C11-C changed: `<must be false>`
- D4.8 V2 changed: `<must be false>`
- Git checks: `SKIPPED`
- Commits: `OPERATOR_MANAGED`
- Renderer / FFmpeg / FFprobe / audio / mux / media: `<OFF or authorized exact scope>`
- D4.8: `<current authority value>`
- E6 accepted / matrix frozen / release authority: `<current authority values>`
- Overall iteration status: `<PASS | FAIL | BLOCKED | PARTIAL>`
- Exact remaining blockers: `<none or list>`
- Re-entry condition: `<exactly what must happen next>`

**Sign-off rule:** overall PASS is prohibited if any required field is blank, any relevant gate is NOT_RUN, or any required result is not independently verified.
