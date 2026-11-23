# L4 executor installer and governance

The installer is external to the ZIP and must run under Windows PowerShell 5.1. It verifies its own SHA sidecar, package ZIP SHA/bytes/sidecar, exact archive inventory, both manifests, every payload SHA/byte count, path containment, 220-character path budget, no reparse paths, five exact predecessors and the frozen C11-C/D4.8 pins before writes.

The transaction is ADD_ONLY: `CreateNew` temporary files in each destination directory, `Flush(true)`, postimage rehash, same-directory atomic `File.Move`, receipt inside transaction, and rollback of only files whose current hash and byte count still match transaction-owned postimages. Git is never invoked; commits remain operator-managed.

The executor requires an operator-created record at `definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json`. Both approval blocks must explicitly bind to policy SHA `947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867` and manifest SHA `c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701`. The installed template is pending and non-authorizing.

C11-C and D4.8 V2 remain immutable; renderer/media/dispatch OFF outside this narrow test-only invocation; FFmpeg/FFprobe/audio/mux/BatchId/Smoke18 prohibited; E6 accepted 0; release authority NONE.


## Installer source-root hardening

The payload source path is now passed through `Assert-Contained $PackageRoot` and its parent chain is checked for reparse points before `Test-Path`, byte-length inspection or hashing. This prevents a tampered path in a manifest from causing reads outside the extracted package root. Regression tests 40–44 cover source containment/order, reparse validation, preflight temp-path budget ordering, owned-postimage-only rollback, and absence of `Expand-Archive`/Git commands.

Protected predecessor/C11-C/D4.8 reparse chains are also checked before initial and post-write pin reads. Rollback now rechecks reparse chains and preserves any unverified postimage/temp/directory rather than following a changed link. Tests 45–48 cover these checks.
