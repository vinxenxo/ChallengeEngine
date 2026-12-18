# RRSS Publisher — AI Agent Start Prompt V1

We are starting the RRSS Publisher spin-off on the active Windows ChallengeEngine checkout. Read and obey `prompts/RRSS_PUBLISHER_AI_AGENT_MASTER_PROMPT_20261218_V1.md`. The implementation specification is `docs/rrss_publisher/` (start with `INDEX.md`, `00_AGENT_START_HERE.md` and `README_OPERATOR_ES.md`).

## Do only M0 — reconcile, audit and report. Do not code.

1. Confirm the actual checkout root and runtime. Do not clone or copy the checkout.
2. Read current authority documents: `prompts/C11E_MASTER_HANDOVER_20261218_V66.md` if present (and any newer replacement), current D+E/Smoke18 closeout and current production-distribution documents. Treat newer authority as superseding the snapshot facts.
3. Recompute all source pins listed in `docs/rrss_publisher/01_BASELINE_RECONCILIATION.md`. A mismatch is not permission to restore the baseline; identify whether it is legitimate advancement or drift.
4. Inspect the target paths. They must be absent or byte-identical to the overlay. Do not overwrite any collision.
5. Confirm whether an approved release-grade VideoReady delivery contract/exporter exists now. Do not treat legacy `production_manifest.json`, `*_social.txt`, `REVIEW_720`, G4 review outputs or test artifacts as publish-ready.
6. Confirm actual versions of Python, PowerShell and available media probe tooling. Do not install dependencies during M0.
7. Search only within allowed paths for any existing RRSS service code or dependency. Do not scan or mutate the production media tree.
8. Produce `M0_RECONCILIATION_REPORT.md` under `docs/rrss_publisher/` only if no path collision and the operator has authorized the overlay. The report must include exact path/hash evidence, source-pin status, allowed writes, unknowns, no-code confirmation, zero live API calls and zero producer/core writes.
9. Recommend whether to proceed with M1 and list any blocker.

## Hard boundaries

- No code changes, no package installation, no real OAuth consent, no live platform API call, no upload, no scheduling, no public post.
- No changes outside the RRSS write allowlist.
- No Git commands or HEAD/branch/status inspection.
- No `AGENTS.md`, root README, root dependency or C11C suite changes.
- No auto watcher of project artifact directories; V1 ingress is explicit local CLI import only.
- TikTok API remains out of scope; manual export only.
- The service must not be a dependency of video generation.

When M0 is complete, stop and return the report and a proposed M1 file-level plan. Wait for authorization before M1.
