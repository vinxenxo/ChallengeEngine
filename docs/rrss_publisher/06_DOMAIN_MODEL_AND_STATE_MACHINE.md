# 06 — Domain model, workflow and state machine

## Core entities

- `IngestEvent`: authenticated producer event, stable `event_id`, raw manifest hash, acceptance/rejection result.
- `Asset`: logical video identity, source system and current approved revision pointer.
- `AssetRevision`: immutable media hash, bytes, measured metadata, rights/disclosures/provenance and publisher-storage reference.
- `DistributionProfile`: publisher-owned rule set mapping a family/asset label to explicitly selected connected accounts, platform-specific copy templates and default review requirements. It cannot grant rights or change approval state.
- `SocialAccount`: platform, remote account/page ID, display name, owner organisation, connection state and opaque credential reference.
- `OAuthGrant`: encrypted token material, scopes, expiry, refresh metadata and rotation/audit state. Never return token values to API/UI.
- `Publication`: one asset revision × one social account × one content variant. Unique idempotency key.
- `PublicationAttempt`: append-only record per irreversible platform attempt, adapter request fingerprint, upload/container/post IDs, response class and timestamps.
- `Approval`: actor, exact asset revision hash, account ID, platform, copy hash, privacy/disclosure/schedule parameters and approval time.
- `Job`: durable queue record, `available_at`, lease owner/expiry, attempt count, status and deduplication key.
- `AuditEvent`: append-only action trail with secrets and full personal data redacted.

## Required uniqueness / idempotency

- `IngestEvent.event_id` unique. Same event ID + same canonical payload hash returns previous result. Same ID + different hash returns conflict and security alert.
- `AssetRevision(asset_id, asset_revision)` unique. Same revision + different SHA is forbidden.
- `Publication` unique on `(asset_revision_id, platform, social_account_id, content_variant_id)` unless operator explicitly creates a new revision/republish request after inspecting remote state.
- Every job has a unique key derived from publication + operation stage. Worker lease prevents two processes from publishing the same operation concurrently.
- `Approval` binds the immutable asset SHA, account reference, copy hash, privacy and disclosure flags. Any change invalidates approval.

## Asset state

`RECEIVED -> QUARANTINED -> VALIDATING -> READY_FOR_REVIEW -> APPROVED_FOR_DISTRIBUTION`.

Blocking states: `REJECTED_SCHEMA`, `BLOCKED_RIGHTS`, `BLOCKED_RELEASE_AUTHORITY`, `BLOCKED_MEDIA`, `BLOCKED_POLICY`, `QUARANTINED_SECURITY`.

The asset itself is not a publication; it can remain stored/reviewable without any target.

## Publication state

```text
DRAFT
  -> AWAITING_APPROVAL
  -> APPROVED
  -> SCHEDULED or QUEUED
  -> UPLOADING
  -> PROCESSING
  -> PUBLISHED
```

Alternative terminal or recovery states:
- `BLOCKED`: policy, media, rights, auth or eligibility issue.
- `FAILED_RETRYABLE`: a failure known to have occurred before the remote side effect.
- `UNKNOWN_OUTCOME`: remote side effect may have happened; reconciliation required.
- `FAILED_FINAL`: non-retryable platform rejection or invalid configuration.
- `CANCELLED`: cancellation accepted before irreversible action.
- `MANUAL_ACTION_REQUIRED`: platform draft/export/manual step awaits operator.

## Transition invariants

1. `PUBLISHED` requires a remote platform identifier or a provider-confirmed published state.
2. `UNKNOWN_OUTCOME` cannot transition directly to `QUEUED`/`UPLOADING`; reconciliation must first determine whether a remote object exists.
3. No transition to `APPROVED` unless asset release eligibility and rights checks pass and the approval record matches current immutable hashes.
4. `privacy` is explicit per platform/account and captured in approval. Never rely on provider defaults.
5. Once upload is initiated, cancellation becomes best-effort and must not silently delete remote state.
6. Replacing source bytes means a new `AssetRevision`, never mutating an existing revision.
7. A failed account token refresh pauses that account's jobs; it must not convert those jobs into permanent media failures.

## Operator audit

Record who imported, edited copy, changed profiles, connected/disconnected accounts, approved/rejected, scheduled, retried/reconciled, and changed platform privacy. Store timestamps in UTC and preserve correlation IDs. Redact access tokens, refresh tokens, signed URLs and OAuth `code` parameters.
