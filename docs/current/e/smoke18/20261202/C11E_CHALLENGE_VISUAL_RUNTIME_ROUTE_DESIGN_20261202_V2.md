# Challenge visual runtime route design — V2 — 2026-12-02

## Purpose

This version documents a source-pin verification bug found in the V1.7.1 PREPARE_ONLY helper and its narrow correction. It does not redesign the Challenge renderer or authorize runtime.

## Exact root cause

The helper declares both `ROUTE_PINS` and `EXECUTION_ROUTE_PINS` as `(relative_path, expected_bytes, expected_sha256)`. `verify_file(root, relative, expected_sha, expected_bytes)` has the opposite order for the last two parameters. Three V1.7.1 call sites passed the tuple values positionally without adapting them:

1. route-source precheck;
2. execution-source precheck;
3. route-source post-write rehash.

The failure `SOURCE_BYTES_MISMATCH:docs/current/d/D1.1_CHALLENGE_VISUAL_EDITORIAL_MAPPING_V1.0.md:2260:7060...` is explained exactly: `2260` was the actual size and the SHA string was incorrectly passed as `expected_bytes`. The check failed before comparing the content SHA and before V1.7.1 created its internal marker.

## V1.7.2 correction

`verify_source_pin_group()` unpacks `(relative, expected_bytes, expected_sha)` and calls `verify_file(root, relative, expected_sha, expected_bytes)`. `verify_route_source_pins()` applies the same path to both source groups. The run function calls this combined validator before analysis and again for post-write rehash. No duplicated hand-written loops remain.

Two regression tests cover:
- exact positional argument order for all eight route pins and eight execution pins;
- correct rejection of byte-count and SHA drift on a real temporary file.

The static snapshot inspection confirmed all 16 expected route-source records match their declared sizes and SHA-256 values. The live V1.7.2 run must independently verify the current active checkout; snapshot verification is not live-checkout evidence.

## New one-shot boundary

The corrected helper is named `c11e_e6_challenge_visual_runtime_route_prepare_only_v2.py`. It uses output root `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2` and marker `PREPARE_ONLY_CONSUMPTION_MARKER_V2.json`. This avoids collision with the V1.7.1 external guard and any V1 output. Run it exactly once only after the V1.7.2 install plan/receipt/postimage audit passes.

## Unchanged route findings

The V1.6.0 logical geometry evidence, D1.1/D1.5/D1.7 mappings, D renderer audit (14/14 parity, 0/14 visual payload consumption), zero approved universal-field windows (0/5), CH004-only E4A consumer/pixel backend, and lack of an executable six-selector visual-only runner remain unchanged. The static route proposal is not an execution route.

No Godot, QImage, pixel capture, audio, D3, FFmpeg/FFprobe, mux, encode, media, BatchId or dispatch is invoked or authorized.
