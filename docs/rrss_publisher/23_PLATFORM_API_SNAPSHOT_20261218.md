# 23 — Platform API snapshot (18 December 2026)

This is a dated research snapshot, not a permanent guarantee. The AI agent must re-open official documentation before coding a live adapter and record exact API version, scopes, endpoints, supported media types, processing/reconciliation behavior and app review conditions.

## YouTube

- `videos.insert` uploads media and metadata; use resumable upload for robust transfer.
- Current reference lists up to 256 GiB for media. Omitted `status.privacyStatus` defaults to public, so always send the explicit approved value.
- Upload guide shows Python client and OAuth 2.0 with the narrow `youtube.upload` scope; resumable protocol can resume after interrupted transfers.
- Upload quota bucket currently defaults to 100 uploads/day and 100/minute/project, but the project must check actual quota in Google Cloud; limits may change.

Official docs:
- https://developers.google.com/youtube/data/reference/rest/v3/videos/insert
- https://developers.google.com/youtube/data/guides/uploading_a_video
- https://developers.google.com/youtube/data/guides/using_resumable_upload_protocol
- https://developers.google.com/youtube/data/guides/authentication

## Facebook

- Graph API Page Videos (reference observed as v27.0) publishes to `/{page_id}/videos`.
- Creating/publishing a Page video needs Page access token from a person with the `CREATE_CONTENT` task and permissions `pages_manage_posts`, `pages_read_engagement`, `pages_show_list`.
- Page Reels use a separate `video_reels` start/transfer/finish workflow. Do not reuse ordinary Page Videos parameters blindly.

Official docs:
- https://developers.facebook.com/docs/graph-api/reference/page/videos/
- https://developers.facebook.com/docs/graph-api/reference/page/video_reels/
- https://developers.facebook.com/docs/graph-api/overview/rate-limiting/

## Instagram

- Meta's 2024 launch of Instagram API with Instagram Login removed the Page requirement for this login model and identifies `graph.instagram.com` plus permissions including `instagram_business_basic` and `instagram_business_content_publishing`.
- The chosen Instagram Login mode and its exact current Reels publishing flow must be rechecked. Do not combine it with Facebook Login permission/host assumptions.
- The usual publishing process is container creation, processing/polling and `media_publish`, but the exact endpoint host/params are bound to the selected API product/version.

Official docs:
- https://developers.facebook.com/docs/instagram-platform/instagram-api/changelog/
- https://developers.facebook.com/docs/instagram-platform/content-publishing/
- https://developers.facebook.com/docs/graph-api/reference/ig-user/media_publish/

## TikTok

- Content Posting API supports Direct Post (`video.publish`) or Upload-to-inbox draft (`video.upload`). Direct Post requires Query Creator Info, showing creator nickname, current privacy choices and interaction settings, and explicit consent on the export page.
- Until API client passes audit, direct posts are private/self-only and additional user/creator caps apply.
- More importantly for this product: current Content Sharing Guidelines say apps must be for a wide audience, not internal-only, and explicitly say a utility for uploading to the accounts the developer/team manages is not acceptable. Therefore no TikTok API in the internal V1.

Official docs:
- https://developers.tiktok.com/docs/en/content-sharing-guidelines
- https://developers.tiktok.com/docs/en/content-posting-api-overview
- https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post
- https://developers.tiktok.com/docs/en/content-posting-api-get-started

## Research rule

No platform-specific constant is copied blindly into code. Store API version/scopes in config and a platform capability snapshot; tests cover known behavior. Recheck docs on adapter implementation and before each API version upgrade.
