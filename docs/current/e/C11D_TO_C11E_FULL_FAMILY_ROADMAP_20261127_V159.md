# C11-D to C11-E full-family roadmap V159 — 2026-11-27

## Delivery order

CLI-first for the complete D+E branch. Qualify one existing shared service path for Challenge, Visual Loop and Visual Drill through Smoke18, Matrix101 and E8. The future replacement GUI is deferred until the CLI branch closes, independent acceptance/freeze is complete, and D+E cutover is separately authorized. It will be a thin launcher over the already-qualified service. No GUI-origin request is an E6 predicate.

## Accepted — preserve, never repeat

- E4A/B/C accepted in declared scope; E4C 20/20. E5 `PASS_CLOSED_TEST_ONLY`.
- Loop LSEQ full-timebase 6/6; 3,990 source PNG + 3,990 QImage composites; operator full-sequence review 6/6.
- Six Drill E4C A/V closeouts and reviews; reuse candidates only. No media rerun or media rehash.
- Challenge static consumer contract and 18/18 nested no-media D-consumer readback; one-shot authorization consumed. No replay.

## G0–G5 with current evidence

1. **G0 — CLOSED PASS.** Active checkout receipt `G0A3_20261127T164951Z_CE264929`, status `PASS_CURRENT_ACTIVE_LINEAGE_REHASHED`, 94/94 checks, 14/14 fixed pins, 25/25 active lineage rows. Pointer `/source_lineage/6/sha256`; historical A.3 specialized adjudication preserved. Do not rerun.
2. **G1 — CLOSED / preserve.** Loop full-timebase 6/6 + operator review 6/6. No recapture, recomposition or rehash.
3. **G2 — CLOSED / preserve.** Challenge nested readback 18/18, no media. Authorization consumed; no rerun.
4. **G3 — immediate active gate.** Reconcile six Drill E4C receipts/91 pins/1,680 historic checks to six candidate rows. Reuse exact historic receipts; no E4C media rehash. Rehash active CLI/service pins and issue one no-media D9 plan + E1 CLI PREPARE_ONLY readback for each family. Use current canonical selectors and exact existing command syntax. No new Producer, CLI, binder or adapter.
5. **G3b — matrix freeze review.** Freeze exactly 18 top-level rows (6 Challenge + 6 Loop + 6 Drill) and all row predicates, selectors, profiles, editorial semantics, timebases, music routes, gameplay/music seed references, source hashes, reuse/fresh disposition, QA and human-review requirements. Challenge A/B/B_REPEAT/C remain nested. CH004 conditional; CH003 excluded due its seed collision with CH004; CH008/009 held due 11-second declaration vs 12-second phase sum.
6. **G4 — separate Smoke18 authority.** A successor policy, exact manifest, executable/version/hash/input/output/process/side-effect allowlists, stop-first-failure and receipt contract; fresh explicit operator consent. D4.8 V2 remains immutable/BLOCKED. Do not reuse the consumed Challenge token.
7. **G5 — actual Smoke18.** Only under G4: CLI visual stage first, then each family-native A/V route, authorized mux, FFprobe/audio QA, immutable per-row receipts and human visual/listening review. Accept only 18/18 complete rows.

## Existing CLI/service contract

- `c11c-suite/c11c-producer/c11e_production_cli.py` (E1 CLI).
- `c11c-suite/c11c-producer/c11e_production_service.py` (shared E1 service).
- `tools/c11d/d9/universal_producer_cli.py` (D9 CLI).
- `tools/c11d/d9/universal_producer.py` (canonical D9 resolver).

G3 uses D9 `--request/--output` and E1 `--request/--origin CLI/--output`, one process at a time. It intentionally omits optional execution paths. The active pins are checked before/after; drift blocks and is adjudicated, never silently repinned.

## G3 canonical no-media representatives

| Family | Content selector | Gameplay seed | Music seed | Expected preservation |
|---|---|---:|---:|---|
| Challenge | `challenges / key / CHALLENGE_001` | 193847 | 840001 | `challenge_8bit_v1` planning binding; personal/editorial values UNKNOWN; E1 fields not consumed |
| Loop | `visual_loops / c11c_fractal_bloom_v1 / radial_bloom` | 100006 | 500006 | `ORGANIC_BLOOM` C11-C profile; identity timebase; no audio selected/materialized |
| Drill | `visual_drills / tracking / tier-2` | 12345 | 840001 | `PRESERVE_EXISTING_C11C_FAMILY_MUSIC_V4`; native phases and END_CTA precedence |

All three use `REVIEW_720`, `social_default_v1`, `personalization_enabled=false`, empty editorial/production overrides, explicit separate seed domains and request origin CLI.

## Reuse and no-waiver boundary

Drill readback audit: six rows, 91 unique source pin files, 1,680/1,680 historical nested checks. Matrix marks all six as `REUSE_CANDIDATE`, not E6 accepted. Hydration V2 remains `BLOCKED_E6_REUSE_EVIDENCE_INCOMPLETE` 1,801/1,803 with two CH004 historical pin divergences requiring `REQUIRES_READ_ONLY_SOURCE_DRIFT_ADJUDICATION_NO_AUTO_WAIVER`. Preserve that status; no automatic waiver and no media rehash.

## Governance

`E6_ACCEPTED=0/18`; matrix not frozen; E1 PREPARE_ONLY; D4.8 V2 immutable/BLOCKED; D9.10 PREPARE_ONLY; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION; renderer/dispatch/media OFF; `release_authority=NONE`. C11-C remains the production factory until E8 and separately approved cutover.


## G3 delivery correction — 2026-11-27 V1.2

The first G3 V1 delivery is retired. Its installer had a malformed D4.8 V2 SHA-256 literal (65 hex characters); the actual protected policy remains at the immutable 64-character SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. A forensic check established the typo in the package literal, not drift in the active policy. The V1 launch stopped at installer hard-pin validation before the ADD_ONLY transaction, before installation writes and before the G3 runner; no G3 one-shot runner lock was consumed. Preserve TEMP root `G3LAUNCH_20261127_204519_582FDCF4` and its logs.

The V1.1 correction build is also retired before installation: its outer launcher retained a stale `Ran 25 tests` receipt predicate after the package suite had been raised to 26. That defect would have caused a launch failure after the one-shot G3 runner had already completed, so V1.1 must not be run. V1.2 (`C11E_E6_G3_CLI_PLAN_READBACK_V1_2_20261127`) now takes the required test count from `PACKAGE_MANIFEST.json` in both installer and launcher, and includes regression coverage for the manifest count, the exact D9/E1 plan-only argv contract and package-root log immutability; the external PowerShell harness separately tests the installer rehearsal boundary. Its isolated rehearsal mode is restricted to a dedicated `%LOCALAPPDATA%\Temp\G3_INSTALL_REHEARSAL_*` tree, copies only the two protected pin files, exercises the exact 22-file ADD_ONLY transaction twice, and deliberately skips the active-checkout preflight and G3 runner. The suite contains 34 tests, including mode/request-binding, strict boolean-false side-effect flags and batch-ID non-consumption regressions. The external distribution preflight separately validates installer manifest-row SHA/size constraints, the exact 22-destination allowlist, launcher self-path identity and authority checks, and active-preflight-before-write ordering; the external native rehearsal harness validates collision rejection, exact isolated file-set cardinality, first-install postimages, second-pass idempotency and receipt/sidecar readback and an exact 24-file temporary checkout set (two copied immutable pins plus the 22 add-only outputs). The native rehearsal receipt also embeds all 22 postimage paths and SHA-256 values and the exact 24-file path set; the outer launcher compares both sets with the final ZIP manifest and binds the rehearsed installer SHA to its manifest row. Installer test/preflight logs are kept outside the immutable package root so both installation passes retain the exact 25-file inventory. The external rehearsal harness adds an independent negative-control checkout: a deliberate conflicting preimage must be rejected before other destinations are written, with the conflicting bytes preserved. It then verifies first-pass creation, second-pass idempotency, all 22 postimages and cleanup. Python/archive validation is build-side only; native Windows PowerShell 5.1 AST and execution of that harness remain outstanding. Do not install V1.2 into the active checkout until those native checks and both rehearsal passes succeed. G3 remains NOT RUN; G3b/G4/G5 remain held; `E6_ACCEPTED=0/18`, `release_authority=NONE`, renderer/dispatch/media OFF.
