# CHVIS152 — V1.5.1 lineage-cardinality root cause and V1.5.2 correction — 2026-12-02

## Observed operator result

V1.5.1 PowerShell 5.1 audit passed: plan/receipt/preflight linkage PASS; 16/16 ADD_ONLY results; 16/16 postimages rehashed; 24/24 protected source pins rehashed; no copy, staging or clone. The new V1.5.1 helper started once and stopped with:

`ContractError:SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:72`

The helper creates no output root until after all input/cardinality validation. This exception is before output creation; no contract/report/receipt from the failed helper run was emitted. Do not rerun V1.5.1.

## Exact root cause

For each of 18 nested probes, `_rehash_source_lineage()` checks two content sources: `source_intent` and `source_d_envelope`. This yields 36 source-content files. It also calls `verify_sidecar(..., optional=True)` once for every content file. In the active checkout all 36 sidecars existed, and `verify_sidecar()` correctly returned status `PASS`, just like `verify_file()`.

The V1.5.1 predicate used:

`lineage_content = [x for x in lineage_checks if x["status"] == "PASS"]`

That collected 36 content records plus 36 sidecar records. The next `(path, sha256)` set consequently contained 72 entries. Nothing in this result indicated duplicate source content, conflicting hashes or invalid sidecars. It was an accounting-type error: PASS status was not a discriminator between file content and sidecar validation.

## Surgical V1.5.2 fix

A new versioned helper and output directory are introduced; V1.5.1 is not edited or rerun. `validate_source_lineage_checks()` separates records based on the `expected_content_sha256` marker returned only by `verify_sidecar()`:

- Content records: exactly 36; status PASS; `.sha256` suffix forbidden; all paths unique; `(path, SHA-256)` identities unique.
- Sidecar records: exactly 36; status PASS or OPTIONAL_ABSENT_NOT_SYNTHESIZED; `.sha256` suffix required; each must point to an existing content path and the expected content SHA must match the source file SHA.
- All 72 original pre-write checks remain included in the contract's `source_checks` evidence.
- The post-write rehash checks all 36 content files and all 36 sidecar positions again; no sidecar is created or repaired.

The report distinguishes `source_lineage_files_rehashed=36` from `source_lineage_sidecars_checked=36`. The receipt retains `source_lineage_records=72` as the total number of content-plus-sidecar check records, and also records the two separate counts.

## Regression and validation

- Four focused tests: 72 PASS results split into 36 content + 36 sidecars; optional absent sidecars; duplicate source path rejected; sidecar SHA linkage mismatch rejected.
- New total focused suite: 23/23 tests PASS.
- Python compile PASS.
- Existing 24 immutable/protected source pins are unchanged.
- New helper and output paths are ADD_ONLY and uniquely versioned; no existing source, evidence, envelope, Matrix, or prior output is modified.

Target live execution is still required after installation and a fresh receipt-linked live preflight. This package build does not claim Windows PS 5.1, live checkout, Godot, pixel, media or E6 acceptance.

## Governance and no-repeat boundary

Do not repeat the V1.5.0 or V1.5.1 helper. Do not repeat V2 binding, G2, LSEQ, Drill or the successful V1.5.1 install audit. V1.5.2 helper remains PREPARE_ONLY JSON evidence only; no Godot, QImage, renderer, FFmpeg, FFprobe, audio, mux, encode, media, BatchId or dispatch.

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
