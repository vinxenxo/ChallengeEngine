# Attempt 4 architecture

- Keep the V1.7 preparation module and V1 executor pinned and unchanged on disk.
- Reuse Attempt 3 preparation evidence (`17/17`) after exact SHA checks; do not rerun L2, L3, executor 48/48 or the V1.7 preparation tests.
- Apply adapter wrappers in memory only.
- Temporary Godot project: predecessor 49 source members + nine additional C11-C frozen resources + one E6-specific fail-fast capture harness = 59 members.
- Every added C11-C resource must match both its path/hash/byte tuple and the frozen C11-C manifest. Copy only into the unique temp project; delete the temp project after run or retain it only if cleanup fails and receipt says so.
- Static scan of `res://` references of selected scenes, prototypes and renderers must resolve within this 59-member closure. Dynamic `%d_authoring.json` output locations are outputs, not source inputs.
- The nine new resources include Geometric Waves, Invisible Forces, Living Particles (renderer, shader and Tron Road helper), and Sacred Symmetry renderers/shaders.
- Import: one headless editor import process. Capture: one Windows DisplayServer windowed GL Compatibility process, Dummy audio, 320x240 host. Capture itself is not headless.
- Immediate watchdog termination on script/scene resource errors, plus 180-second upper bound. No retry.
- Capture GDScript validates attached script and integer `_seed` type before readback.
- RGB24 source pixels must be exactly PNG-decodable and not flat grey/blank before QImage work.
- QImage: six compositions, 720x1280 RGB888, 2,764,800 bytes each, existing black reserved geometry and SmoothTransformation accepted choice; no color transform or colorimetry inference.
- Build-side static verification on the exact Nightly snapshot: all 49 predecessor files SHA-pinned, nine additional frozen dependencies SHA-pinned, Attempt 4 harness SHA-pinned; 59 resources scanned, 37 static `res://` references resolved, zero missing. Five dynamic authoring output paths are excluded.
- Focused Attempt 4 adapter tests: 23/23 PASS. ZIP CRC and all 24 payload SHA/byte entries verified. This is package/build QA, not native Windows PowerShell/Godot execution; the user's installer performs PS 5.1 AST/runtime/test checks.
