# CHVIS212 — D9 PREPARE_ONLY adapter hash-domain correction (19-12-2026)

## Why this successor exists

The operator executed CHVIS211 correctly: its installer passed PowerShell 5.1 AST, ValidateOnly, Apply and idempotency; all 26 tests passed. Its adapter then stopped at `CHVIS209_PLAN_IDENTITY_MISMATCH`, before writing any metadata. This was an adapter defect, not corruption in the active checkout.

Root cause: CHVIS211 compared two different SHA-256 domains. The exact CHVIS209 plan JSON has whole-file SHA-256 `5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5`, while its embedded canonical `record_sha256` is `df007c77430033f6ca6736807855da34e2b1123d5fbbe6a060df98d38fc694c2`. Both values are valid and intentionally different. CHVIS211 correctly pinned the on-disk file digest, but incorrectly compared the embedded canonical record digest to that file digest.

CHVIS212 corrects this by retaining `PLAN_SHA` exclusively for whole-file bytes and introducing `PLAN_RECORD_SHA` exclusively for the canonical JSON record. The preflight first verifies the file pin (via protected inputs), then independently validates the embedded self-hash and expected record identity. The package also carries the exact CHVIS209 plan as a test-only fixture and regression tests three cases: real plan accepted; modified record rejected as self-hash failure; different but internally self-consistent plan rejected as identity mismatch.

## No destructive recovery required

CHVIS211 ValidateOnly installed 12 files, Apply added 12, and the second Apply confirmed 12/12 identical. Its adapter ValidateOnly and PrepareOnly both stopped at the same mismatch. Since `perform_preflight` fails before `write_bundle`, CHVIS211 created no output manifest, receipt, sidecars or media. CHVIS212 is a separate ADD_ONLY successor; it does not overwrite or delete CHVIS211 evidence and does not change any protected pins.

## CHVIS212 scope

- ADD_ONLY install of a new adapter, tests, contract, gap register, fixture and updated handover prompts.
- `ValidateOnly`: read-only validation only.
- `PrepareOnly`: exactly one deterministic manifest, one receipt and two SHA-256 sidecars below `artifacts/tests/c11e/e6_d9_execution_adapter_prepare_only/CHVIS212_20261219_V1/`.
- No media creation, no external process launch, no runtime/encoding commands.

## Existing hard blockers remain open

1. The historical E4A.6 Movie Maker raw AVI unexpectedly contained PCM S16LE 48 kHz stereo even though audio export was disabled. That raw route remains prohibited under the CHVIS210 no-PCM candidate; a different PCM-free Challenge source capture has not yet been implemented/proven.
2. The 60→30 `source_index=2*k` mapping remains arithmetic-only proposal, not adopted.
3. Loop colorimetry remains UNDECLARED. Exact Loop/Drill decode/encode and FFprobe argv, process counts, timeouts and concurrency are unbound.
4. CHVIS210 policy is still draft/unapproved; D4.8 V2 and C11-C freeze remain byte-identical. No D9 one-shot authorization exists.
5. Human review remains 0/18 pending. Preserve all 306 review PNGs; do not rerun G2/G4 or accepted review.

## Validation sequence

On the active Windows checkout, verify ZIP and installer hashes first; run the installer in ValidateOnly, Apply, then Apply again; run the PowerShell 5.1 AST; run the CHVIS212 29-test suite; then run adapter `ValidateOnly`. Run `PrepareOnly` only when ValidateOnly succeeds. Check `$LASTEXITCODE` immediately after each Python process and stop at the first nonzero result. Do not copy/move/remove CHVIS211 files.

**Authority remains:** `execution_authorized=false`, `media_created=false`, `G5=false`, `release_authority=NONE`.
