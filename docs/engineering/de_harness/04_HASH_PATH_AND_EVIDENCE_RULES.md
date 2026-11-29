# Hash, Path, Snapshot and Evidence Rules (V1)

## 1. Every identity has a domain

Do not use the word "hash" without identifying what was hashed. Record these as separate fields:

- outer package ZIP SHA-256 and bytes;
- external sidecar content and filename;
- internal manifest SHA-256;
- each payload's SHA-256 and bytes;
- source/predecessor file SHA-256 and bytes;
- active destination preimage and postimage SHA-256/bytes;
- receipt JSON SHA-256 and its sidecar;
- raw stdout SHA-256 and raw stderr SHA-256;
- media file SHA-256/bytes and probe metadata;
- any report, authorization, policy and execution-manifest hashes.

Never truncate a digest with `...` in an executable instruction or evidence record. Never compare hashes from different files/domains. Never use a receipt hash as a source file hash.

## 2. Use exact source contracts

- Derive an output filename from the actual writer source and pin that source. Do not guess or normalize receipt names (e.g. a missing `_L3_` segment).
- Inspect the actual report JSON schema and fields before writing an auditor. Validate root `schema`, root fields, array counts and exact row values. Do not infer a nested wrapper exists because another report uses one.
- Validate both manifest metadata and runtime constants. A test that checks only a package manifest can miss a stale runtime path constant.
- Historical source pins are not automatically current pins. Reconcile against a current accepted, read-only dependency-pin receipt or a separately approved current-source audit. Retain historical divergence/no-auto-waiver dispositions; never silently waive drift.
- When a dependency signature or optional argument changes, inspect its exact live signature/schema. Map only recognized names; reject unknown required parameters rather than guessing.

## 3. Windows path policy

Count the full absolute path, not only the filename or relative suffix. Preflight every source, destination, temp, backup, receipt, sidecar, rollback, staging and log path. The default operational ceiling is 220 characters. Include the longest run-ID and actual checkout-root prefix. Do not move path checks into a write loop.

For each path:

- canonicalize it;
- prove it remains inside the authorized root;
- reject traversal and rooted paths from package input;
- inspect every ancestor for reparse points;
- check case-insensitive destination collisions;
- inspect the exact leaf and all existing parent states;
- test the same path shape on the target Windows filesystem before transaction.

Do not assume `\?\` extended-length APIs solve every tool/API/ZIP limitation. If the inventory tool skipped a path, the path is unknown until checked on the active checkout.

## 4. Snapshot limits are part of the evidence

The latest baseline snapshot used to build this harness is:

- Filename: `ChallengeEngineV01_STATELESS_AI_WORK_20261129_131325_448_7348e0b3.zip`
- ZIP SHA-256: `befae503298ddd01678e85290be68307152bf146a721e844ba4744a5d5789065`
- Bytes: `70,709,029`
- Snapshot receipt: `PASS_AI_WORK_SNAPSHOT_CREATED_AND_ARCHIVE_REHASHED`
- Source files scanned: `43,989`
- Files included: `29,440`
- Path-limit omissions: `214`
- Scoped C11-E MP4/WAV payloads included: `6` representative samples
- Scoped media hash inventory: `8,673` entries; those bytes were not included

Therefore the ZIP is a strong, hash-verified engineering context snapshot, but it is not a byte-complete mirror of the checkout. Do not infer that a path is absent, a media payload is unavailable, or a destination is safe merely because it is not present in the snapshot. Query/check the active checkout for any omitted long path or inventory-only media required by the task.

## 5. Evidence and receipts

A receipt is valid only when:

- its exact schema and status are recognized;
- its producing process exit code is zero (unless the schema explicitly models a failure receipt);
- its referenced files exist and match byte counts/SHA-256;
- its own sidecar matches the receipt file;
- all expected row/process/test counts agree;
- its timestamp/run ID and authorization lineage match this operation;
- no later failure/rollback invalidates the apparent PASS.

Do not count `Write-Host PASS`, a success-looking final line, ZIP creation, a test progress line, or a sandbox simulation as acceptance. Preserve first failure logs, raw stdout/stderr, plan/journal and rollback evidence.

## 6. No false source of truth

- Active checkout is current execution authority.
- Snapshot ZIP is a reference artifact.
- Extracted package tree is staging, not project authority.
- Package manifest describes intended payload, not the live checkout state.
- A previous install receipt does not prove the current postimages remain unchanged.
- A prior `Plan` does not authorize `Apply` after manifest or checkout changes; approval binds the exact manifest SHA.
