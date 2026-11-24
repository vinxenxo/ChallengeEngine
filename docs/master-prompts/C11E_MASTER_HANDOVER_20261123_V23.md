# C11-E Master Handover — V23 — 2026-11-23

Continue the active ChallengeEngine checkout at `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Active checkout is the only working authority. NIGHTLY/evidence ZIPs are read-only references and must never be extracted over the checkout. Do not inspect Git status/HEAD/branch/commits. Operator manages commits. Enforce SHA-256 source pins.

Read first: Current Authority V218, Phase Ledger V28, L4 Attempt 3 live-renderer Runbook V1, Smoke18 Roadmap V123, Evidence Ledger V2, and the Attempt 2 root-cause incident record.

## Accepted predecessor work — do not repeat

E4A/B/C/E5; L2 V5 technical composition; L3 65/65; L4 executor V1 install 20/20 and focused suite 48/48; Gate V3.1 91/91 and install 16/16. Attempt 2 adapter installation V2 14/14 ADD_ONLY and its native prep audit 17/17 are accepted. Do not rerun the old suites or Attempt 2 runner.

## Current L4 failure and exact fix

Attempt 2 passed preparation 17/17 and created auth SHA `f8c1f2e0932f38072a0fe09be035125cd5db5203e11cfd93d91a6e906b1769e7`, then failed `GODOT_CAPTURE_TIMEOUT_AFTER_180S`. The executor's capture command included `--headless` although `CaptureLoopSelectors.gd` awaits `RenderingServer.frame_post_draw` and reads SubViewport pixels. Godot headless mode disables rendering. This is a proven source-level mode mismatch.

Install the Attempt 3 live-renderer ADD_ONLY overlay. It patches only `GODOT_CAPTURE` process argv in memory: Windows display driver + GL Compatibility + Dummy audio; import remains headless. All original pinned source remains unchanged. It includes a new attempt-3 authorization record path and requires fresh typed acknowledgement/identity/consent. The Attempt 2 authorization and partial evidence remain historical and immutable. One bounded execution only; no retry on failure.

## After L4

On successful L4 capture, manually review all six source/composite PNG pairs. Then advance G0/G1 Loop lineage reconciliation and the D-owned six-selector Option C consumer. Next G2 Challenge runtime/editorial readback and five fresh A/V groups; G3 six Drill row readbacks and evidence reuse requalification; G4 reconcile/freeze exact 18-row matrix and independently authorize a Smoke18-only policy/manifest; G5 bounded visual then A/V qualification with per-row receipts and human review.

Smoke18 is 18 top-level rows (6 Challenge, 6 Loop, 6 Drill); Challenge A/B/C runs are nested. CH003 excluded currently due duplicate seed; CH008/009 held on duration mismatch. CH004 remains candidate only. 13 historical reuse candidates and five fresh Challenge A/V groups. Matrix not frozen; `E6_ACCEPTED=0`.

## Permanent governance

C11-C frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` immutable. D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` immutable/BLOCKED. No C11-C modifications, D4.8 changes, new Producer or sixth module. Production renderer/media/dispatch OFF. L4 never authorizes Smoke18. `release_authority=NONE`.
