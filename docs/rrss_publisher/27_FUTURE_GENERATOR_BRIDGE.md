# 27 — Future ChallengeEngine-to-publisher bridge (not V1)

## Why a bridge is deferred

The current checkout does not provide a neutral, release-grade `VideoReady` event emitted by the active production delivery path. Legacy C11-C manifests are not sufficient: they can be review-profile outputs, use absolute local paths and have no hash-bound release receipt, rights contract or event ID. The G4/G5 evidence is not an output delivery contract and does not authorize distribution.

## Allowed V1 interaction

The operator explicitly exports a final MP4 and an authored `VideoReady` JSON manifest, then invokes publisher CLI import. The publisher copies and validates the bytes. This keeps both products independent and proves the full publishing workflow before automating producer ingress.

## Future bridge shape

A small external relay/exporter may be added after a separately approved release-grade delivery contract exists. It must:

1. Read only a documented output bundle whose release status is `APPROVED_FOR_DISTRIBUTION`.
2. Verify the release receipt and exact media hash.
3. Map known, versioned delivery metadata into `VideoReady 1.0` without importing the generator's internal Python/Godot modules.
4. Write to a dedicated exported outbox/object prefix or send a signed event to publisher.
5. Be retryable and idempotent on a stable `event_id`.
6. Be strictly read-only against source media/manifests.
7. Never scan arbitrary `artifacts/**` or infer completion from an MP4 appearing on disk.
8. Never block the generator waiting for social publishing.
9. Have independent tests, failure logs and an explicit on/off switch.

## Explicitly prohibited

- A file watcher over `artifacts/production` or `artifacts/tests`.
- A C11C Suite GUI tab or change to Producer workflow in the first implementation.
- A direct API call from generator to social platforms.
- Publishing `REVIEW_720`, TEST_ONLY, Smoke18, G4 review or non-release products.
- Writing back social status or platform IDs into C11-C manifests.

## Future bridge gate

The operator must authorize a new bridge task with exact source/output contract hash and paths. Before enabling it, prove that the relay cannot modify generator files and that the generator completes normally with publisher stopped/unavailable.
