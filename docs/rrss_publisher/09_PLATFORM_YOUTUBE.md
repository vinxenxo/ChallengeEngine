# 09 — YouTube adapter specification

## V1 target

YouTube Data API v3 `videos.insert` with OAuth 2.0 and resumable upload. Initial real-account tests must use `private` or `unlisted` unless the operator explicitly approves public visibility. Always send `status.privacyStatus`; the API default is `public` when omitted.

## Authorization

Use the narrow upload scope `https://www.googleapis.com/auth/youtube.upload` unless a separately approved requirement justifies a broader scope. Use a server-side OAuth flow for the hosted service and secure refresh-token storage. Resolve the authenticated channel/account before allowing an account record to be selected.

## Upload workflow

1. Query account/channel identity and validate connected grant/scopes.
2. Validate content copy and target-specific metadata.
3. Initiate resumable `videos.insert` with explicit `snippet` and `status` parts.
4. Persist the resumable session reference securely (it can be sensitive) and upload in resumable chunks.
5. On successful response, persist remote video ID and `PROCESSING` state.
6. Poll `videos.list`/processing status as permitted until processing outcome is terminal.
7. Mark `PUBLISHED` only when provider state confirms upload/publication; retain remote ID/URL.
8. On a network timeout after initiation/upload, reconcile using persisted upload session and remote identifiers before retry.

## Metadata and policy

- Title/description/tags/category are platform-specific, rendered and approved.
- Explicit privacy always; no implicit public default.
- Any AI, sponsorship or paid promotion labels must follow current platform fields/policy. If unsupported in the chosen upload endpoint, require the operator's manual checklist/confirmation.
- Validate file size/type and metadata against current Data API documentation, not copied limits from an old blog post.
- Respect per-project upload quota and API rate limiting; expose quota exhaustion as a resumable blocked/retryable state, not as media corruption.

## Errors

- `401/invalidCredentials`: refresh/reconnect; pause account queue.
- `403/insufficientPermissions` or quota: classify separately; do not spin retry.
- `4xx` invalid metadata: permanent until operator edits and re-approves copy.
- `5xx`/network timeout before side effect: retry with bounded exponential backoff and jitter.
- Timeout after remote side effect may have occurred: `UNKNOWN_OUTCOME` and reconciliation; do not blind retry.

## Official sources (checked 2026-12-18)

- `videos.insert`: https://developers.google.com/youtube/data/reference/rest/v3/videos/insert
- Upload guide (last updated 2026-11-23): https://developers.google.com/youtube/data/guides/uploading_a_video
- Resumable protocol: https://developers.google.com/youtube/data/guides/using_resumable_upload_protocol
- OAuth authorization: https://developers.google.com/youtube/data/guides/authentication

The adapter must recheck these sources and pin tested client/API behavior before enabling live publication.
