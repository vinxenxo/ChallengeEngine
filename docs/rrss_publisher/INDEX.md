# RRSS Publisher documentation index

| File | Purpose |
|---|---|
| `00_AGENT_START_HERE.md` | Agent assignment / first response |
| `01_BASELINE_RECONCILIATION.md` | Baseline findings and hashes |
| `02_PRODUCT_CHARTER_AND_SCOPE.md` | Product scope |
| `03_ARCHITECTURE_AND_COMPONENTS.md` | Service architecture |
| `04_REPOSITORY_ISOLATION_AND_AGENT_RULES.md` | Allowed/prohibited paths |
| `05_VIDEO_READY_CONTRACT.md` | Producer contract |
| `schemas/` | JSON schemas |
| `examples/` | Valid example manifests |
| `06_DOMAIN_MODEL_AND_STATE_MACHINE.md` | Entities and states |
| `07_INGESTION_AND_MEDIA_VALIDATION.md` | Local import and validation |
| `08_SECURITY_OAUTH_AND_CREDENTIALS.md` | Security / OAuth |
| `09_PLATFORM_YOUTUBE.md` | YouTube adapter |
| `10_PLATFORM_INSTAGRAM.md` | Instagram adapter |
| `11_PLATFORM_FACEBOOK.md` | Facebook adapter |
| `12_PLATFORM_TIKTOK_BLOCKED.md` | TikTok eligibility gate |
| `13_PERSISTENCE_QUEUE_AND_IDEMPOTENCY.md` | Queue and recovery |
| `14_API_AND_OPENAPI.md` | API contract |
| `openapi-v1.yaml` | OpenAPI draft |
| `15_ADMIN_UX_AND_OPERATOR_WORKFLOW.md` | Admin workflow |
| `16_PLATFORM_ADAPTER_INTERFACE.md` | Provider interface |
| `17_TEST_STRATEGY_AND_ACCEPTANCE.md` | Test gates |
| `18_DEPLOYMENT_AND_CONFIGURATION.md` | Deployment |
| `19_OBSERVABILITY_AND_RUNBOOKS.md` | Operations |
| `20_RELEASE_AND_ROLLBACK.md` | Release / rollback |
| `21_IMPLEMENTATION_BACKLOG_AND_GATES.md` | Milestones |
| `22_OPEN_DECISIONS.md` | Operator decisions |
| `23_PLATFORM_API_SNAPSHOT_20261218.md` | Official API research |
| `24_DATA_PROTECTION_AND_RIGHTS.md` | Rights / disclosures |
| `25_DEFINITION_OF_DONE.md` | Acceptance |
| `adr/` | Accepted architecture decisions |

Agent prompts are under the overlay `prompts/` directory.

## Agent onboarding and operator control

- `README_OPERATOR_ES.md` — operator-facing installation and agent start workflow in Spanish.
- `../prompts/RRSS_PUBLISHER_AI_AGENT_MASTER_PROMPT_20261218_V1.md` — permanent agent implementation rules.
- `../prompts/RRSS_PUBLISHER_AI_AGENT_START_PROMPT_20261218_V1.md` — M0-only start prompt; no coding before reconciliation.

- `30_PACKAGE_VALIDATION_20261218.md` — preparation validation record and explicit list of tests not run.
