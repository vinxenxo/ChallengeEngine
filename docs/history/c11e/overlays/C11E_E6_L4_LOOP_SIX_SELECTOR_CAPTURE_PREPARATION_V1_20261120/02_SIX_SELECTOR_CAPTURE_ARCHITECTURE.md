# 02 — Six-selector capture architecture and invariants

## Selected unit of work

This increment implements one direct frame-zero capture per each of six selectors. It does not render 20–23 seconds per row and does not create videos. Gameplay and music seeds remain distinct domains. Music generation is disabled for this pixel-only proof.

## Capture architecture

- Existing C11-C scene and its pinned prototype script are copied, read-only, into one temporary Godot project.
- Two Godot invocations are proposed: one import/global-class scan; one GDScript process that captures six rows sequentially.
- The script sets `C11C_SEED` and `C11C_VISUAL_GRAMMAR` before loading each exact scene, and verifies the instantiated `_seed`/`_variation.grammar_name` values against the approved row.
- Each row uses a fixed 720x1280 SubViewport, requires RGBA8 and alpha 255 on every pixel, then extracts RGB channels byte-for-byte into RGB24 (stride 2160; 2764800 bytes). No color transform or colorimetry inference is used.
- Python then loads the exact manifest-declared nested QImage consumer with `sys.modules` registration before `exec_module` and composes exactly six images with the accepted SmoothTransformation method.
- Source pins are rehashed before and after; output roots are unique; no retry after failure; partial evidence is preserved.

## Governance

The existing family binder/producer and C11-C sources are untouched. No parallel binder, Producer, adapter or module is added. D4.8 V2 remains immutable and BLOCKED; this package is only a proposal/preparation phase.
