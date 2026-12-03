# C11-E Challenge Pixel/Layout Prepare-Only Contract — V1 — 2026-12-02

## Contract identity

Helper: `tools/c11d/d9/c11e_e6_challenge_pixel_layout_prepare_only_v1.py`.
Test: `tests/c11d/d9/test_c11e_e6_challenge_pixel_layout_prepare_only_v1.py`.
Output root: `artifacts/tests/c11e/e6_challenge_pixel_layout_prepare_only_v1/`.
Policy proposal: `definitions/c11e/test_only/C11E_E6_CHALLENGE_PIXEL_LAYOUT_POLICY_PROPOSAL_V1.json`.

## Inputs

The helper is pinned to one existing V1.5.2 consumer run and its exact contract/report/receipt content+sidecars. It validates six canonical Challenge JSON definitions, 18 E6-bound D envelope JSONs and their sidecars, the 24 inherited protected source pins, and three additional layout dependencies. It rehashes the inputs at pre- and post- stages; it never creates or repairs source files/sidecars. The policy proposal in the overlay must match its source-derived output exactly.

## Outputs

One unique run directory under the output root containing:

- `CHALLENGE_PIXEL_LAYOUT_PLAN_V1.json` + `.sha256`;
- `REPORT_V1.json` + `.sha256`;
- `RECEIPT_V1.json` + `.sha256`;
- one root-level `PREPARE_ONLY_CONSUMPTION_MARKER_V1.json` as an exclusive-create single-run marker.

The plan has six rows, 18 one-envelope probe descriptors, six visual slots and 117 sample descriptors. Counts must distinguish 18 envelope content files, 18 envelope sidecars and 36 total lineage checks; six canonical definitions; 24 protected pins; three added layout dependencies; 27 layout-source files total.

## Fail-closed rules

- Fixed active root required on Windows.
- Reject path traversal, symlinks/reparse points, missing files, SHA/size drift, schema/status/run mismatch, governance drift, wrong envelope/selector/timebase/field set, invalid sample indexes, A/B/C projection inequality, non-default Challenge presentation overrides, E4A scope changes and policy JSON mismatch.
- Exclusive create all output files and marker; no overwrite. If the marker exists, stop with `PREPARE_ONLY_ALREADY_CONSUMED_MARKER_EXISTS_NO_REPEAT`.
- Rehash exact direct inputs after output creation.
- Preserve marker and partial evidence after a started run; do not retry. Fix through a new versioned successor only after diagnosis.

## Geometry fields

The helper derives logical 540x960 geometry from the pinned live sources. It records header/body/footer rectangles and C11C text/rule layout. It does not claim that logical units are viewport pixels or that the 1080x1920 target uses an exact 2x transform.

## Execution exclusions

This helper invokes no external process and does not import subprocess. It starts no Godot, QImage, renderer, FFmpeg, FFprobe or other media tools. It creates no pixels, screenshots, WAV, PCM, AAC, MP4, mux, encode, BatchId or dispatch. Human visual acceptance remains pending. `player_name` and `challenge_label` remain blocked/unrendered; language metadata-only.

## One-shot and governance

The `PREPARE_ONLY` marker prevents repeated helper runs. This marker is not a runtime authorization. Any pixel/runtime stage requires a separate exact policy+manifest hash, executable+argv+output allowlist, stop-first-failure controls and one-shot approval. G2 one-shot is consumed. G4 remains blocked; G5 not authorized; E6 0/18; release authority none.
