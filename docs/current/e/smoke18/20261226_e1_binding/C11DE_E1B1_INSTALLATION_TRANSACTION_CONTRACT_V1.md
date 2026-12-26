# C11DE E1B1 Installation Transaction Contract V1

## Transaction identity

- Package: `C11DE_E1B1_COORDINATED_INSTALLATION_20261226_V1.zip`
- Embedded functional candidate: E1B1 coordinated V1.2.
- Baseline candidate ZIP SHA-256: `604d67cfebed6678df2a1461bd4734bf4f01dbf6f9f6656626a21b81ec587661`.
- V1.2 preflight receipt SHA-256: `8afb57bbaf34fce7d8cadff7830a5280e1a3518bdc884d5245efd9a5c763a3fe`.
- H4 protected-pin supplement SHA-256: `b4aa9ef242db2cfbffc2999dd807788025b195e3dcc33cb549bfa21e5e4131fc`.
- Approval scope ID: `C11DE_E1B1_V1_2_INSTALL_AUTHORIZED_20261226`.

## Required preconditions

1. Exact package SHA and sidecar.
2. Exact V1.2 preflight receipt and sidecar; `PASS_READ_ONLY_E1B1_COORDINATED_PREFLIGHT`.
3. Exact H4 supplement receipt and sidecar; 25/25 combined evidence.
4. Twelve stable protected pins unchanged and valid 64-character SHA-256 literals.
5. Each replacement destination hashes to the approved prior SHA or the exact candidate SHA (idempotent state).
6. Each runtime/test `ADD_ONLY` and documentation target is absent or byte-identical to the candidate.
7. No path component is a reparse point; all paths remain beneath the selected project root.
8. Every package payload hash is correct.

## Commit order

1. Create external transaction workspace under `Downloads\E1B1Txn`.
2. Back up all replacement files still at prior SHA and verify backups.
3. Replace the three source files in a fixed order using same-directory temporary files and atomic file replacement.
4. Add the three runtime/test files without overwriting.
5. Add all documentation files without overwriting.
6. Re-hash all six code/test targets, all documentation targets and the twelve protected pins.
7. Write a JSON receipt and SHA-256 sidecar outside the checkout.

## Failure semantics

Any precondition failure blocks before project mutation. Any commit or final-verification error triggers rollback. Rollback restores a replaced file only when the current destination still equals this transaction's candidate; it removes an added file only when its current SHA still equals this transaction's candidate. Unexpected concurrent edits are never overwritten or deleted. If a rollback action cannot be safely completed, the receipt reports `ROLLBACK_INCOMPLETE` and retains all external backups.

## Explicit non-goals

No GUI/CLI launch, no E1 service call, no adapter dispatch, no runtime, no capture, no encoding, no Godot, FFmpeg/FFprobe, no audio, no WAV, no mux and no release action.
