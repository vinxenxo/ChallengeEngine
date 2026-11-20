# C11-E E6 L4 Manifest Preparation V1.1 — Installer and test contract

## Corrected file

The sole replacement is `tests/c11e/e6_l4_manifest_preparation_v1/test_l4_manifest_preparation_v1.py`. The installer requires the exact V1 preimage SHA-256 before replacing it and verifies the V1.1 postimage after the atomic replacement. If the V1.1 postimage is already present, it records `SKIP_IDENTICAL`; any other current hash blocks before writes.

## Package manifest location

`PACKAGE_MANIFEST_V1.json` and `PATCH_MANIFEST_V1.json` are archive-control files. They remain in the extracted temporary package directory and are not copied into the checkout. The tests use the exact installer path from the environment variable to resolve the package manifest from the installer directory.

## Installer protections

- Windows PowerShell 5.1 AST parse of the running installer before writes.
- ZIP SHA-256 and sidecar exact basename/hash verification.
- Exact ZIP member inventory; extracted package/patch manifest identity with ZIP entries; running installer identity with its ZIP entry.
- Every package payload checked by byte length and SHA-256 against the package manifest.
- C11-C, D4.8 V2, L2 V5, L3, L4 V1.1, the six predecessor receipts/reports, QImage module and visual PNGs are revalidated before the first write.
- Exact V1 test preimage SHA-256; no wildcard or fallback replacement.
- Four add-only documentation/prompt destinations; conflicting existing files block.
- Receipt directory and backup directory created before payload mutations; replacement backup remains inside the transaction receipt directory.
- Same-volume `File.Replace`; postimage validation; rollback restores only a replacement whose current bytes still match the overlay postimage and removes only newly added files whose hashes still match.
- No Git commands; operator-managed commits; SHA-256 source pins enforced.

## Scope

No Godot, QImage, FFmpeg, FFprobe, audio, mux, dispatch, BatchId, Smoke18, production media, renderer activation, C11-C modification or D4.8 modification. `E6_ACCEPTED=0`; `RELEASE_AUTHORITY=NONE`.
