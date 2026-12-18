# 04 — Repository isolation and AI-agent work rules

## Allowed write paths

The agent is authorized to create or update only:

- `services/rrss_publisher/**`
- `tests/rrss_publisher/**`
- `docs/rrss_publisher/**`
- `prompts/RRSS_PUBLISHER_AI_AGENT_MASTER_PROMPT_20261218_V1.md`
- `prompts/RRSS_PUBLISHER_AI_AGENT_START_PROMPT_20261218_V1.md`
- `artifacts/tests/rrss_publisher/**` only for deterministic test receipts/logs, never media payloads or credentials.

The documentation overlay pre-creates the new documentation and service README namespaces. All code additions must be new and contained within the service folder or its dedicated test folder.

## Prohibited write paths

Do not modify:
- `AGENTS.md`, root `README.md`, `.gitignore`, project/developer toolchain or root dependencies;
- `core/**`, `challenges/**`, `definitions/**`, `profiles/**`, `assets/**`, `project.godot`;
- `c11c-suite/**` or any C11-C production/frozen files;
- `tools/c11c_hotfix/**`, `tools/c11d/**`, `tools/c11e/**`, `tools/c11freeze/**`;
- `release/**`, `manifests/**`, existing Smoke18/D+E evidence, G4/G5 packages;
- existing production media, source WAV, MP4, manifests, receipts or social sidecars.

No new UI tab or integration button in C11C Suite. No generator callback, import, package dependency, network call or startup dependency.

## Execution rules

- Do not use Git commands or inspect HEAD/branch/status; commits are operator managed.
- Never extract any baseline ZIP over the active checkout or copy a full checkout.
- Do not start a real network upload, OAuth consent, real scheduling, deletion or public post without a separate explicit operator authorization.
- Use fake platform adapters and local test fixtures for all automated tests.
- No live API call in unit tests or CI.
- Never store client secret, token, password, OAuth callback query, signed media URL or full provider response containing PII in logs.
- Local runtime data must live outside the repository, e.g. `%LOCALAPPDATA%\RRSSPublisher\` on Windows. The production database and media store are external services.
- `.env.example` contains placeholders only. Actual `.env`, keys, tokens and media must not be placed in checkout.
- Never let the service write to the source MP4 or the generator's artifacts directories.

## Baseline reconciliation before implementation

The snapshot used to prepare this pack may not equal the active checkout the agent sees. Recompute the source pins in `01_BASELINE_RECONCILIATION.md`. Read the current `prompts/C11E_MASTER_HANDOVER_20261218_V66.md` and `docs/current/e/smoke18/20261218/` authority records; do not trust old AGENTS phase statements. If the current handover has advanced, do not roll it back.

## Work style

- Inspect first, plan second, code third.
- Make small, testable milestones; do not generate a huge all-at-once service.
- After every milestone report exact files changed, tests run, test counts, side effects and blocked provider approvals.
- Keep provider clients mockable and deterministic.
- Prefer typed domain boundaries and explicit state transitions; no hidden retries.
- Keep ADRs and OpenAPI/schema examples aligned whenever contract changes.
- No undocumented code path or silent policy default.
