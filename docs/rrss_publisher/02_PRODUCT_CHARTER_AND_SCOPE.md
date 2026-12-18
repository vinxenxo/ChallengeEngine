# 02 — Product charter, personas and scope

## Product statement

RRSS Publisher is an optional publishing service that takes a final, rights-cleared video produced by the software, lets an operator review metadata and target profiles, and submits explicitly approved posts to connected social accounts. It handles platform-specific upload, processing, state reconciliation, audit, scheduling and operational errors.

## Problem / intended value

The video generator should remain focused on deterministic authoring and media production. Publishing has different failure modes, permissions, credentials, rate limits and operator decisions. Moving those concerns to a satellite service prevents social API outages or policy changes from breaking video generation.

## V1 user / account model

- One organisation/workspace controlled by the operator.
- Multiple authorised social accounts may be connected under that organisation.
- No public self-service onboarding, billing, customer isolation or SaaS multi-tenancy in V1.
- A human operator is the publisher administrator and approver.
- Later multi-tenant productization requires a separate architecture/security decision and platform review.

## Functional scope

1. Explicitly import a completed video and a `VideoReady` metadata manifest.
2. Copy the file to publisher-owned storage; validate hash, file type and metadata.
3. Store an immutable asset revision and complete audit trail.
4. Record connected platform accounts and token health without exposing secrets.
5. Select a distribution profile from publisher-side configuration.
6. Generate platform-specific copy previews and media preflight reports.
7. Require human approval before publication or scheduling.
8. Run durable jobs using adapter interfaces, with status polling/reconciliation.
9. Support YouTube and Meta API adapters after credentials and app permissions are configured.
10. Generate a TikTok manual-post package (video/caption/checklist) without Content Posting API calls.
11. Expose status, retry/reconcile, cancellation before irreversible action, logs and metrics.

## Explicit non-goals V1

- No changes to ChallengeEngine generation, editing, rendering, audio/music, RNG, timelines, release governance or C11-C freeze.
- No auto-publish on video completion or on ingest.
- No autonomous public posting, mass posting, engagement automation, comment/DM automation or account growth tactics.
- No TikTok Direct Post/Upload API until use-case eligibility is resolved and an app audit/product review is passed.
- No scrape/browser automation, password login, unofficial API or fake user agent.
- No platform account discovery beyond official OAuth/API scopes.
- No transcoding in the generator. Any optional derived media is created only inside publisher-owned storage and must preserve the master.
- No use of G4/Smoke18 review material as a public deliverable.

## User journey

1. Operator finishes a final video through the production system.
2. Operator exports/imports the video to RRSS Publisher using CLI or an approved future outbox manifest.
3. Publisher verifies file, metadata, rights, provenance and release eligibility; blocked assets remain quarantined.
4. Operator views the asset and edits copy for each platform.
5. Operator selects a preconfigured distribution profile/account, explicit privacy and schedule.
6. Operator previews exactly what will be sent and confirms each destination.
7. Publisher creates idempotent jobs and workers call platform adapters.
8. Publisher tracks `processing` until platform reports a terminal state; uncertain outcomes are reconciled before retry.
9. Operator sees remote IDs/URLs, failure reason, next action and audit history.

## Success measures

- Zero change to generator build/runtime when publisher is stopped or unavailable.
- 100% of imports have verified SHA-256 and immutable revision identity.
- No post can exist without an approval record tied to exact asset revision, account, copy hash and privacy setting.
- No blind retry after an uncertain remote write.
- Provider outages do not lose jobs or alter the source MP4.
- Every live operation has actor, UTC timestamp, request correlation, platform response class and remote identifiers recorded with secrets redacted.
