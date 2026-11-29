# Mandatory D+E Iteration Gate (V1)

This gate applies before **every** C11-D/C11-E programming or overlay iteration, including one-line fixes and documentation-only packages.

## Gate A — establish the real baseline

- [ ] Resolve the active checkout root; do not infer it from an old path or package extraction directory.
- [ ] Identify the latest operator-supplied snapshot by exact filename, SHA-256 sidecar, receipt, and byte count. Validate the archive before reading it.
- [ ] Treat the snapshot as read-only context. Never extract a full snapshot over the active checkout.
- [ ] Read the live current authority, current D/E documentation entry point, relevant phase roadmap/gate matrix, and relevant source/receipt contracts.
- [ ] Verify C11-C freeze, D4.8 V2, `AGENTS.md`, and `.continue/rules/CONTINUE.md` hashes against the active checkout.
- [ ] Preserve the no-Git rule and operator-managed commits.
- [ ] Identify snapshot omissions (e.g. long-path exclusions or inventory-only media); do not infer absence from an incomplete snapshot.

**STOP:** wrong/missing snapshot, sidecar mismatch, unreadable ZIP, uncertain current authority, anchor mismatch, or incomplete source required for the proposed change.

## Gate B — define the exact change before coding

Write down:

1. Task type: `DOCS_ONLY`, `ADD_ONLY_OVERLAY`, `REPLACE_EXACT_OVERLAY`, `SOURCE_CODE_CHANGE`, `AUDIT_ONLY`, or `RUNTIME_EXECUTION`.
2. Intended result and explicit non-goals.
3. Exact files to read, add, or change. No wildcard or speculative destination.
4. Operation for every path: `ADD_ONLY`, `REPLACE_EXACT`, `READ_ONLY`, or `NO_TOUCH`.
5. Exact preimage SHA/bytes for every source or replacement. For new files, prove destination absence.
6. Exact predecessor receipt/policy/schema fields and the actual source that writes each receipt or output filename.
7. Protected paths and dependency pins that must remain unchanged.
8. Focused test suite and expected count/summary. State what is deliberately not run and why.
9. Runtime/media/renderer boundary and required operator authorization, if any.
10. Failure containment, evidence location, rollback semantics, and re-entry decision.

**STOP:** any operation, preimage, dependency, expected output path, or authorization cannot be made exact.

## Gate C — implement in isolation

- [ ] Build/test in a disposable staging directory, not in the live checkout.
- [ ] Do not modify the active project during package construction, source inspection, or preflight.
- [ ] Make the smallest scoped change. No blind textual replacement; inspect the exact current source and its surrounding control flow.
- [ ] Keep source, tests, docs, prompts, manifest and package inventory synchronized.
- [ ] Run compile/static checks and the exact focused tests before any installer is invoked.
- [ ] Assert behavioral contracts and source-derived filenames/schema, not fragile implementation-layout markers.
- [ ] Preserve first failure, logs and staging. Never retry blindly.

## Gate D — validate delivery/install separately

For an overlay, apply every applicable item in `03_OVERLAY_AND_INSTALLER_STANDARD.md` and `04_HASH_PATH_AND_EVIDENCE_RULES.md`.

- [ ] Verify exact ZIP + sidecar + CRC + exact members + manifest + all payload/root-control hashes and sizes.
- [ ] Parse every delivered PowerShell script natively in Windows PowerShell 5.1.
- [ ] Preflight all destination paths, parents, collisions, reparse points, path lengths, immutable anchors, source pins and receipt paths before any write.
- [ ] Stage compile/tests before installation.
- [ ] Rehearse the exact installer twice in a full isolated checkout: first fresh apply, then idempotent second apply. Compare exact inventories and receipts.
- [ ] Exercise divergent collision refusal and failure-injected rollback. For `REPLACE_EXACT`, prove backup/restore and exact pre/postimage hashes.
- [ ] Confirm the active checkout did not change during external preflight/rehearsal.
- [ ] Only after independent review and explicit operator approval may the real checkout be changed.

A preflight PASS is not an install. A sandbox install PASS is not a live-checkout install.

**Special exception:** a documentation-only package explicitly designated `ADD_ONLY` for direct extraction may be unzipped into the checkout only when every destination is new, the exact file list and hashes have been checked, and no existing file is replaced. This exception does not apply to code, scripts, runtime assets, policies, definitions, media, or evidence.

## Gate E — verify the actual result

- [ ] Capture the complete child exit code immediately at the process boundary.
- [ ] Verify exact expected success marker, test count, receipt, sidecar, postimage and source hashes.
- [ ] Check the actual final JSON schema and field cardinalities; do not infer its structure from another report.
- [ ] Verify protected anchor postimages and unchanged paths.
- [ ] Verify no files were deleted, overwritten, or modified outside the allowlist.
- [ ] Update documentation, index, roadmap and prompts when authority or workflow changes.
- [ ] Complete `07_ITERATION_COMPLIANCE_RECORD_TEMPLATE.md` and attach the JSON record for packages.

**STOP:** any nonzero exit, missing expected marker, missing/invalid receipt, hash mismatch, ambiguous rollback, unexplained path, or governance drift. Do not continue to downstream commands after a failed step.

## Gate F — close the iteration without overclaiming

State separately:

- package/build validation;
- PowerShell AST validation on the actual target runtime;
- installation result;
- test/compile result;
- runtime/physical media result;
- human review/acceptance;
- release authority.

Never collapse these into one generic PASS. If a phase did not run, say `NOT_RUN`; if a predicate is unmet, say `BLOCKED`.
