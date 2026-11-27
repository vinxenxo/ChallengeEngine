# C11-E E6 Phase Ledger V50 — 2026-11-27

| Workstream | State | Evidence / remaining proof | Boundary |
|---|---|---|---|
| E4A / E4B / E4C | ACCEPTED | Family-scoped closeouts; E4C 20/20 | Do not rerun |
| E5 | PASS_CLOSED_TEST_ONLY | Historical GUI/CLI parity within PREPARE_ONLY | Do not reopen |
| G0 A.3 | `CLOSED_PASS_CURRENT_ACTIVE_LINEAGE_REHASHED` | Active receipt SHA `a5fe6f52…c39b1f4`; 94/94; 14/14; 25/25 | Do not rerun |
| G1 Loop LSEQ | PASS_TEST_ONLY 6/6; human review 6/6 | 3,990 source + 3,990 QImage composites | Preserve; no re-capture |
| G2 Challenge | PASS_TEST_ONLY 18/18 nested probes | One-shot consumed; zero media | Preserve; no rerun |
| G3 Drill reuse | PASS_CANDIDATE / RECONCILED | 6 E4C receipts; 91 source pins; 1,680 historic nested checks; no media rehash | Candidate only, not E6 accepted |
| G3 three-family CLI | PREPARED / active-checkout run pending | Runner performs one D9 + E1 readback per family, no media | One bounded run; stop on drift/failure |
| G3b matrix | NOT_FROZEN | Exactly 18 parent rows, 6/6/6; profile/timebase/seed/QA/review fields | Freeze after G3 evidence review |
| G4 A/V authority | BLOCKED | Separate Smoke18 successor policy + manifest/allowlist + fresh one-shot consent | D4.8 V2 immutable/BLOCKED |
| G5 Smoke18 | NOT_AUTHORIZED | Visual then family-native A/V, mux/FFprobe, receipts, review | No media before G4 |
| E7 / E8 | PENDING | Matrix101 99 provisional; E8 C→E regression and independent acceptance/freeze | Later phases |

## Workflow direction — CLI first

G3 and G5 use the existing E1/D9 CLI path. No GUI-origin request or new GUI work is an E6 predicate. The future GUI is deferred until the CLI branch closes through E6/E7/E8, independent acceptance/freeze completes and D+E cutover is separately approved. No new Producer, CLI, binder or adapter.

## G3 representative requests

Challenge: canonical family `key`, selector `CHALLENGE_001`, seed 193847, music seed 840001. Loop: canonical family `c11c_fractal_bloom_v1`, grammar `radial_bloom`, seeds 100006/500006. Drill: `tracking`, `tier-2`, seeds 12345/840001. All use REVIEW_720, social_default_v1, personalization false, editorial values UNKNOWN, explicit independent seed domains and CLI origin.

The G3 runner verifies 11 active source pins before/after. It first links exact G0/G1/G2 and Drill receipts; the two CH004 Hydration V2 historical divergences stay explicitly NO_AUTO_WAIVER. It then executes six sequential subprocesses, captures stdout/stderr separately, rejects any side-effect flag, verifies D9/E1 request/editorial/plan identity and confirms no planned production root was created.

## Immutable governance

C11-C frozen manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`, immutable/BLOCKED. E1 PREPARE_ONLY; renderer OFF; dispatch/media OFF; D9.10 PREPARE_ONLY; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION; E6 accepted 0; release authority NONE.


## G3 delivery correction — 2026-11-27 V1.2

The first G3 V1 delivery is retired. Its installer had a malformed D4.8 V2 SHA-256 literal (65 hex characters); the actual protected policy remains at the immutable 64-character SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. A forensic check established the typo in the package literal, not drift in the active policy. The V1 launch stopped at installer hard-pin validation before the ADD_ONLY transaction, before installation writes and before the G3 runner; no G3 one-shot runner lock was consumed. Preserve TEMP root `G3LAUNCH_20261127_204519_582FDCF4` and its logs.

The V1.1 correction build is also retired before installation: its outer launcher retained a stale `Ran 25 tests` receipt predicate after the package suite had been raised to 26. That defect would have caused a launch failure after the one-shot G3 runner had already completed, so V1.1 must not be run. V1.2 (`C11E_E6_G3_CLI_PLAN_READBACK_V1_2_20261127`) now takes the required test count from `PACKAGE_MANIFEST.json` in both installer and launcher, and includes regression coverage for the manifest count, the exact D9/E1 plan-only argv contract and package-root log immutability; the external PowerShell harness separately tests the installer rehearsal boundary. Its isolated rehearsal mode is restricted to a dedicated `%LOCALAPPDATA%\Temp\G3_INSTALL_REHEARSAL_*` tree, copies only the two protected pin files, exercises the exact 22-file ADD_ONLY transaction twice, and deliberately skips the active-checkout preflight and G3 runner. The suite contains 34 tests, including mode/request-binding, strict boolean-false side-effect flags and batch-ID non-consumption regressions. The external distribution preflight separately validates installer manifest-row SHA/size constraints, the exact 22-destination allowlist, launcher self-path identity and authority checks, and active-preflight-before-write ordering; the external native rehearsal harness validates collision rejection, exact isolated file-set cardinality, first-install postimages, second-pass idempotency and receipt/sidecar readback and an exact 24-file temporary checkout set (two copied immutable pins plus the 22 add-only outputs). The native rehearsal receipt also embeds all 22 postimage paths and SHA-256 values and the exact 24-file path set; the outer launcher compares both sets with the final ZIP manifest and binds the rehearsed installer SHA to its manifest row. Installer test/preflight logs are kept outside the immutable package root so both installation passes retain the exact 25-file inventory. The external rehearsal harness adds an independent negative-control checkout: a deliberate conflicting preimage must be rejected before other destinations are written, with the conflicting bytes preserved. It then verifies first-pass creation, second-pass idempotency, all 22 postimages and cleanup. Python/archive validation is build-side only; native Windows PowerShell 5.1 AST and execution of that harness remain outstanding. Do not install V1.2 into the active checkout until those native checks and both rehearsal passes succeed. G3 remains NOT RUN; G3b/G4/G5 remain held; `E6_ACCEPTED=0/18`, `release_authority=NONE`, renderer/dispatch/media OFF.
