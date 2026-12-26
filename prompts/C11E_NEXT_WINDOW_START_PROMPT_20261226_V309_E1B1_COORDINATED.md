# C11E Next Window Start Prompt V309 — E1B1 coordinated candidate

Continue the C11E Smoke18/G5 roadmap from Master Handover V84.

First validate, do not install, `C11DE_E1_COORDINATED_INTEGRATION_20261226_V1.zip` with its exact SHA-256 and read-only preflight. The preceding Windows evidence is E1 binding 21/21, PS51 AST PASS, source pins 12/12, and H4 protected pin evidence 25/25.

The candidate contains E1 service + Producer GUI + CLI as one coordinated replacement set; helper V1 and tests are ADD_ONLY. E1 creates the source-pinned adjacent family binding; the sealed intent status remains NOT_CONNECTED_E1. GUI/CLI both consume binding output through the pinned E1 service and GUI validates semantic binding parity via E1. H2 V1 is immutable and no longer used by this live E1 path.

Drill A/V GUI and CLI entrypoints are explicitly held until separate authorization. No adapter, media, runtime, audio, mux, C++ or release activity. Only after read-only preflight PASS may the operator separately authorize the exact three-source replacement set. Do not assume approval from prior continuation authorization.
