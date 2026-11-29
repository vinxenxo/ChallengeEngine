# D+E Overlay and Installer Standard (V1)

This standard governs installable code, tool, runner, test, definition, or policy overlays. It also defines the narrow conditions for documentation-only direct extraction.

## 1. Package identity is frozen before delivery

Every package must have:

- one exact ZIP filename and SHA-256;
- an external `.sha256` sidecar whose digest and filename match the final ZIP;
- a package manifest with schema, version, exact member count, exact paths, byte counts, SHA-256 values, and declared operation per destination;
- exact physical ZIP member inventory, including root controls;
- a list of source/predecessor pins and protected anchor pins;
- a receipt/report contract and explicit failure/rollback semantics.

Do not rebuild or edit a ZIP after calculating its sidecar. If any byte changes, rebuild the final manifest, ZIP and sidecar, then repeat every verification. Never hand-edit the sidecar to make a mismatch disappear.

## 2. Outer ZIP preflight — all before install

Verify, in this order:

1. ZIP exists at the exact operator-specified path; sidecar exists.
2. Sidecar syntax is exact; its digest matches the actual ZIP bytes and expected filename.
3. ZIP CRC passes.
4. No duplicate member names, case-insensitive collisions, traversal (`..`), absolute paths, drive paths, empty path components, reparse/symlink entries, forbidden names, or unsafe path characters.
5. Archive member set and order equal the declared physical inventory (when order is part of the package contract).
6. Manifest schema and declared count match actual members.
7. Every payload and root control has exact size and SHA-256.
8. Extracted package inventory, if used, is byte-identical to the archive's declared control/payload inventory. The package root is derived from the actual ZIP, not guessed.
9. All source/predecessor pins, destination operations, and immutable policy pins are valid.

A hash of a ZIP does not prove that its manifest is correct; each layer is checked independently.

## 3. Exact destination planning

Before any write, enumerate every destination and classify it:

- `ADD_ONLY`: path must be absent, or it may be reused only when both byte count and SHA-256 equal the package postimage exactly.
- `REPLACE_EXACT`: allowed only when explicitly declared for that one path with exact preimage and postimage size/SHA, unique backup path, verified rollback procedure, and operator authorization. Never infer replacement from a collision.
- `READ_ONLY` / `NO_TOUCH`: no mutation under any circumstances.

A divergent or unknown existing file is a hard collision. Never overwrite, rename, delete, adopt, or move it to make installation pass. Use versioned, project-scoped destinations; never generic names such as `BUILD_VALIDATION.txt` that can collide with unrelated user data.

Preflight every parent, destination, same-directory temp, backup, receipt, sidecar, rollback temp and final path. Verify canonical containment and the full ancestor/reparse chain before reading a package payload or inspecting a target. Default to existing destination parents; any planned directory creation must be explicitly declared, preflighted and transaction-tracked.

Use a conservative maximum of **220 characters** for every operational path (source, destination, temp, backup, receipt and rollback), unless a narrower active project standard applies. Do not rely on `MAX_PATH` edge behavior or discover a path failure after earlier files have moved.

## 4. Build and test before installer invocation

- Compile and run the exact focused suite in TEMP/staging before invoking the installer.
- Ensure test fixtures, runner/bootstrap self-copies, package ZIP path, required environment variables and every test input are present in the stage root exactly where tests expect them.
- Verify exact suite count and exit code. A suite with 80 PASS + 10 ERROR is failure, not 80/90 progress.
- Test real manifest and writer contracts, including the actual name of each receipt emitted by its source. Do not only test a duplicate manifest constant while the runtime auditor retains a stale path.
- Verify actual JSON roots/schema/arrays from the real report. Do not invent wrapper properties or reuse one report's schema for another.
- Validate optional dependencies as optional. Do not promote an optional Godot/GUI/runtime path into a mandatory precondition without a project requirement.

No checkout installation may occur before all staged compile/tests pass.

## 5. Exact installer rehearsal — twice

The exact final packaged installer must be rehearsed against a full-shaped, disposable clone of the active checkout, with exact byte-identical C11-C/D4.8 anchors and the same path depth/long paths relevant to the install:

- Pass 1: fresh apply. Verify exact postimages, counts, receipt/sidecar, journal, inventory and anchors.
- Pass 2: re-run the same approved operation. Verify exact idempotent reuse of identical postimages; zero divergent writes.
- Negative control: make one destination byte-divergent; installer must refuse before any partial mutation.
- Failure injection: force a failure after at least one owned postimage; rollback must remove/restore only exact transaction-owned postimages and prove each resulting hash.
- Path test: rehearse the exact longest source/destination/temp/receipt/backup/rollback path on the same filesystem type.
- End check: clone returns to expected state after rollback; active checkout snapshot remains unchanged.

A shallow synthetic folder that omits actual parent depth, path length or required receipts is not a full rehearsal.

## 6. Transaction and receipt contract

- Write a durable pre-commit plan/journal before the first payload mutation.
- Use unique run IDs with at least 128 bits of entropy.
- Prefer ADD_ONLY `CreateNew` temp + `Flush(true)` + exact hash/size + same-directory atomic move.
- A transaction tracks exactly which files/dirs it created. Rollback may touch only these exact postimages and only if the current bytes still match.
- Never delete a divergent postimage. Preserve ambiguous files and report them.
- Receipt and sidecar paths are preflighted, collision-checked and inside the defined transaction boundary. A run with payloads written but no final receipt is not a successful install.
- Emit success only after postimages, receipt, sidecar, source pins and transaction state all verify.

## 7. Documentation-only direct extraction exception

Direct unzip into the checkout is permitted only when the package is strictly documentation-only, every path is new and versioned, no file is overwritten, no anchor/policy/source/runtime/media/evidence path is touched, and the operator explicitly asked for direct extraction. If Windows requests an overwrite, cancel the entire extraction. The D+E harness V1 is such a package. This exception does not apply to future code or executable overlays.

## 8. Package completion

Do not deliver an overlay until the final archive has been reopened, CRC-tested, all members re-hashed against its internal manifest, outer sidecar rechecked, and compliance record completed. Provide the exact ZIP/sidecar/report links. Distinguish local simulation from target Windows results.
