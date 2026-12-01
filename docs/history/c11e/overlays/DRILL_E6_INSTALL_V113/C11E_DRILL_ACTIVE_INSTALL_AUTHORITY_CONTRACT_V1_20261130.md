# C11-E Drill Direct Active-Install Contract V1.1.3 — 2026-12-01

## Scope and target

This contract governs only `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip` and its exact sidecar/manifest. The only permitted installation root is:

`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

V1.1.2 is superseded and must not be run. Its external helper attempted a recursive full-checkout `robocopy /E`, which was explicitly prohibited and failed. V1.1.3 contains no checkout-copy, clone, mirror, temporary checkout, staging checkout, `robocopy`, `Copy-Item` or rehearsal path.

## Execution model

The installer `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1` opens the archive directly with .NET ZIP APIs. It validates the archive sidecar/SHA, exact archive member inventory, member byte counts and SHA-256, ADD_ONLY manifest, path traversal/symlink constraints, nine exact protected source pins, destination collisions and 220-character path budget. It does not extract the package. It has no `PackageRoot` parameter.

### Verify

`Mode=Verify` is read-only against the active checkout. It writes only a uniquely named receipt and sidecar in a pre-existing `ReceiptDir` outside the checkout. The receipt binds the exact archive SHA, active root, native PowerShell 5.1 version, 9/9 pins and the 21 destination preimages. It records `project_checkout_mutated=false`, `full_checkout_copy_performed=false`, `staged_checkout_created=false`, and `active_install_authorization=NOT_GRANTED_BY_PREFLIGHT`.

### Apply

`Mode=Apply` writes only to the active checkout. It must require:

1. `ProjectRoot` and `ExpectedActiveRoot` both equal the exact active root above.
2. A direct read-only preflight receipt and sidecar outside the active checkout, with exact receipt SHA, archive SHA, root, native PowerShell 5.1, 9 pins and 21 payload count.
3. A distinct approval string exactly equal to:

`AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ADD_ONLY_V1|<archive_sha256>|<active_project_root>|<preflight_receipt_sha256>`

The installer reruns package/member validation, source-pin verification and destination preflight immediately before its first project write. It streams each declared ZIP entry into a same-directory temporary file in the **primary checkout**, checks its exact byte count and SHA, then atomically moves it into its declared destination. It never copies the checkout or stages another project. Existing exact postimages are idempotent; any different destination content blocks the transaction before writes. It creates a transaction plan/sidecar before the first project write and a completion receipt/sidecar after postimage verification.

On failure, it removes only files created by that transaction whose current SHA equals the expected package postimage, then only empty directories created by that transaction.

### Rollback

`Mode=Rollback` requires the exact install receipt and sidecar, exact archive/root match, and a separate approval string:

`AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ROLLBACK_V1|<install_receipt_sha256>|<active_project_root>`

Only receipt-owned files with an exact current postimage SHA may be removed. A divergent postimage blocks rollback. Only empty directories created by that transaction may be removed.

## Non-negotiable resource constraints

- One checkout only: the active checkout above.
- No full-checkout copy, robocopy, clone, mirror or staged project tree.
- No package extraction into the checkout. Installer streams directly from ZIP.
- No Git checks. C11-C, D4.8, AGENTS, CONTINUE and E4C source anchors remain immutable; all nine protected pins are checked.

## State boundary

The overlay adds the D-owned Drill editorial adapter and documentation only. The adapter remains `PLAN_ONLY`. Installation does not execute the adapter, does not prove fixture visual consumption, does not compose frames or decode MP4, and does not invoke Godot, FFmpeg, FFprobe, audio generation, mux, dispatch or media. `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
