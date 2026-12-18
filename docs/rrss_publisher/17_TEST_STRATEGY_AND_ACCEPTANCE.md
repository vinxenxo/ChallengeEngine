# 17 — Test strategy and acceptance

## Test layers

### Static / contract
- Validate JSON Schemas and all examples.
- Validate OpenAPI document and route/response consistency.
- Test canonical payload hashing and unknown-field rejection.
- Test source pins / allowed write paths in any overlay or installer.

### Domain unit tests
- Asset release/rights transition gates.
- Asset revision/hash immutability.
- approval invalidation when any bound value changes;
- idempotency key duplicate/conflict cases;
- publication state transition legality;
- retry and unknown-outcome rules;
- account disable/revoke behavior.

### Ingest integration tests
- Valid MP4 fixture copied and hash matches.
- Wrong hash/size rejected.
- Unsupported/MIME mismatch rejected.
- Review/test/sample path denied.
- `REVIEW_720` / no release receipt denied.
- Rights unknown / audio unknown denied.
- Symlink traversal/oversize/empty file rejected.
- Same event replay returns idempotent existing event; changed payload conflicts.

### Queue/worker tests
- Two workers cannot claim same job.
- Lease expiry recovery.
- Crash after each irreversible stage.
- Unknown outcome freezes retry until reconciliation.
- Backoff and Retry-After handling.
- DB outbox atomicity.

### Adapter tests
- Use HTTP mocks only. No real API in CI/unit tests.
- Test OAuth state/PKCE, token refresh redaction, invalid scopes.
- YouTube resumable start/chunk/complete and processing poll.
- Instagram container/upload/publish/poll lifecycle for selected Login mode.
- Facebook Page/Reels start/transfer/finish lifecycle.
- TikTok manual export only; assert no outbound TikTok API call.

### End-to-end local
- Start service, import a test fixture marked `NOT_APPROVED`; assert blocked.
- Import a synthetic fully-cleared test fixture with fake release receipt in isolated test DB; preview, draft, approve and fake-publish.
- Stop/restart API and worker during upload stage; reconcile without duplicates.
- Verify no write outside publisher local data root and no generator file changed.

## Live tests

Live tests are manual operator events and are never part of unattended test suite. Require developer-app credentials, account IDs, platform test setup, explicit operator approval and a test media asset with confirmed rights. YouTube private/unlisted; Meta developer/test Page or account where possible. TikTok API is disabled in V1.

## Acceptance gates

- A: Service runs independently; generator remains runnable when service is stopped.
- B: Contract/ingestion/idempotency pass; no path traversal; no accidental `REVIEW_720` import.
- C: Review/approval binds exact media/copy/account/privacy/disclosures.
- D: Fake adapters demonstrate all state transitions and unknown-outcome safety.
- E: One platform live test on a test account; operator verifies result manually; no public post.
- F: Production readiness (Postgres, secrets, backup, monitoring, restore, runbooks) separately accepted.
- G: Additional platform adapters accepted individually. TikTok remains manual-only until eligibility gate passes.
