# C11-E Current Document Index — V183 — 2026-12-01

| Document | Revision | Scope |
|---|---:|---|
| Current Authority | V252 | Current gates, completed evidence, no-repeat controls and authorizations |
| Full-Family Roadmap | V170 | Challenge + Loop + Drill path to audiovisual Smoke18 |
| Phase Ledger | V61 | Run IDs, report/receipt hashes, and closed/open predicates |
| Full-Family Executor Gap Matrix | V7 | Row-level gaps across all three families |
| Challenge Six-Row Binding Contract | V3 | Current-binding reconciliation PREPARE_ONLY contract |
| Challenge Binding Receipt Schema | V1.4.2 | JSON output contract for manifest/report/receipt |
| Loop Operator Decision Template | V3 | Null template for final source/colorimetry/resampler decisions |
| Compliance Record | V1.4.2 | Package/runtime boundaries and verification status |
| First Prompt | V26 | Immediate next operator action and current status |
| Continuation Master Prompt | V26 | Complete project handover |
| Next Window Start Prompt | V258 | Compact executable continuation |

The V1.4.2 ZIP includes the new helper V2, its regression tests, revised authority/roadmap/ledger/index/prompts, contract/schema and its direct installer. It adds new destinations only; V1.4.1 files are not overwritten. There are no separate documentation files to upload or install manually.

V1.4.2 supersedes the failed V1.4.1 helper invocation; do not rerun the V1.4.1 helper. V1.4.1 remains installed and unchanged. V1.4.2 must pass its own Verify and Apply.

V1.4.2 addresses a helper count bug: 54 mandatory source files and 54 optional sidecar records were conflated when all sidecars were present. The new helper treats these classes separately.
