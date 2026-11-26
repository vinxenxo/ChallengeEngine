# C11-E E6 Source-Pin Reconciliation and V3 Preflight Incident V1 — 2026-11-26

## Operator preflight result

The operator executed the V3 standalone bootstrap under Windows PowerShell 5.1. ZIP pre-extraction safety passed: 27 members and 127,248 uncompressed bytes. The inner preflight then stopped at:

`SOURCE_PIN_MISMATCH:c11c-suite/c11c-producer/c11e_production_service.py:e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87`

The runner reported `PREFLIGHT_STATUS=FAIL_CLOSED; DO_NOT_INSTALL` and preserved TEMP work root `C11E_SMOKE18_CLI_PREFLIGHT_V3_e55fb65f29294fd4b8f46bb871d19a60`. This occurred before destination collision review and before either isolated installer rehearsal. `INSTALL.ps1` was not invoked against the active checkout. The operator's final `throw OVERLAY_PREFLIGHT_FAILED_EXIT_1` merely propagated the child failure. No active checkout write is indicated by the execution sequence.

## Root cause — stale historical pins used as live pins

V3's source array expected the old E4B value `348997e575d985fe153a4f433f089c5f205be5d4d8f3853baf07be917a134951` for `c11e_production_service.py`. This was stale for the current E6 route. The already accepted E6 runtime dependency pin receipt:

- Path: `artifacts/tests/c11e/e6_runtime_dependency_pin_acceptance/E6DEPPINACCEPT_20261117T141326Z_C980FF81/E6_RUNTIME_DEPENDENCY_PIN_ACCEPTANCE_RECEIPT_V1.json`
- SHA-256: `41c62276465803dfb289a91b8a7f74c9b57c213dbad64c1323d6f626e3b2edd0`
- Status: `PASS_E6_STATIC_ROUTE_DEPENDENCY_PIN_BASELINE_ACCEPTED`
- Recorded service row: `c11c-suite/c11c-producer/c11e_production_service.py`, SHA `e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87`, role `EXISTING_SHARED_SERVICE`, status `PASS`.

V3 also treated the historical resolver pin `5c575be1942ba0613d66579d14db5cf9d7786e7062dfb001bd7be8a2e9c18ae5` as live. The read-only E6 hydration report already observed:

- Path: `artifacts/tests/c11e/e6_reuse_evidence_hydration_v2/E6HYDRATE_20261118T073344Z_1A9D7C52/E6HYDRATE_20261118T073344Z_1A9D7C52_REPORT_V2.json`
- SHA-256: `11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77`
- Active observed resolver SHA: `dac95fb698b52f96432a517d8ec3196a397e5e6bd3c025300350dd55ddce3afd`.
- Historical CH004 resolver disposition: `UNRESOLVED_HISTORICAL_E4A7_PIN_DIVERGENCE_NO_AUTO_WAIVER`.
- Historical service disposition: `HISTORICAL_E4A7_PIN_SUPERSEDED_BY_LATER_ACCEPTED_33_PIN_BASELINE_BUT_REUSE_NOT_AUTO_ACCEPTED`.

This distinction is mandatory: the active source hash can be verified against the accepted current evidence, while the old CH004 nested evidence divergence remains unwaived and is not automatically accepted for Smoke18 reuse.

## V4 correction contract

The corrected V4 preflight:

1. Pins and parses the exact Nov17 dependency receipt and Nov18 hydration report above.
2. Requires the dependency receipt schema/status and unique service row to match the active service hash `e5dbf9...`, role `EXISTING_SHARED_SERVICE`, status `PASS`.
3. Requires the hydration report to record active resolver `dac95...`, old resolver pin `5c575...`, and exact historical CH004 disposition `UNRESOLVED_HISTORICAL_E4A7_PIN_DIVERGENCE_NO_AUTO_WAIVER`.
4. Requires the service historical disposition to remain `HISTORICAL_E4A7_PIN_SUPERSEDED_BY_LATER_ACCEPTED_33_PIN_BASELINE_BUT_REUSE_NOT_AUTO_ACCEPTED`.
5. Rehashes the active service and resolver against the current evidence-derived hashes. Any different live hash is a hard stop; V4 never updates a pin automatically.
6. Treats E4B CLI entrypoint SHA values as historical references only. It requires both existing CLI files to be present, captures their current SHA values for G3, and leaves final active CLI pins to a separately reviewed G3 source capture.
7. Continues with package destination preflight and the exact installer twice in isolated TEMP, only if all previous source/evidence checks pass.

V4 adds no code, makes no changes to service/CLI/resolver, does not edit historical receipts, and does not waive CH004. Its target PowerShell 5.1 AST and two-pass rehearsal remain unverified until the operator runs V4's standalone preflight.

## Disposition

- V3: `WITHDRAWN_FAIL_CLOSED_DO_NOT_RERUN`.
- V3 active-checkout install: not performed.
- V4: corrected candidate, not yet target-verified; run only its standalone preflight, not its installer.
- G0 A.3: still pending independent current-lineage reconciliation.
- G1 Loop and G2 Challenge: preserve accepted readbacks; do not repeat.
- E6: `0/18` accepted; `release_authority=NONE`.

## V4 failure — exact hydration and D9 report schemas — 2026-11-26

V4 was also stopped fail-closed by the operator. Its ZIP path checks passed at 28 members / 146,136 bytes. The packaged preflight then raised a PowerShell `PropertyNotFoundException` for `hydration_v2_reconciliation`. This was a second package-authored preflight defect, not a source-pin mismatch and not evidence of active-checkout corruption. It happened before destination-state checks and before either isolated installer rehearsal; no active-checkout installer or write occurred. Preserve `C11E_SMOKE18_CLI_PREFLIGHT_V4_91b941ff19c74446b8f88ca5272ed664`; never rerun V4.

**Confirmed source schema:** The original Hydration V2 report is root schema `C11E-E6-REUSE-EVIDENCE-HYDRATION-REPORT-V2`, run `E6HYDRATE_20261118T073344Z_1A9D7C52`. Root fields include `check_count=1803`, `passed_checks=1801`, `failed_checks=2`, `failure_categories={historical_source_pin_divergence:2, other_failures:0}` and `checks` (1,803 records). It has no `hydration_v2_reconciliation` root key and no `ch004_historical_source_pin_disposition` map. Its only two non-PASS rows both have status `HISTORICAL_SOURCE_PIN_DIVERGENCE`, scope `PROJECT_ARTIFACT`, and disposition `REQUIRES_READ_ONLY_SOURCE_DRIFT_ADJUDICATION_NO_AUTO_WAIVER`; one is the D9 editorial resolver historical hash and the other is the E1 service historical hash.

**Separate reconciliation schema:** D9 report `E6D9PINREC_20261118T094345Z_2B9358D1_REPORT_V1.json`, SHA `0e2c977f1122d9cfc69da255d8fa539720a23f00cdc2f4c030d48bd01019a59a`, has schema `C11E-E6-D9-DEPENDENCY-PIN-RECONCILIATION-REPORT-V1` and is the source for `ch004_historical_source_pin_disposition`. It records the E1 service historical pin as superseded by the later accepted 33-pin baseline but explicitly `REUSE_NOT_AUTO_ACCEPTED`; the D9 resolver remains `UNRESOLVED_HISTORICAL_E4A7_PIN_DIVERGENCE_NO_AUTO_WAIVER`; the D9 plan still records the historical CH004 blocker. V5 verifies this report separately rather than reading those properties from Hydration V2.

The correction remains evidence-only. The accepted 33-pin receipt supports the current E1 shared-service source pin, not automatic reuse of historical CH004 evidence. Both historical divergence rows remain unwaived for Smoke18. V5 must pass target PS5.1 AST and exact first/second isolated installer rehearsal before any installation decision.
