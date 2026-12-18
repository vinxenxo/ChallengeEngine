# ADR-002 — Explicit CLI ingress before producer bridge

**Status:** Accepted for V1.  
**Decision:** First ingress is `rrss-publisher ingest --video PATH --manifest JSON`; it copies bytes to publisher storage, verifies hash and records the asset. No folder watcher and no generator-side callback.

**Rationale:** The supplied checkout has no stable neutral producer contract. Its legacy C11-C manifest uses absolute Windows paths and a human social text sidecar; the observed example is `REVIEW_720`, audio disabled and a qualification artifact. G4 is review output, not a release package.

**Future:** once a release-grade product manifest is approved, add a read-only exporter/relay that emits VideoReady. No changes to C11-C freeze or core production are authorized by this ADR.
