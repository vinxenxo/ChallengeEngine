# 03 — Reference architecture

## Architecture principle

The publisher is its own bounded context and deployable service. It communicates with ChallengeEngine only through a versioned file/event contract. It has no import-time dependency on any generator module and no shared database.

```mermaid
flowchart LR
  G[ChallengeEngine production delivery] -->|operator CLI import / future signed VideoReady event| I[Publisher Ingest API + CLI]
  I --> V[Quarantine + Media Validator]
  V --> A[(Publisher-owned asset storage)]
  V --> DB[(Publisher DB)]
  O[Publisher Admin UI] --> DB
  O --> P[Preview / Approval]
  P --> J[(Durable publication jobs)]
  J --> W[Isolated worker process]
  W --> Y[YouTube adapter]
  W --> M[Meta adapters: Instagram / Facebook]
  O --> T[TikTok manual export]
  Y --> YT[(YouTube)]
  M --> MT[(Meta)]
```

## Processes

### API process

- FastAPI application, authentication, admin endpoints, OAuth callbacks, ingest endpoint, preview/approval, status views, health checks.
- Does not execute uploads synchronously in HTTP request handling.
- `202 Accepted` means validated event persisted; it does not mean published.

### Worker process

- Separate process/service from API.
- Claims jobs from the durable DB queue under expiring lease.
- Executes one adapter operation at a time per account/platform concurrency policy.
- Persists provider IDs and state after each irreversible step.
- Uses bounded timeouts and heartbeats; supports process restart and reconciliation.

### Scheduler process

May be a separate process or a worker role in V1. It promotes due approved publications to queued state. It must not bypass approval, rights, account health or platform gates.

### Admin interface

A small server-rendered UI is sufficient for V1; use Jinja2/HTMX or another minimal approach. No React/Vue frontend is required unless justified. Admin UX is not embedded into C11C Suite.

## Recommended technology baseline

- Python 3.13 compatible service-specific environment (not the generator's shared environment).
- FastAPI + Pydantic v2 for HTTP/API and schema validation.
- SQLAlchemy 2 + Alembic.
- SQLite only for local unit/integration development with single-process tests; PostgreSQL for real worker concurrency/production.
- DB-backed durable queue using row leases / `SELECT ... FOR UPDATE SKIP LOCKED` in PostgreSQL. Do not add Redis/Celery initially unless an evidenced scale requirement appears.
- `httpx` for direct HTTPS provider clients; provider wrappers behind interfaces.
- `pytest`, `respx` or equivalent HTTP mocks, JSON Schema validation.
- Object storage adapter: local filesystem for isolated local development; S3-compatible object storage for production.
- Docker image for independent production deployment; docker compose only for local service dependencies.

Dependencies and lockfiles live only under `services/rrss_publisher/`. Do not modify root or `c11c-suite` requirements.

## Service module layout (target)

```text
services/rrss_publisher/
  pyproject.toml
  uv.lock or requirements-lock.txt
  .env.example
  README.md
  src/rrss_publisher/
    api/                 # FastAPI routers and dependencies
    application/         # use-cases / orchestration
    domain/              # entities, invariants, state machine
    contracts/           # JSON Schema / pydantic DTOs
    adapters/
      storage/           # local and S3
      platforms/         # youtube, instagram, facebook, tiktok_manual
    infrastructure/      # DB, queue, encryption, clock, HTTP clients
    worker/              # job runner and scheduler
    ui/                  # templates/static; if used
  migrations/            # Alembic
  scripts/                # local setup / admin CLI
```

Tests go in `tests/rrss_publisher/` and must run independently. Keep service imports rooted at `rrss_publisher`; no `sys.path` hacks into project code.

## Adapter contract

Each provider adapter exposes:
- `validate_capabilities(account, media, post_options) -> CapabilityReport`
- `publish(attempt_context) -> AdapterResult`
- `reconcile(attempt_context) -> ReconcileResult`
- `refresh_or_validate_credentials(account_ref) -> CredentialHealth`

Separate `publish` from `reconcile`. A timeout after an irreversible request is `UNKNOWN_OUTCOME`, never a safe retry by default.

## Failure isolation

- API unavailable: generation still succeeds; import can be retried by operator.
- Provider unavailable: queued job remains durable and can be reconciled.
- Worker crash: lease expires; recovery inspects persisted remote state before another publish call.
- Database/storage unavailable: readiness fails; no upload starts.
- Service deployment: independent versioning, environment, process supervisor and rollback. It is not in generator CI/CD or release path.
