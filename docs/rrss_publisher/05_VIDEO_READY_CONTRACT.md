# 05 — VideoReady producer contract 1.0 (normative)

## Purpose

`VideoReady` describes a completed asset and the evidence required before the publisher may consider it for distribution. It does not choose platform, account, privacy, timing or publish operation. It is not a job command.

The normative JSON Schema is `schemas/video-ready-1.0.schema.json`; the publisher validates it strictly. `additionalProperties=false` prevents silent unknown fields except the explicitly namespaced `extensions` object.

## Important fields

- `event_id`: stable UUID for delivery retries of the same event.
- `asset_id` + `asset_revision`: logical identity and immutable revision. Changed bytes always require a new revision.
- `media.sha256` / `size_bytes`: computed or independently verified against bytes actually ingested. Never trust the producer declaration alone.
- `release_eligibility`: explicit, hash-bound evidence that the final product is approved for distribution. Missing/unknown/NOT_APPROVED blocks publication.
- `media.object_ref`: optional future object-store reference. It contains no credential and must point to a publisher-approved source. For local CLI import, the MP4 path is a CLI argument, never a JSON field.
- `copy`: base copy only; the publisher creates per-platform overrides and renders a preview.
- `rights`: video and audio must be cleared or audio not applicable; `UNKNOWN` blocks distribution. Territories and expiry are checked against target account market.
- `disclosures`: AI-generated and partnership claims are explicit booleans. The agent must not infer them from the file or product name. Platform-specific labels are resolved by adapter rules and operator confirmation.

## Prohibited payload fields

No `platform`, `target`, `account_id`, social account name, `privacy`, `scheduled_at`, `publish_now`, OAuth token, password, client secret, user profile path, local filesystem path, arbitrary source URL or adapter parameters. The publisher control plane supplies those values.

## Ingress modes

### V1 — Local CLI import

`rrss-publisher ingest --video <absolute-file-path> --manifest <video-ready.json>`.

The importer validates path existence, rejects paths inside temp/review/test directories and explicitly checks the release receipt. It copies the video into publisher-owned storage under a generated asset key; computes SHA-256 on copied bytes; compares declared hash/size; probes media using a pinned external probe tool only if configured; then persists the asset. It never writes to the source file or project output directory.

### Future — Object-reference event

An authenticated `POST /api/v1/events/video-ready` accepts the same contract with `media.object_ref` resolving only through an allowlisted storage adapter. Webhook authentication must use signed timestamped body/HMAC or mTLS, nonce/replay checks and key rotation. Do not implement arbitrary URL fetch.

## ACK semantics

- `202`: event schema valid, source authorized, content durably recorded; no post is created and nothing is published.
- `200` with existing asset/event reference: idempotent duplicate event.
- `400`: malformed schema.
- `401/403`: unauthenticated or source unauthorized.
- `409`: event identity conflicts with different content/hash.
- `422`: rights/release/media/policy block.

## Compatibility

- Additive optional fields require minor contract version only after compatibility tests.
- Required field, type, meaning or identity changes require a new major schema and explicit dual-read plan.
- Never map legacy `production_manifest.json` or `*_social.txt` automatically to this contract.
- A future C11-C/D+E exporter must be read-only and independently approved. It can emit this contract; it cannot make a REVIEW or TEST_ONLY artifact eligible.
