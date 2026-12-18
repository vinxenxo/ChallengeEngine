# 25 — Definition of done for the agent

A development milestone is not done because the API returns 200 or the code compiles. It is done only when the corresponding tests, docs and evidence are complete.

## Service core

- Starts/stops independently of ChallengeEngine.
- No import or dependency on generator modules or C11C Suite.
- Separate environment and runtime-data directory outside checkout.
- Versioned VideoReady schema and immutable import pipeline.
- Release, rights, disclosure and media-validation gates fail closed.
- Idempotent event ingest and publication creation.
- Approval is hash-bound to exact payload and target.
- Durable queue, lease, crash recovery and unknown-outcome reconciliation.
- Fake adapters fully testable offline.
- TikTok manual export; no TikTok API calls.

## Live adapters

For each enabled provider:
- current official docs and app permissions recorded;
- OAuth state/token lifecycle secure;
- account identity shown and operator-authorized;
- media preflight passed;
- one controlled private/test publication manually approved;
- provider processing and remote ID reconciled;
- token revoke/rate limit/timeout recovery tested or simulated;
- no duplicate publication observed;
- public posting remains separately gated.

## Evidence/reporting

- exact source tree changes and SHA list;
- tests and counts, environment versions;
- API version/scope snapshot;
- data migration and rollback result;
- provider manual verification references without credentials;
- generator non-interference evidence;
- open blockers and operator decisions.
