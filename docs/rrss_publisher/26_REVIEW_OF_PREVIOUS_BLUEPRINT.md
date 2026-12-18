# 26 — Review and revision of RRSS Publisher Blueprint V1

## Executive finding

The prior `RRSS_PUBLISHER_BLUEPRINT_V1_20261218.zip` was a sound vendor-neutral starting point: independent service, `VideoReady` contract, orchestrator/adapters split, secret isolation, durable state, retry discipline and a TikTok eligibility warning. It was written for an external team and was not grounded in the actual ChallengeEngine checkout. This V2 agent pack retains the good architecture but converts it into an implementation specification for an AI agent operating inside the current Windows checkout.

## Retained decisions

- Separate service and independent deployment.
- Producer facts are distinct from publishing destinations.
- No secrets or platform IDs supplied by the generator.
- Human approval and target-specific copy.
- Durable jobs, idempotency, remote reconciliation and `UNKNOWN_OUTCOME`.
- Platform adapters are separate from orchestration.
- Rights, disclosures and platform constraints block publication.

## Material changes required by the actual checkout

1. **The service does not yet exist.** The baseline has no `services/` folder, publisher runtime, OAuth manager, API queue or VideoReady integration.
2. **There is no approved producer-to-publisher event.** The observed legacy `production_manifest.json` is C11-C producer output and the sidecar is plain text. The sample is `REVIEW_720`, audio disabled, uses absolute Windows paths and carries no stable event/hash-bound release-eligibility contract. It cannot be treated as a final publishing asset.
3. **G4/G5 are not publication authorization.** The G4 receipt records `dispatch_invoked=false` and `release_authority=NONE`; G5 remains prepare-only/unapproved. Review PNGs are not publishable video assets.
4. **Repository rules matter.** `c11c-suite` is the established operator shell and has an explicit “no sixth operational suite” rule. The publisher must be a separate process, not a C11C Suite tab or another in-process workflow.
5. **Root `AGENTS.md` is stale relative to V66.** It is dated 2026-11-25 and still says Smoke18 is active/unaccepted. Do not edit it for this spin-off; read the newer C11-E authority and keep the RRSS scope separate.
6. **Local-first implementation is needed.** The agent works on Windows. Begin with explicit CLI import and a local isolated service; use a production-ready PostgreSQL/object-storage architecture as the deployment target.
7. **Platform order clarified.** YouTube first, then Instagram/Facebook with separate Meta adapters and a recorded Login mode. TikTok API disabled for internal-only use; manual export only.

## Gaps filled in V2

- Agent-specific write allowlist, prohibited areas, work sequencing and reporting contract.
- Reconciliation against exact baseline hash and actual file pins.
- Release eligibility receipt binding, rights and AI-disclosure hard gates.
- Explicit distinction between asset ingest, draft publication, approval, upload, processing and published state.
- Media custody, path traversal/SSRF rules and local Windows storage boundary.
- DB leases/outbox, crash recovery and unknown-outcome protocol.
- Admin workflow, audit log, backup/restore, production operations and rollback.
- Contract schema, example, OpenAPI draft, fixed ADRs and implementation gates.

## Intentional open decisions

The operator still needs to supply real social account identities, approver, privacy policy, rights evidence, retention period, cloud/region and target volume. These are not technical defaults. The initial service must still be buildable without them through fake adapters and local fixtures.

## Disposition

The previous package is superseded as the implementation authority by this AI Agent Documentation Overlay V1. Preserve it as historical design input; do not install both packages into overlapping paths. This pack's version name refers to the first AI-agent-grounded spec, not to the earlier external-team V1.
