# ADR-007 — Publisher never mutates source media

**Status:** Accepted for V1.  
**Decision:** Publisher copies source MP4 into its own content-addressed store and treats both source reference and copied original as immutable. Any transcode is a derivative with provenance/hash.

**Rationale:** Publishing failures must not affect media generation or existing production artifacts. Retry and reconciliation must use the exact same bytes unless a new asset revision is created.
