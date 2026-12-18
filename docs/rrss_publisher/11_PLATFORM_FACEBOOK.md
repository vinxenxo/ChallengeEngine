# 11 — Facebook Page video / Reels adapter specification

## V1 target

Publish video to an explicitly connected Facebook Page owned/managed by the operator. Do not publish to personal profiles through unofficial or deprecated routes. Keep Page video/Reels adapter separate from Instagram's adapter even where Meta shares OAuth infrastructure.

## Permissions / account requirements

The current Page Videos API reference says publishing requires a Page access token from a person with the Page `CREATE_CONTENT` task and permissions including `pages_manage_posts`, `pages_read_engagement` and `pages_show_list`. The agent must validate exact app-review/advanced-access requirements for the selected Graph API version and test Page.

## Upload workflow

- For ordinary Page video, use the Page video endpoint as currently documented.
- For Reels, use the Page `video_reels` endpoint and its documented start/transfer/finish flow. Persist `video_id`, `upload_session_id`, offsets and transfer phase. Do not treat upload-session acceptance as final publication.
- Explicitly finish the upload and reconcile the published/processing result.
- Keep `published` / scheduling settings explicit and captured in the approval.
- Persist Page ID, video/post IDs and public URL if returned.

## Required controls

- Verify the authorized Page identity and role before enabling it as a destination.
- Use one account-scoped concurrency limit and respect Meta Graph API rate limits.
- Apply platform-specific title/description/caption and AI/branded-content labels where supported.
- Handle Page access token invalidation by pausing the Page queue and requesting reconnection.
- Do not assume a `/{page-id}/videos` upload and a Reels publication share the same request schema.

## Official sources (checked 2026-12-18)

- Page Videos Graph API v27.0: https://developers.facebook.com/docs/graph-api/reference/page/videos/
- Page Video Reels Graph API: https://developers.facebook.com/docs/graph-api/reference/page/video_reels/
- Meta Graph API rate limiting: https://developers.facebook.com/docs/graph-api/overview/rate-limiting/

Pin the chosen Graph API version in service configuration, test against a developer Page, and re-check required permissions before live publishing.
