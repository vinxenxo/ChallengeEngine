# 20 — Release, deployment gates and rollback

## Release unit

The publisher has an independent semantic version, dependency lock, DB migrations and deployment pipeline. Its version is unrelated to C11-C/C11-D/C11-E release versions.

## Pre-release checklist

- all tests and schemas pass;
- supported Python/runtime/dependency pins recorded;
- database migration upgrade/downgrade tested;
- secrets configured in secret manager;
- public-post flag false by default;
- TikTok API flag false;
- account scopes least-privilege;
- test-account live integration verified by operator;
- backups and restore confirmed;
- alerting and runbooks exercised;
- no dependency edge from generator to publisher;
- service disabled/stopped test demonstrates generator unaffected.

## Rollback

- Disable new ingests and live publish flags.
- Stop workers without deleting jobs or asset storage.
- Revert publisher image to last known good version.
- Apply only reviewed DB migration rollback/forward fix; never drop publication/attempt/audit history.
- Reconcile in-flight uploads before resuming; do not replay `UNKNOWN_OUTCOME` blindly.
- Keep remote posts intact; no bulk delete as a rollback action.

## Independence acceptance

The generator release process must not deploy this service, and publisher deployments must not modify the generator, root toolchain, C11C Suite or production artifacts. Publisher availability is not a readiness dependency for ChallengeEngine.
