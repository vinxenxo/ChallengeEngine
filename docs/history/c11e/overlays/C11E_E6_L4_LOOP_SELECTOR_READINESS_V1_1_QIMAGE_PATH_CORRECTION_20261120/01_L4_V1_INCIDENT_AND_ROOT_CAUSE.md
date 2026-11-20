# L4 V1 incident and root cause

## Observed result

The operator installed L4 V1 successfully (24/24 ADD_ONLY destinations; install receipt SHA-256 `4a9236f283caf6f06c01773f3e7eee10913cb5c503f4ec53eeeb2c4e763953e5`) and its focused suite passed 66/66. The V1 readiness runner then stopped before selector evaluation with `PINNED_SOURCE_MISSING:tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py`.

## Root cause

The V1 auditor hard-coded a root-level QImage module path. The accepted V5 source manifest (`definitions/c11e/test_only/C11E_E6_L2_QIMAGE_REPAIR_SOURCE_MANIFEST_V5.json`, SHA-256 `bda926f2d455024dd306c4615b70f1549da969c16094fda2b9b27735dcbb2d2a`) declares the same module under the earlier probe payload: `tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py`.

The expected module digest is `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`, size 6,483 bytes. The V1 path was incorrect; its SHA and byte expectation were not the problem.

## Impact and containment

V1 failed closed before readiness output. It did not invoke Godot, QImage, FFmpeg, FFprobe, audio or mux. No selectors were rendered or accepted. The V1 install and tests remain valid as installer/test evidence, but V1 does not have a PASS readiness receipt.
