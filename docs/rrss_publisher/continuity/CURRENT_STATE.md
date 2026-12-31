# RRSS Publisher current state

M1–M3 validation is complete for the local vertical slice. VideoReady 1.0 is producer-neutral and separates rights, receipt eligibility and publisher review state. Explicit ingest copies and hashes source bytes, probes media, preserves originals and uses logical assets over deduplicated blobs. SQLite V1→V2 migration preserves legacy assets and audit rows.

No social credentials, network publishing or OAuth are configured. The editorial workflow is implemented and tested locally only; no production publication is live. Storage and database remain runtime-configured outside the checkout.

M4 editorial draft/review/approval flow is implemented locally. Approval is bound to the exact content hash and editing increments the version and returns the draft to DRAFT. Publication remains disabled.

M4 final validation slice now stores the approved asset SHA-256, preserves invalidated approval history, uses strict Pydantic draft input models, and has TestClient coverage for health/assets/draft validation.

M5 first hardening slice: simulation completion is distinct from external success; jobs receive unique lease tokens and job completion plus attempt recording is transactional. Publication remains disabled.
