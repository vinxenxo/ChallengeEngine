# 21 — Ordered AI-agent implementation backlog

## M0 — Repository reconciliation (no code)

- Recompute the baseline pins and inspect current handover.
- Confirm target paths are absent or identical to this overlay.
- Report current production output contract; do not assume `production_manifest.json` is publish-ready.
- Record any post-baseline changes and identify whether a real release-grade video fixture exists.
- Acceptance: written audit report; zero source writes.

## M1 — Standalone skeleton

- Independent `services/rrss_publisher` Python project, service-specific dependencies/lock.
- Config model, logging redaction, liveness/readiness, health command.
- CLI shell, app factory, settings tests.
- No OAuth, no live provider calls, no generator imports.
- Acceptance A from test strategy.

## M2 — Contract, ingest and custody

- Implement JSON Schema + Pydantic validation for VideoReady 1.0.
- CLI import with explicit MP4 and JSON; staging/copy/hash; media probe adapter; immutable asset revision.
- Reject REVIEW/test/evidence/release-ineligible/rights-unknown material.
- SQLite dev DB and migration path; unit/integration tests.
- Acceptance B.

## M3 — Domain, review and operator API/UI

- Asset detail, preview, platform-account records, distribution profile and copy overrides.
- Explicit approve/reject tied to asset hash/account/copy/privacy/disclosures.
- Audit events and normalized publisher result.
- No real publish yet.
- Acceptance C.

## M4 — Durable job engine and fake adapters

- DB queue with leases/outbox, worker process and reconciliation state machine.
- Fake adapter exercising accepted/processing/published/timeout/unknown/error.
- Crash/restart and duplicate tests.
- Acceptance D.

## M5 — YouTube adapter

- Recheck current official docs, write platform API snapshot and version pin.
- OAuth connect/account identity; private/unlisted test upload; resumable handling; processing polling; token revoke recovery.
- Only after operator supplies developer app credentials and grants explicit live-test approval.
- Acceptance E for YouTube.

## M6 — Meta adapters

- Record one Instagram Login mode and exact permissions/host/version. Build Instagram Reels flow.
- Build Facebook Page video/Reels flow separately, test Page task/permissions and upload stages.
- Private/test environment where the platform supports it; manual operator review.
- Acceptance G individually per adapter.

## M7 — TikTok manual export

- Export approved MP4 and caption/cover/checklist bundle.
- Persist `MANUAL_ACTION_REQUIRED`; no API network client.
- Test no outbound TikTok API call.

## M8 — Production hardening

- PostgreSQL, S3-compatible storage, secrets/KMS, container, backup/restore, monitoring, egress controls, account limits, service SLOs.
- Security review and operational rehearsal.
- Acceptance F.

## M9 — Future producer bridge (separate approval)

- Only after C11-C/D+E has a release-grade VideoReady export/receipt contract.
- Implement external read-only exporter/relay or signed outbox. The generator never calls publisher directly and never waits on social API.
- Add contract compatibility tests and exact `APPROVED_FOR_DISTRIBUTION` receipt validation.
- No automatic scanning of internal artifact directories.

## M10 — Optional multi-tenant product decision

Separate architecture decision, tenant-isolation threat model, creator self-service onboarding, policy/app review and data governance. Do not implement speculatively during V1.
