# Installer and readiness audit

The installer is PowerShell 5.1 AST-gated, ZIP-manifest-driven, ADD_ONLY, preflights all collisions and predecessor receipts before writes, uses short sibling temporary names, verifies exact postimages and rolls back only transaction-owned additions. Its receipt directory is created before payload writes.

The Python readiness auditor is read-only. It checks V4/V5/L3 receipts, sidecars, the L3 report, the six selector rows, six R1P receipts and their source pins, seed/grammar overrides and `.tscn` to prototype bindings. It writes only a unique report/receipt under `artifacts/tests/c11e/e6_l4_loop_selector_readiness_v1/`. No Godot/QImage/media processes are invoked.
