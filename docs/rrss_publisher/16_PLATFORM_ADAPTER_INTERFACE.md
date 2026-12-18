# 16 — Platform adapter interface and normalized outcomes

## Adapter input

`AttemptContext` contains only the approved publication data and opaque references:

- attempt/publication/correlation IDs;
- immutable asset handle + SHA, size, measured dimensions/duration/MIME/codecs;
- rendered platform copy and explicitly approved privacy/disclosures/schedule;
- account reference and opaque credential reference;
- operation deadline and dry-run mode.

It must not contain raw secret material or unrestricted local path. Storage adapter streams bytes or issues scoped short-lived access.

## Adapter result

- `SIMULATED` — fake adapter only; no network call.
- `ACCEPTED` — provider accepted an upload/creation request.
- `PROCESSING` — remote processing is ongoing.
- `PUBLISHED` — provider confirms terminal published state.
- `RETRYABLE_ERROR` — safe retry because no remote side effect occurred or provider documents idempotent retry.
- `PERMANENT_ERROR` — invalid input/permissions/account or non-retryable provider rejection.
- `AUTH_REQUIRED` — reconnect/refresh required.
- `UNKNOWN_OUTCOME` — remote write may have happened; reconcile.
- `MANUAL_ACTION_REQUIRED` — TikTok manual export or an unsupported user action.

Fields: remote upload/container/post IDs, public URL if known, normalized error class, safe message, retry-after, next poll time and minimal evidence fields. Never save access tokens or raw request headers.

## Provider responsibilities

- map the current account and capability data;
- validate media/post options before irreversible work;
- perform upload/publish and persist stage identifiers;
- poll or reconcile remote state;
- classify errors correctly;
- respect account and app rate limits;
- expose current API version and capability snapshot.

## Orchestrator responsibilities

- enforce rights, release, approval and target-account policies;
- create durable jobs;
- apply lease, concurrency, retry and unknown-outcome invariants;
- avoid duplicate publication;
- audit every transition;
- render final status to operator.
