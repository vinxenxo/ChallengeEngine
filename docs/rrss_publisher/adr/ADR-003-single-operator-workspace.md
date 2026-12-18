# ADR-003 — Single-organization V1

**Status:** Accepted for V1.  
**Decision:** One operator-controlled workspace with multiple connected social accounts. No public SaaS onboarding or tenant billing in V1.

**Rationale:** Reduces identity, privacy, support and platform approval surface while the workflow is proven. A multi-tenant roadmap requires new threat model and explicit business decision.

**Consequence:** Data model may use an explicit workspace key for future migration, but no arbitrary tenant APIs or tenant self-service are built now.
