# CHVIS197 — D-envelope project-relative path normalization handover

## Current state
CHVIS196 one-shot is failed and consumed. Its first Godot invocation reached `GeneradorMaestro` initialization, then failed before capture with `CHVIS196_PRE_RUNTIME_BLOCK=D_ENVELOPE_PATH_DIFFERS_FROM_INVOCATION_DESCRIPTOR`.

## Root cause
The descriptor stores `envelope_path` relative to the project root (without `res://`). The approved CLI argument carries the equivalent Godot resource path (`res://...`). `_load_and_validate_authorization()` already normalized the descriptor value by prefixing `res://` before `ProjectSettings.globalize_path()`. `_configure_c11e_live_editorial_consumer()` repeated the comparison without that prefix and therefore compared a non-localized relative path against a localized resource path.

## CHVIS197 correction
The CHVIS197 controller uses the same `ProjectSettings.globalize_path("res://" + descriptor_envelope_path)` normalization as the earlier authorization check. It leaves the original descriptor envelope path, CLI argv, envelope bytes/hash, editorial source and sample data unchanged. The CHVIS197 runner additionally checks all 18 `--c11e-editorial-envelope` argv values against the descriptors before the one-shot is consumed.

## Preserved scope
18 Challenge invocations; 6 Loop + 6 Drill rows; 8,370 pixel compositions; 306 review PNGs; sequential execution; STOP_FIRST_FAILURE; no retry; audio/G5/mux/encode/FFprobe/dispatch/release prohibited.

## Runtime status
CHVIS197 is prepare-only and P14-bound. No runtime authorization files, one-shot marker, Godot process, QImage call, FFmpeg call or output captures have been created by this package build.
