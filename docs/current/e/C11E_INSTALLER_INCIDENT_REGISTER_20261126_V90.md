# C11-E Installer / Runner Incident Register V89 — 2026-11-26

## Challenge no-media consumer readback — PASS_TEST_ONLY

Retain Challenge runtime run `E6CHALLENGERB_20261126T162227Z_8A803EE5`, exact report/ZIP/authorization hashes from Current Authority V236. The one-shot authorization was consumed. A duplicate invocation correctly failed closed before launching another runtime process. That stop is not a runtime regression. Never retry or renew that same pair.

## PowerShell interactive selector error — 2026-11-26

The user's read-only preflight printed PASS for PS 5.1, Python 3.13.14, C11-C/D4.8, LSEQ closeout/report/receipt, wrapper, exporter and pin-fix receipt. Its final `if / elseif / else` was pasted into the console as separate submissions. PowerShell treats `elseif`/`else` as parts of one compound statement; sent alone after the `if` has completed, they become unknown commands. The earlier PASS values remain valid as printed. The exporter did not run. Future control flow must be a complete `.ps1` invoked with `-File`, capture child exit status, or use sequential assertions without compound interactive fragments.

## G0 exporter audit correction — 2026-11-26

The metadata exporter is not G0. Historical roadmap G0 is A.3 policy/receipt/current-lineage rehash. The exporter is a single-use supporting evidence packer, with five known gaps (selector uniqueness/order, per-frame source/composite relation, per-PNG binary hash, explicit composite geometry/stride tuple, L4 frame-zero/review-record linkage). Do not declare G0 PASS from ZIP creation or exporter status. The companion V2 audit lists exact supplemental checks. Preserve LSEQ frames and receipts.

## Mandatory pre-install gate for every future overlay

Before every install, verify outer ZIP SHA+sidecar, CRC, path safety, unique/case-safe member names, exact archive inventory, manifest schema/cardinality, every payload/root-control hash and byte count, allowed destinations/operations, protected anchors and active destination parents/collisions/reparse points. Run native Windows PowerShell 5.1 AST checks. Snapshot the active anchors, source pins and destination states without writes. Then rehearse the exact installer twice in an isolated `%TEMP%` checkout with byte-identical C11-C/D4.8 anchors: first run exact postimages/cardinality; second run idempotent reuse; exact inventory and receipt sidecars. Require active snapshot unchanged. For `REPLACE_EXACT` packages additionally require exact preimage/postimage and failure-injected rollback; this documentation overlay is strictly `ADD_ONLY`.

A preflight result is not an install. Keep receipt/logs outside active checkout. Do not install until the complete report is independently reviewed. ZIPs are never extracted over the checkout.

## Overlay scope

This overlay may add only versioned Markdown under `docs/current/e/` and `prompts/`. It does not write source, core, definitions, runtime, media, evidence, protected policy, `.continue`, `AGENTS.md` or `CONTINUE.md`. No Git checks.


## Documentation workflow correction — Smoke18 Docs Overlay V2 rejected before installation — 2026-11-26

The V2 package correctly restored G0–G5 and included A.3/exporter and preinstallation audit material, but incorrectly turned three-family GUI-origin plan/readback and GUI execution into G3/G5 requirements. This contradicted the operator's CLI-first delivery instruction and the historical service-first development sequence. V2 was not approved for installation and must not be run. V3 supersedes it: G3/G5 use existing E1/D9 CLI entry points; the new GUI is deferred until E6/E7/E8 CLI closure, independent acceptance/freeze and separately governed D+E cutover. No source-code CLI implementation is added or replaced by this documentation overlay.

## Overlay preflight V3 stale live-source pins — fail closed before rehearsal — 2026-11-26

The operator ran the standalone V3 PowerShell 5.1 preflight. ZIP pre-extraction path safety passed (27 members / 127,248 uncompressed bytes). The inner preflight stopped at `SOURCE_PIN_MISMATCH:c11c-suite/c11c-producer/c11e_production_service.py:e5dbf9...`. The preflight did not reach destination collision checks or the two-pass isolated installer rehearsal. `INSTALL.ps1` was not invoked against the active checkout. No checkout writes were performed; the TEMP work root and logs were preserved. The operator's subsequent `throw` was the wrapper's expected fail-closed propagation, not a second failure.

**Root cause:** V3 used the historical E4B service SHA `348997...` as a live source pin. The later accepted E6 runtime dependency receipt (`E6_RUNTIME_DEPENDENCY_PIN_ACCEPTANCE_RECEIPT_V1.json`, SHA `41c62276465803dfb289a91b8a7f74c9b57c213dbad64c1323d6f626e3b2edd0`) already records the current E1 shared service SHA `e5dbf9...` with status PASS. V3 also used the historical resolver SHA `5c575...` as a live pin; the Nov 18 hydration report (SHA `11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77`) records current `dac95...` and preserves the separate historical CH004 disposition `UNRESOLVED_HISTORICAL_E4A7_PIN_DIVERGENCE_NO_AUTO_WAIVER`.

**Correction:** V4 replaces stale live pins with the exact hashes in those existing accepted/read-only records, pins both records themselves, validates their JSON fields/dispositions, and observes current CLI source hashes for G3 rather than treating E4B historical CLI hashes as current. This does not waive CH004 reuse, change code, alter receipts, or close G0. V3 is withdrawn; do not rerun it. V4 target native PS5.1 AST and exact-installer isolated 2-pass rehearsal remain pending.

## CLI-first docs overlay V4 — incorrect hydration JSON schema — 2026-11-26

**Operator result:** `ZIP_PREEXTRACTION_PATH_SAFETY=PASS; MEMBERS=28; UNCOMPRESSED_BYTES=146136`, followed by `PREFLIGHT_STATUS=FAIL_CLOSED; DO_NOT_INSTALL`. The child error was `PropertyNotFoundException: No se encuentra la propiedad 'hydration_v2_reconciliation' en este objeto`. Preserved work root: `C:\Users\vinxe\AppData\Local\Temp\C11E_SMOKE18_CLI_PREFLIGHT_V4_91b941ff19c74446b8f88ca5272ed664`.

**Root cause:** V4 expected a wrapper object (`hydration_v2_reconciliation`) and a CH004 disposition map on the original Hydration V2 report. The real report has root fields `schema`, `run_id`, `status`, `check_count`, `passed_checks`, `failed_checks`, `failure_categories`, `governance`, and `checks[]`. The two historical divergences are `checks[]` rows; they are not a nested root wrapper. The more detailed `ch004_historical_source_pin_disposition` map belongs to the later D9 dependency-pin reconciliation V2 report, not to the original hydration report. V4 incorrectly read the second report's schema as though it belonged to the first.

**Impact / safety:** The exception occurred while parsing evidence, before destination parent/collision/reparse inspection and before the first or second isolated installer rehearsal. The active-checkout installer was not invoked; no checkout writes occurred. The final `throw OVERLAY_PREFLIGHT_FAILED_EXIT_1` only propagated the child exit. V4 is withdrawn; do not rerun or install it. Preserve its TEMP evidence.

**V5 correction:** Pin the exact D9 reconciliation report (`0e2c977f...`) separately. Validate its own schema/status/counts/disposition map. Validate the original Hydration V2 report by its real root schema and 1,803 `checks[]`, selecting exactly two `HISTORICAL_SOURCE_PIN_DIVERGENCE` rows with the exact resolver/service paths, old and observed hashes, JSON pointers, and `REQUIRES_READ_ONLY_SOURCE_DRIFT_ADJUDICATION_NO_AUTO_WAIVER` disposition. Retain the Nov17 accepted 33-pin receipt and the CH004 no-auto-waiver semantics. V5 target AST and isolated rehearsal are still pending; local package checks do not substitute for operator execution.
