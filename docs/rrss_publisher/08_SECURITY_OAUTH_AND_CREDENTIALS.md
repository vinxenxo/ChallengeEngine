# 08 — Security, OAuth and credential lifecycle

## Threat model summary

Assets at risk: social account control, refresh tokens, private/public posts, unpublished video, rights evidence, user metadata, signed object URLs and admin sessions. Threats include token theft, cross-account posting, SSRF, replayed ingest events, duplicate posts, malicious media, compromised admin session, logs leaking secrets and supply-chain compromise.

## OAuth rules

- Use official OAuth flows only; never request or store social account passwords.
- Use Authorization Code flow, `state` anti-CSRF and PKCE where supported. Validate exact redirect URI, issuer, audience and callback state.
- Request minimum scopes for upload/publishing only; don't request comments, DMs, insights or ad scopes in the first release unless an independently approved feature requires them.
- Bind grants to one explicit social account and store platform remote ID, display name and scopes.
- Refresh tokens server-side; serialize refresh to avoid races; handle revocation/rotation; do not log token values.
- OAuth callback codes and state values must be redacted from access logs.
- A disconnected account pauses new jobs; already uploaded/processing items move to reconciliation.

## Secret storage

- Development: secrets supplied through local environment or OS credential store. `.env` must remain outside source control; only `.env.example` is allowed in repo.
- Production: secret manager/KMS. Encrypt token material at rest with a separately stored key; rotate keys using envelope encryption.
- Never store live tokens in SQLite dumps, JSON sidecars, logs, test fixtures or artifacts.
- API responses show credential health and scopes, never raw values.

## Ingest authentication

V1 CLI is operator-local. Future webhook ingress requires HMAC-SHA256 or mTLS, timestamp freshness window, unique nonce, constant-time signature comparison, key ID rotation and replay storage. Body signature covers exact bytes and contract version.

## Admin security

- V1 must have authentication enabled by default; local loopback is not a substitute for auth if bound beyond 127.0.0.1.
- Use secure, HttpOnly, SameSite cookies; CSRF protection for state-changing UI forms; rate-limit OAuth and approval endpoints.
- Role model can begin with `ADMIN` and `OPERATOR`; no anonymous write route.
- Approval is a separate action from editing. Public visibility is explicit, never default.
- Audit records include actor IDs, request IDs and changed fields, but secrets/codes are masked.

## SSRF and local filesystem

Never fetch arbitrary user URLs. Prefer CLI import and service-owned object keys. If future object pull is introduced, implement the allowlist, DNS/IP/redirect protections in `07_INGESTION_AND_MEDIA_VALIDATION.md`. Reject `..`, symlink/junction escapes and unexpected device/network paths on local import.

## Dependency and process safety

Pin service dependencies separately. Run as a low-privilege service account; mount only publisher data/config directories. API process must not have write access to generator artifacts. Worker needs only publisher storage and outbound HTTPS to allowed platform hosts. Set egress allowlist in production where feasible.

## Privacy and legal controls

Collect only metadata required to publish and audit. Provide account disconnect and data retention controls. Rights to video/audio/music, disclosures, territory and expiry are hard gates. The publisher is not a legal rights authority; it records operator evidence and blocks unknown rights by default.
