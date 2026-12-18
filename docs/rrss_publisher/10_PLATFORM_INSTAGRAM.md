# 10 — Instagram adapter specification

## V1 target

Publish Reels to a connected Instagram professional account through an official Meta API path. Prefer Instagram API with Instagram Login for a professional account where the current product/API configuration supports the needed publishing endpoint. Keep this adapter independent from Facebook Pages; do not assume an associated Page when using Instagram Login.

## Login-mode decision

The Meta platform has more than one Instagram authorization path. The current docs describe Instagram Login separately, with host `graph.instagram.com` and permissions such as `instagram_business_basic` and `instagram_business_content_publishing`. The older Facebook Login/Graph path uses a linked Page and a different permission/host setup. The implementation must choose one mode, write an ADR recording the exact app product, API version, host, permission names, redirect URI and account eligibility, and never mix fields/hosts/scopes across modes.

## Reels flow (conceptual)

1. OAuth-connect an eligible professional account and persist its remote account ID.
2. Fetch current account/capabilities before publishing.
3. Prepare the required media URL or supported resumable-upload mechanism. Public-media fetch requirements and supported upload paths are API-version-specific; do not accept arbitrary external URLs.
4. Create a media container with Reels-specific parameters and approved caption.
5. Poll container processing status until it is ready or fails.
6. Publish through the corresponding `media_publish` endpoint using the container/creation ID.
7. Persist remote media ID and reconcile final state.

The actual endpoint, host and permission names must be taken from the chosen official Login mode at implementation time. The adapter must not ship with undocumented guessed endpoint paths.

## Content / privacy / limits

- Verify professional-account eligibility, publishing authorization and current rate limits.
- Create a platform-specific preview. Hashtags and caption are independent of YouTube/Facebook.
- Apply the correct AI-generated/paid partnership disclosures where available and in the operator review checklist.
- Check current Reels length, file-size, dimensions, frame-rate, codec and audio constraints at runtime or against a versioned profile.
- If a public pull URL is required, use a short-lived URL from publisher-owned storage, allowlisted host and restricted object key. Do not expose local Windows file paths.

## Errors and state

Container creation, upload, processing and publish are distinct persisted stages. A timeout after `media_publish` is `UNKNOWN_OUTCOME`; reconcile by known container/media IDs before any new publish operation. Do not create a second container automatically when the old one may have published.

## Official sources (checked 2026-12-18)

- Instagram API changelog: https://developers.facebook.com/docs/instagram-platform/instagram-api/changelog/ (launch of Instagram Login, separate host and permission family)
- Graph API `media_publish` reference: https://developers.facebook.com/docs/graph-api/reference/ig-user/media_publish/
- Instagram content publishing guide: https://developers.facebook.com/docs/instagram-platform/content-publishing/
- Meta sample Reels publishing API: https://github.com/fbsamples/reels_publishing_apis

Before implementation, agent must verify the exact current guide for the selected Login mode and write it into `PLATFORM_API_SNAPSHOT.md`. Do not infer the current API from the 2024 changelog alone.
