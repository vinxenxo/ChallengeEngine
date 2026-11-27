# C11-E E6 Smoke18 Evidence Ledger V21 — 2026-11-27

## Current denominator and authority

Exactly 18 top-level A/V rows: six Challenge, six Loop, six Drill. Nested Challenge A/B/B_REPEAT/C_CHANGED_MUSIC_SEED probes are evidence inside the six Challenge rows, not additional rows. `E6_ACCEPTED=0/18`; matrix not frozen; G4 A/V authority BLOCKED; G5 not authorized.

## Gate evidence

| Gate | Receipt / evidence | Status | Reuse rule |
|---|---|---|---|
| G0 A.3 | `G0A3_20261127T164951Z_CE264929`; receipt SHA `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4` | PASS active checkout 94/94; 14/14; 25/25 | Closed; no rerun |
| G1 Loop | `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`; 6 selectors; 3,990 + 3,990 frames | PASS_TEST_ONLY + operator review 6/6 | No capture/recomposition/media rehash |
| G2 Challenge | `E6CHALLENGERB_20261126T162227Z_8A803EE5`; 18 nested probes | PASS_TEST_ONLY | No replay; one-shot consumed |
| G3 Drill reuse audit | `E6CDREADBACK_20261125T191800Z_FCEBD2BB` | 6 rows; 91 source pins; 1,680 historical nested checks | Reuse exact receipts; no media rehash |
| G3 Drill prepare | `E6CDPREP_20261126T161402Z_32543F44` | Six candidates; matrix not frozen; runtime held | No media execution |
| G3 current CLI | New runner V1, active-checkout run pending | One D9+E1 no-media plan/readback per family | Only existing CLI/service |

## Six Drill reuse candidates

The exact six E4C receipt JSONs are linked by the existing `E6_DRILL_REUSE_QUALIFICATION_MATRIX_DRAFT_V1.json`, each with expected bytes and SHA. For every row: 91 unique source files, pre/mid/post equality, 280 historical nested checks, 6 x 280 = 1,680. E4C audiovisual review is operator-approved and may be reused; no current media or 91-file source tree rehash. These rows remain `REUSE_CANDIDATE`, not E6 accepted.

Hydration V2 global result remains `BLOCKED_E6_REUSE_EVIDENCE_INCOMPLETE`, 1,801/1,803. The two historical source-pin divergences are E4A.7 CH004 resolver/service pins and require `REQUIRES_READ_ONLY_SOURCE_DRIFT_ADJUDICATION_NO_AUTO_WAIVER`. Preserve this; no automatic waiver.

## G3 plan/readback representatives

- Challenge: `key / CHALLENGE_001`; gameplay 193847; music 840001; planning route `D3_V5_CHALLENGE_8BIT_PLANNING_BINDING_ONLY`.
- Loop: `c11c_fractal_bloom_v1 / radial_bloom`; gameplay 100006; music 500006; C11-C profile `ORGANIC_BLOOM`.
- Drill: `tracking / tier-2`; gameplay 12345; music 840001; native route `PRESERVE_EXISTING_C11C_FAMILY_MUSIC_V4`, profile `FLOWING_VECTOR`.

All use CLI origin, REVIEW_720, social_default_v1, personalization disabled, empty override/profile and UNKNOWN editorial bindings. G3 is not editorial copy approval; any non-default Spanish copy or personalization requires its separately authorized contract and review before Smoke18 matrix freeze/execution.

## G3b freeze conditions

Freeze only exact 18 rows and predicates after active G3 PASS review: six/six/six, per-row family selectors, profiles, layouts, editorial values/blank semantics, music source/profile and seed, timebase, current source pins, exact reused/fresh evidence, QA and operator review. Keep CH004 conditional; exclude CH003 because of seed collision with CH004; hold CH008/009 (11s declared vs 12s phase sum). Do not promote candidate rows to accepted rows.

## Later gates

G4 requires an independent Smoke18 successor policy, exact execution manifest and input/output/process/side-effect allowlists plus fresh explicit one-shot approval. D4.8 V2 remains immutable/BLOCKED. G5 is actual CLI Smoke18, visual first and family-native A/V afterward, under G4 only. E7 Matrix101 is 54 Challenge +27 Loop +20 Drill (99 provisional while CH008/009 held); E8 is C→E historical regression, independent acceptance, immutable freeze and separate cutover approval.


## G3 delivery correction — 2026-11-27 V1.2

The first G3 V1 delivery is retired. Its installer had a malformed D4.8 V2 SHA-256 literal (65 hex characters); the actual protected policy remains at the immutable 64-character SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. A forensic check established the typo in the package literal, not drift in the active policy. The V1 launch stopped at installer hard-pin validation before the ADD_ONLY transaction, before installation writes and before the G3 runner; no G3 one-shot runner lock was consumed. Preserve TEMP root `G3LAUNCH_20261127_204519_582FDCF4` and its logs.

The V1.1 correction build is also retired before installation: its outer launcher retained a stale `Ran 25 tests` receipt predicate after the package suite had been raised to 26. That defect would have caused a launch failure after the one-shot G3 runner had already completed, so V1.1 must not be run. V1.2 (`C11E_E6_G3_CLI_PLAN_READBACK_V1_2_20261127`) now takes the required test count from `PACKAGE_MANIFEST.json` in both installer and launcher, and includes regression coverage for the manifest count, the exact D9/E1 plan-only argv contract and package-root log immutability; the external PowerShell harness separately tests the installer rehearsal boundary. Its isolated rehearsal mode is restricted to a dedicated `%LOCALAPPDATA%\Temp\G3_INSTALL_REHEARSAL_*` tree, copies only the two protected pin files, exercises the exact 22-file ADD_ONLY transaction twice, and deliberately skips the active-checkout preflight and G3 runner. The suite contains 34 tests, including mode/request-binding, strict boolean-false side-effect flags and batch-ID non-consumption regressions. The external distribution preflight separately validates installer manifest-row SHA/size constraints, the exact 22-destination allowlist, launcher self-path identity and authority checks, and active-preflight-before-write ordering; the external native rehearsal harness validates collision rejection, exact isolated file-set cardinality, first-install postimages, second-pass idempotency and receipt/sidecar readback and an exact 24-file temporary checkout set (two copied immutable pins plus the 22 add-only outputs). The native rehearsal receipt also embeds all 22 postimage paths and SHA-256 values and the exact 24-file path set; the outer launcher compares both sets with the final ZIP manifest and binds the rehearsed installer SHA to its manifest row. Installer test/preflight logs are kept outside the immutable package root so both installation passes retain the exact 25-file inventory. The external rehearsal harness adds an independent negative-control checkout: a deliberate conflicting preimage must be rejected before other destinations are written, with the conflicting bytes preserved. It then verifies first-pass creation, second-pass idempotency, all 22 postimages and cleanup. Python/archive validation is build-side only; native Windows PowerShell 5.1 AST and execution of that harness remain outstanding. Do not install V1.2 into the active checkout until those native checks and both rehearsal passes succeed. G3 remains NOT RUN; G3b/G4/G5 remain held; `E6_ACCEPTED=0/18`, `release_authority=NONE`, renderer/dispatch/media OFF.
