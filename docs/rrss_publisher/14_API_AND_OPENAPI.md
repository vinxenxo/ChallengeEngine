# 14 — HTTP API contract (v1 draft)

The OpenAPI file `openapi-v1.yaml` is the implementation starting point. The agent may refine paths/response details while preserving semantics and updating this document/tests together.

## Core endpoints

- `GET /health/live` — process liveness only.
- `GET /health/ready` — DB/storage/config readiness; should fail when worker-critical configuration is absent.
- `POST /api/v1/ingest/events` — authenticated `VideoReady` event (future/object mode); returns `202` after durable ingest, not publication.
- `GET /api/v1/assets` / `GET /api/v1/assets/{asset_id}` — list/detail.
- `POST /api/v1/assets/{asset_id}/preflight` — read-only compatibility/rights/media report.
- `POST /api/v1/publications/preview` — preview per chosen platform/account; no publication side effect.
- `POST /api/v1/publications` — create draft publication set using configured profile and idempotency key.
- `POST /api/v1/publications/{id}/approve` — human approval bound to exact asset hash, target, copy, privacy and disclosures.
- `POST /api/v1/publications/{id}/schedule` — schedules approved publication.
- `POST /api/v1/publications/{id}/cancel` — cancel before irreversible action.
- `POST /api/v1/publications/{id}/reconcile` — operator-triggered read-only provider state reconciliation.
- `POST /api/v1/accounts/{platform}/oauth/start` + callback — initiate/complete official OAuth.
- `GET /api/v1/accounts` / `DELETE /api/v1/accounts/{id}` — list/disconnect; disconnect pauses pending jobs.
- `GET /api/v1/publications/{id}` — status and remote details.

## CLI

- `rrss-publisher doctor` — local config/DB/storage readiness, no network upload.
- `rrss-publisher ingest --video PATH --manifest PATH` — explicit local import.
- `rrss-publisher preflight ASSET_ID` — read-only asset checks.
- `rrss-publisher export-manual --platform tiktok_manual ASSET_ID` — build manual package.
- `rrss-publisher worker --once` — process eligible jobs using fake adapters unless live feature flags are enabled.

## API security

All mutating routes require admin/operator auth and CSRF protection if cookie-based. OAuth callback validates state. All publication create/approve routes require idempotency. Provider credentials and signed URLs are never accepted in request body.

## Semantics

`202` from ingest is not a publish result. `APPROVED` is not `PUBLISHED`. `UPLOADING` is not `PROCESSING`; `PROCESSING` is not `PUBLISHED`. Remote confirmation is required.
