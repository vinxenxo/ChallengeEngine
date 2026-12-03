# CHVIS172 output-root contract mismatch — incident record V1 — 2026-12-02

## Defect

V1.7.2 helper source defined `OUTPUT_REL` as `...prepare_only_v1`, while the package contract, runner and marker receipt expected `...prepare_only_v2`. The marker name itself was `PREPARE_ONLY_CONSUMPTION_MARKER_V2.json`; its parent directory was wrong. The helper exited 0 and produced the static evidence; the post-run path assertion then raised `CHVIS172_HELPER_OUTPUT_OUTSIDE_V2_ROOT`.

## Disposition

This is a package path declaration defect. It does not invalidate the 33/33 tests, 18/18 ADD_ONLY installation, 18/18 postimages, 24/24 pins or the static evidence itself. The recovery auditor verified the existing V1 outputs and their sidecars/links, confirmed 2/2 consumed guards and did not rerun or rewrite them. The original V1 output remains historical evidence and must not be deleted or moved.

## Correction boundary

V1.7.3 adds a new versioned helper and test path; it sets output root V2 and keeps marker V2 beneath it, with a unique run-id prefix `CHVISROUTEPREP3_`. It reuses the established source pins and policy semantics. No existing source or installed V1.7.2 artifact is overwritten.
