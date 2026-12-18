# ADR-004 — Platform order and TikTok eligibility

**Status:** Accepted for V1.  
**Decision:** YouTube first, Meta Instagram/Facebook next, TikTok manual export only.

**Rationale:** Current TikTok Content Sharing Guidelines reject an internal-only utility for accounts managed by the developer/team, and require a wide audience creator product. We will not build around a disallowed use case.

**Reopen:** only after public creator-facing product decision, UX proof, official app registration/approval and Content Posting API audit. The worker must still obtain creator info and explicit per-post consent.
