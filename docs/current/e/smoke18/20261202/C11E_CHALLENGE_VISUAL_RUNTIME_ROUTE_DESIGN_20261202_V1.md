# Challenge Visual Runtime Route — Design V1 — 2026-12-02

## Purpose

Define the smallest next engineering seam after V1.6.0 logical geometry PREPARE_ONLY. This is a static design and evidence reconciliation, not an execution-ready policy. It must not be interpreted as pixel or renderer approval.

## Closed inputs

- V1.5.2 contract: six selectors, 18 probe descriptors, six source slots, 117 sample targets, 6/6 A/B/C mappings.
- V1.6.0 geometry: logical 540×960; Header [0,0,540,144], Body [0,144,540,672], Footer [0,816,540,144]; 18 envelopes plus 18 sidecars; 24 protected pins + 3 additional layout dependencies.
- D1.1, D1.5 and D1.7 source evidence plus three D renderer checkpoint documents.

## Exact route status

| Route part | Evidence | Disposition |
|---|---|---|
| Canonical → review chain | 14/14 parity | PASS identity/review linkage only |
| D9.9 visual payload | 0/14 consumed | BLOCKED |
| Challenge universal-field windows | 0/5 approved; 0 evaluated | BLOCKED |
| Existing live consumer | generic identity/timebase; E4A policy hash pinned CH004 only | Do not widen/modify |
| Existing pixel runner | E4A CH004 only | Not a six-selector route |
| `validate_only` | audio hook returns disabled, then exits before frame processing | Not pixel capture |
| Non-validate generator route | audio/export hook present | Not safe as unguarded visual-only |
| D9 MovieWriter argv | 3 token references, zero invocation candidates | No six-selector coordinator found |
| G2 runtime readback | 18-probe one-shot consumed | Never repeat; not pixels |

## Required field and layout decisions

D9.9 universal fields are `title`, `subtitle`, `call_to_action`, `player_name`, `challenge_label`. They must not be aliased to Challenge phase fields `hook`, `reveal`, `cta`.

- `title`, `subtitle`, `call_to_action`: D1.7 semantic-region evidence exists, but approved windows and runtime field-payload consumption remain absent.
- `player_name`, `challenge_label`: no approved geometry. Keep omitted/not drawn unless an explicit layout decision defines owner, region, bounds, visibility window, safe area and typography.
- `language`: metadata only.
- Safe-area, CTA bounds, typography constraints and asset crop/fit are unknown. Do not introduce generic defaults.
- Keep logical 540×960, delivery 720×1280 post-capture, and 1080×1920 master as separate domains. No assumed 2× raster transform.

## Successor implementation (future)

1. New D-owned field payload consumer with an exact policy hash and explicit per-field routing/window contract; leave the CH004-pinned E4A consumer unchanged.
2. One canonical selector + one exact E6 envelope per runtime process: 18 sequential instances, maximum concurrency one. Do not use the already-consumed G2 runtime readback as capture.
3. A proven visual-only capture harness that cannot call the audio pipeline, mux, export or dispatch. Do not rely on `validate_only`, and do not invoke non-validate `GeneradorMaestro` as an unguarded visual-only route.
4. Pin exact Godot executable path, version and SHA; project/scene argv; viewport capture implementation; frame selection; output allowlist; process count; timeout; stop-on-first-failure; receipt schema; pre/post source pin expectations.
5. Prepare an independent exact policy/manifest hash and one-shot gate. Operator approval must bind that exact pair before any runtime call.

## Current execution boundary

`runtime_authorized=false`; `godot=0`; `qimage=0`; `renderer=0`; `pixel_capture=0`; `audio=0`; `ffmpeg=0`; `ffprobe=0`; `mux=0`; `encode=0`; `media_files=0`; `dispatch=0`. Status `BLOCKED_NOT_EXECUTABLE`.
