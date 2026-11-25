# V6 Package Layout Failure — Exact Root Cause and Closure — 2026-11-24

## Observed operator result
The V6 Windows installer completed all ten predecessor pins, staged 15/15 original payload items, and passed the six-frame SubViewport source audit. It then ran 24 tests: 23 passed and one failed with `FileNotFoundError` in `test_actual_pinned_function_signature_is_exact`. The installer is deliberately test-before-copy, so no V6 payload was installed.

## Path analysis
The adapter declares:
`QIMAGE_REL='tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py'`.

The test declares:
`path=Path(__file__).resolve().parents[4] / QIMAGE_REL`.

With the test located at `PackageRoot/tools/c11d/d9/c11e_e6_l4_attempt5_qimage_recovery_v6/test_attempt5_qimage_recovery_v6.py`, `parents[4]` is `PackageRoot`. It does not resolve against `ProjectRoot`.

The original V6 ZIP included the test and `QIMAGE_REL` constant but omitted the compositor at that exact package-relative path. Meanwhile the installer separately pinned the checkout copy at the same relative project path and SHA-256. Both statements can be true: the checkout source existed and was correct, while the package fixture did not exist.

## Minimal corrective change
The closure overlay includes one extra archive member at exactly `QIMAGE_REL`, SHA-256 `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`, 6,483 bytes. The manifest declares it as payload item 16 with identical package and target paths. Installer preflight requires the checkout copy to have the same pinned bytes; ADD_ONLY therefore classifies the target `IDENTICAL` and skips writing it.

No test logic, QImage source, runtime adapter, runner, frozen executor, C11-C or D4.8 code is changed. No Godot or QImage composition occurs during installation.

## Validation boundary
The build validation reruns the focused test suite against the actual extracted package layout, rather than a staging tree with an unarchived fixture. It also verifies every package manifest entry, CRC and sidecar. The Windows PowerShell 5.1 installer itself remains to be executed by the operator; no success is claimed until its receipt exists.
