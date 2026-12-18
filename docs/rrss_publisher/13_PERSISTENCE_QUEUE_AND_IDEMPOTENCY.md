# 13 — Persistence, queue and exactly-once limitations

## Database choice

V1 development may use SQLite for single-process local tests. The production queue must run on PostgreSQL or another database with tested transactional row-lock/lease semantics. SQLite is not accepted as a multi-worker production queue.

## Queue design

Use a database-backed job table initially. Claim jobs in one transaction using row locking (`FOR UPDATE SKIP LOCKED` in PostgreSQL), create a lease, increment attempt count and set `started_at`. Worker heartbeats extend a bounded lease. On crash, lease expiry permits recovery, but recovery must inspect the persisted operation stage before remote writes.

No Redis/Celery in V1 unless performance evidence requires it. Do not introduce a broker simply as a default pattern.

## Idempotency

- `Idempotency-Key` required on publication-creation API.
- Canonical request hash stored with key; same key/same payload returns existing publication; same key/different payload returns `409`.
- Provider idempotency tokens used only where officially supported.
- Persist each irreversible stage (init upload, remote container ID, upload completion, publish call, remote post ID) before advancing.

## Unknown outcome protocol

If a request times out after the remote provider might have accepted it:
1. persist `UNKNOWN_OUTCOME` and freeze next publish attempt;
2. query provider status using remote upload/container/post identifiers or provider-supported reconciliation search;
3. if found, adopt remote IDs and continue processing;
4. if provider proves operation did not happen, create a new attempt under controlled idempotency;
5. if indeterminate, ask for operator review. Never blind retry.

## Backoff / rate limits

Classify retryable errors. Use exponential backoff with jitter and `Retry-After` where given, bounded maximum attempts, per-platform/account concurrency and a circuit breaker for credential/rate failures. Permanent validation errors need operator correction and fresh approval.

## Outbox

When approval creates several target publications, create publication rows and corresponding jobs in one DB transaction or use a transactional outbox table. Never commit publication state and then enqueue in a separate non-atomic step that could lose work.
