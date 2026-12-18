# 15 — Admin UX and operator workflow

## Required screens

1. Overview: queued, scheduled, processing, published, blocked and unknown publications; account health; last errors.
2. Assets: filename, asset/revision, hash, release receipt status, rights, media probe, source provenance and ingest timestamp.
3. Asset review: video preview, title/description/hashtags, disclosure and rights status, no social post action on the same screen as unreviewed content.
4. Connected accounts: platform, display name, remote account/Page ID, scopes, token expiry/health and disconnect. Never display tokens.
5. Distribution profiles: explicit platform/account selection, copy templates and platform policies. Changes are audited.
6. Publication preview: exactly what each platform will receive, file derivative, account identity, privacy, disclosures, schedule and warnings.
7. Approval: explicit checkbox/confirmation per destination; approval record binds exact hashes and parameters.
8. Publication status: remote IDs, URL, processing progress, retry/reconcile action and full redacted audit trail.
9. TikTok manual export: download bundle and instructions; status remains manual action required.

## Approval policy

- No auto-approval or auto-publish in V1.
- Ingest and preview are non-publishing.
- First live tests must be private/unlisted/test Page as supported.
- Public visibility requires a distinct explicit confirmation and a clear statement of the remote destination/account.
- If asset bytes/copy/privacy/disclosures/account change after approval, invalidate approval and require review again.
- If rights, release evidence, audio license, platform eligibility or AI disclosure is unknown, block the publication.

## Scheduling

Schedule is stored in UTC with original timezone shown to operator. Reconfirm account health and policy just before job execution. If token expired or provider policy data changed, pause instead of silently publishing later.
