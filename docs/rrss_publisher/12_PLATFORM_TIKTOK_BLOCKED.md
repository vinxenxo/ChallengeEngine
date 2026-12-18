# 12 — TikTok: eligibility gate and V1 manual export

## V1 decision: no Content Posting API adapter

The project currently needs a publisher operated by the same team that manages the social accounts. TikTok's official Content Sharing Guidelines (checked 2026-12-18) state that API clients should serve authentic creators, be intended for a wide audience rather than internal groups/private use, and explicitly list a utility tool for uploading content to accounts managed by the developer/team as unacceptable.

Consequently, do not implement TikTok Content Posting API Direct Post or Upload for the current internal-only V1. Do not try to evade this restriction through another account, unofficial endpoint, browser automation, mobile automation or a hidden API.

## V1 allowed capability

Implement `tiktok_manual` as an export package only:
- verified MP4 copy from publisher storage;
- approved TikTok-specific caption text, with length estimate;
- cover/thumbnail file if generated and approved;
- disclosure/music/rights checklist;
- a human-readable upload checklist and asset hash;
- status `MANUAL_ACTION_REQUIRED`, never `PUBLISHED`.

The operator manually uses TikTok's official application or web UI. The service records that the package was exported; it must not claim to know whether a user posted it.

## Future reopen gate

Reopen API integration only if the product decision changes to a generally available creator-facing product, not merely an internal uploader. Before code, produce:
1. intended audience and access model;
2. public product UX prototype demonstrating video preview, editing, creator account identity, current privacy options, interaction settings and explicit consent;
3. original-content rights and AI/disclosure handling;
4. app registration/product enablement and exact scopes;
5. documented TikTok Content Posting API audit path and approval evidence;
6. operational limits, creator/user caps and support process.

If TikTok rejects the application, retain manual export as the supported method. No automatic job should be queued to TikTok API in V1.

## If the gate later opens

The current TikTok docs describe `video.publish` for Direct Post and `video.upload` for an upload-to-inbox draft. Direct Post requires Query Creator Info before each post and an export UI that displays the creator nickname, privacy options and interaction settings, plus explicit consent. Unaudited API clients have private/self-only restrictions and user/creator caps. A worker cannot bypass this UX.

## Official sources (checked 2026-12-18)

- Content Sharing Guidelines: https://developers.tiktok.com/docs/en/content-sharing-guidelines
- Content Posting API overview: https://developers.tiktok.com/docs/en/content-posting-api-overview
- Direct Post API: https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post
- Getting started: https://developers.tiktok.com/docs/en/content-posting-api-get-started
