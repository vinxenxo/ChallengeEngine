# RRSS Publisher — AI implementation specification v1.0

**Status:** implementation baseline prepared; no service code implemented yet.  
**Date:** 2026-12-18  
**Target checkout snapshot:** `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`  
**Target:** a separate, optional publishing service for completed ChallengeEngine video deliverables.

## Start here

1. `00_AGENT_START_HERE.md` — current decisions and exact guardrails.
2. `01_BASELINE_RECONCILIATION.md` — what exists in the checkout, what does not, and evidence pins.
3. `02_PRODUCT_CHARTER_AND_SCOPE.md` — first product scope and exclusions.
4. `03_ARCHITECTURE_AND_COMPONENTS.md` — service topology and runtime model.
5. `04_REPOSITORY_ISOLATION_AND_AGENT_RULES.md` — file write allowlist and non-interference rules.
6. `05_VIDEO_READY_CONTRACT.md` plus `schemas/` and `examples/` — normative input boundary.
7. `06_DOMAIN_MODEL_AND_STATE_MACHINE.md` — entities, lifecycle, idempotency and transitions.
8. `07_INGESTION_AND_MEDIA_VALIDATION.md` — import flow, storage and SSRF/file safety.
9. `08_SECURITY_OAUTH_AND_CREDENTIALS.md` — secrets and account authorization.
10. `09`–`12` — platform adapters and eligibility.
11. `13`–`20` — persistence, API, UX, tests, deployment and runbooks.
12. `21_IMPLEMENTATION_BACKLOG_AND_GATES.md` — ordered build plan.
13. `22_OPEN_DECISIONS.md` and `adr/` — decisions intentionally left open or fixed.
14. `prompts/RRSS_PUBLISHER_AI_AGENT_MASTER_PROMPT_20261218_V1.md` — persistent agent brief.
15. `prompts/RRSS_PUBLISHER_AI_AGENT_START_PROMPT_20261218_V1.md` — first task to paste into the agent.

## Product boundary in one sentence

The publisher is a separate Python service that imports a completed, release-eligible video plus a versioned metadata manifest, stores its own immutable copy, lets an operator approve distribution profiles and platform-specific copy, and publishes through independent platform adapters; the generator does not call or depend on it.

## First-release decisions

- Single organization / operator-owned or operator-authorized social accounts. Not a public multi-tenant SaaS in v1.
- YouTube and Meta (Instagram/Facebook) are the first API adapter targets, subject to developer-app permissions and manual operator credentials.
- TikTok API publishing is **not in v1** for an internal-only utility. Implement a manual export package only. TikTok's current Content Sharing Guidelines explicitly reject a utility whose purpose is uploading to accounts managed by the same team and require an app intended for a wide audience.
- No automatic publication on ingest. Import creates a reviewable asset only. An explicit human approval creates publication jobs.
- Default live-publish feature flag is off. Public publishing requires a separate explicit confirmation.
- No watcher of arbitrary project folders. First ingress is an explicit CLI import; later ingress may use a signed webhook/object-store event.
- No C11-C, C11-D, C11-E, C6/C7, Godot, PySide, D3 or C11C Suite imports/dependencies.

## What this package is not

It is not a change to the ChallengeEngine generator, a Smoke18 task, a D+E gate, a sixth C11C Suite surface, an authorization to publish existing artifacts, a platform API approval, or a working implementation. It is the normative build specification for an AI agent operating inside the supplied checkout.

## Normative precedence

1. This RRSS specification governs only `services/rrss_publisher/**`, `tests/rrss_publisher/**`, and `docs/rrss_publisher/**`.
2. Existing project authority remains governed by the current C11-E handover and frozen source contracts.
3. Platform policies and API requirements must be rechecked against official linked docs immediately before enabling a live adapter; platform documentation may change after this snapshot.
4. A platform's API documentation never overrides the operator's release/right/approval gate.

## Package integrity

`OVERLAY_MANIFEST.json` and `SHA256SUMS.txt` enumerate the exact files and hashes. The overlay contains documentation and an empty service entrypoint README only; it does not contain production source code or credentials.
