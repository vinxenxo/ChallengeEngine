# 22 — Open decisions and fixed defaults

## Fixed for V1

| Decision | V1 choice | Rationale |
|---|---|---|
| Product deployment | Separate service/process | Generator independence |
| Tenant model | Single organization; multiple operator-authorized accounts | Avoid SaaS complexity before need is proven |
| Ingress | Explicit CLI import first | No stable generator VideoReady output exists |
| Auto publish | Disabled; human approval per destination | Prevent accidental public posts |
| Queue | DB-backed durable queue | Fewer components, persistent jobs |
| Local dev DB | SQLite single process only | Simple isolated development |
| Production DB | PostgreSQL | Reliable multi-worker leases |
| Local data | `%LOCALAPPDATA%\\RRSSPublisher` | Not inside checkout |
| TikTok API | Disabled; manual export only | Internal-only utility not eligible under current guidelines |
| First platform APIs | YouTube + Meta | Official API paths available subject to credentials/app review |
| Generator integration | None in V1 | No back-dependency |

## Operator/business decisions required before live activation

1. Which exact YouTube channel(s), Instagram professional account(s), Facebook Page(s) are authorized?
2. Who is the named approver and backup approver?
3. What is the default privacy policy for each destination? Default recommendation for tests is private/unlisted/draft as API allows; no implicit public.
4. Which languages, title/description/hashtag templates and per-platform copy rules are desired?
5. What rights evidence confirms distribution permission for generated video, music and third-party assets, countries and expiry?
6. Should every asset be manually reviewed or can a future trusted release profile auto-approve a subset? V1 remains manual.
7. What retention and deletion period applies to master videos, derivatives, logs and account metadata?
8. Where will the production service run (cloud/provider/region/domain) and where will media be stored?
9. What expected monthly volume and max video size/duration should be provisioned?
10. Does the product roadmap intend external creator users? This is a prerequisite to revisit TikTok API, not an assumption.

## Platform setup decisions

- Google Cloud project, OAuth consent screen state, verification needs, redirect URIs and quota.
- Meta app ID, business verification, app mode, exact Graph API version, review permissions and chosen Instagram Login mode.
- TikTok public-product eligibility and app audit only if multi-user creator-facing product is approved.

## Do not block core service skeleton on platform credentials

M1–M4 and TikTok manual export can be implemented with fake adapters. Keep live platform flags off until the operator supplies credentials and approval.
