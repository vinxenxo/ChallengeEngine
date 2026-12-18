# 19 — Observability and operational runbooks

## Structured event fields

`timestamp_utc`, `level`, `service_version`, `process_role`, `correlation_id`, `event_id`, `asset_id`, `asset_revision`, `publication_id`, `attempt_id`, `platform`, `account_ref`, `state_from`, `state_to`, `provider_error_class`, `duration_ms`.

Never log access token/refresh token, client secret, OAuth code, signed source URL, full request headers, unredacted provider payload, private user data or media bytes.

## Metrics

- ingest accepted/rejected/duplicate count;
- media validation latency/blocked reason;
- queue depth/oldest age/lease expiry;
- publication counts by platform and status;
- upload duration / provider processing duration;
- unknown outcome count and age;
- token refresh failures / days to expiry;
- provider 4xx/5xx/429 rates;
- retry count and circuit breaker status;
- local storage bytes and free space.

## Alerts

- any `UNKNOWN_OUTCOME` older than configured threshold;
- account token revoked/expired;
- 401/403 spike;
- repeated 429 or provider outage;
- worker heartbeat/lease failures;
- queue backlog beyond SLA;
- media store nearing capacity;
- failed DB backup or restore verification.

## Operator runbooks

### Token revoked
Pause account, stop new jobs, reconnect via OAuth, verify scopes/account identity, reconcile in-flight remote IDs, resume only after operator review.

### Upload timeout / unknown outcome
Do not click retry. Inspect attempt record and remote IDs, run reconcile. If provider cannot determine state, leave paused and escalate.

### Duplicate suspicion
Freeze account queue for the asset, query platform by known remote ID and asset timeline, record evidence, do not delete remote post automatically.

### Rights/disclosure block
Do not bypass. Request rights evidence or update disclosures and then generate a fresh preview/approval.

### Provider API change
Disable affected adapter flag, retain queued jobs, update platform source snapshot/ADR/tests, deploy adapter-only release, re-enable after manual test.

### Storage full
Pause ingest and uploads, expand publisher-owned storage, preserve all original bytes and DB records, resume after integrity checks.
