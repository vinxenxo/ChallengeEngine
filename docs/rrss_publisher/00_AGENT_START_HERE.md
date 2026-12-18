# 00 — Agent start here

## Assignment

Build a stand-alone RRSS publishing service inside the current ChallengeEngine checkout. The service is a satellite product. It must remain independently installable, runnable, testable and deployable. It must not be a new internal dependency of video generation.

## Baseline used

- Snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`
- SHA-256: `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`
- ZIP members: 31,797; uncompressed payload: 272,085,721 bytes; `ZipFile.testzip() = None`.
- The snapshot is a read-only reference, not an instruction to extract over the checkout.

## Current truth from that snapshot

- There is no `services/` directory and no `docs/rrss_publisher/` directory.
- There is no RRSS publishing service, no VideoReady producer contract, no OAuth account manager and no platform publishing worker.
- The repository already has a legacy C11-C `production_manifest.json` and a human-oriented `*_social.txt` sidecar in an E4C qualification product. That manifest points to an absolute Windows path, declares `delivery_profile=REVIEW_720`, `audio_enabled=false` and includes an old FFprobe payload. The sidecar is not a schema and its captured text has an encoding/mojibake issue. Neither is a valid automatic publishing input.
- The root documentation describes social sidecars as copy/paste metadata, not network publishing.
- Smoke18 G4 visual work is accepted by operator attestation, but G4 generated review evidence, not release-authorized final MP4 deliverables. Its receipt says dispatch false, G5 false and release authority NONE.
- The G5 plan is prepare-only and has no publishing authorization. It is not a release signal.

## Mandatory first response before coding

The agent must inspect the checkout and report:
1. whether `services/rrss_publisher`, `docs/rrss_publisher`, `tests/rrss_publisher` already exist;
2. whether the listed source pins still match;
3. whether the current C11-E handover is newer than the snapshot (read current, do not overwrite);
4. whether any new production-ready VideoReady export contract has appeared since this baseline;
5. a concise implementation plan and any blockers.

Do not start a code change if source pin reconciliation fails or an existing path collision is found.

## Fixed v1 product boundary

The service starts as one operator-owned workspace, with one or more social accounts explicitly connected by the operator. It is not a SaaS for arbitrary customers in v1. Platform credentials are service-owned and never passed from the generator. Each publication destination and privacy value is selected and approved in the publisher.

### Allowed first integrations

- YouTube Data API upload via OAuth 2.0 and resumable upload.
- Meta: Facebook Page video/Reels and Instagram professional account publishing, each as a separate adapter and OAuth/profile path. Pick and pin one Instagram Login method; do not mix Instagram Login with Facebook Login host/permission assumptions.

### TikTok

Do not implement Content Posting API Direct Post or Upload in this v1 scope. The official Content Sharing Guidelines state that clients must be intended for a wide audience, not internal-only, and explicitly reject an upload utility for accounts managed by the user's team. Provide a manual export bundle for the operator. Revisit only after an explicit product decision to make the publishing application generally available to authentic creators and after API eligibility/audit.

## First development vertical slice

1. Separate FastAPI service shell + independent config + liveness/readiness.
2. CLI-based, explicit local import of a single finished MP4 plus metadata JSON.
3. Copy into publisher-owned storage outside the checkout; compute SHA-256; validate metadata and rights; persist asset and audit event.
4. Admin review page / API to inspect asset and prepare a target-specific draft. No live network call.
5. Fake adapters and deterministic tests.
6. Only after explicit operator approval and developer-app setup: real YouTube/Meta private/test publish flows.

## Do not

- modify or import project generator code, `core/`, `tools/c11d/`, `definitions/`, `profiles/`, `c11c-suite/`, release policy or frozen C11-C files;
- add a publisher tab to C11C Suite or a new C11C operational surface;
- scan `artifacts/production`, `artifacts/tests`, `artifacts/qa`, `artifacts/work` or project directories for MP4s;
- ingest `REVIEW_720`, review PNGs, Smoke18 samples, test/evidence products, temporary files or unapproved deliverables;
- change `AGENTS.md`, root `README.md`, root dependencies or global toolchain config;
- publish, schedule, delete or modify any real social post without an explicit operator approval;
- store OAuth tokens, client secrets, account passwords, test videos or runtime database in the checkout;
- use TikTok API in v1.

See `04_REPOSITORY_ISOLATION_AND_AGENT_RULES.md` and the master prompt.
