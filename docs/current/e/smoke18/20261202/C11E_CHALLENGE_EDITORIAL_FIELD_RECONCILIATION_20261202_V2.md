# Challenge Editorial Field / Layout Reconciliation — V2 — 2026-12-02

## Reconciled source evidence

D1.1 recovers source video, source presentation and asset references for the selected six Challenge rows. It leaves native timing and logical geometry UNKNOWN. For CH005/006/007 the delivery profile is also UNKNOWN.

D1.5 establishes logical canvas 540×960 and structural regions:

| Region | Logical rectangle |
|---|---|
| Header | `[0,0,540,144]` |
| Body | `[0,144,540,672]` |
| Footer | `[0,816,540,144]` |

Physical delivery 720×1280 is a post-capture transform. Master 1080×1920 is a separate target whose transform is not runtime-verified. D1.5 explicitly leaves safe-area insets, CTA geometry, typography constraints and asset fit/crop UNKNOWN.

D1.7 has nine unique mappings and prohibits Challenge-specific layout overrides. The selected six inherit `instagram_reels_v1`, but geometry/timing and editorial copy, typography, safe areas, CTA and asset-fit remain UNKNOWN.

## D9.9 field namespace

| Field | Current evidence | Disposition |
|---|---|---|
| `title` | semantic/header proposal; no approved D9.9 visibility window | Not approved for runtime payload yet |
| `subtitle` | semantic/header proposal; no approved D9.9 visibility window | Not approved for runtime payload yet |
| `call_to_action` | semantic/footer proposal; no approved D9.9 visibility window | Not approved for runtime payload yet |
| `player_name` | no approved geometry or visibility window | BLOCKED / do not draw |
| `challenge_label` | no approved geometry or visibility window | BLOCKED / do not draw |
| `language` | metadata only | Do not draw |

The Challenge phase namespace `hook`, `reveal`, `cta` is not an alias for universal D9.9 fields. Do not translate between namespaces or infer window ownership. The D renderer checkpoint shows 14/14 canonical-to-review parity, but actual visual payload consumption is 0/14; approved Challenge universal-field windows are 0/5 and evaluated windows are zero.

## Runtime implications

The current `C11EChallengeLiveEditorialConsumer.gd` hard-pins the legacy E4A CHALLENGE_004 policy. The existing pixel harness is CH004-only. No approved six-selector pixel coordinator exists. `validate_only` calls an audio hook that returns audio-disabled and exits before `_process`; this is not pixel capture. The non-validate generator route contains an audio/export hook and must not be invoked as a visual-only path without a redesigned seam.

## Required operator decisions before successor policy approval

- Approve field visibility windows and phase mapping explicitly, with provenance and frame intervals per field; or explicitly suppress a field.
- Decide whether `player_name` and `challenge_label` remain omitted or define exact approved geometry and safe area.
- Supply actual typography constraints, CTA bounds and asset-fit/crop policy if those elements are intended to render.
- Keep source logical, delivery and master canvases distinct and qualify both transformations independently.

Until these decisions exist, `DRAFT_NOT_APPROVED_NOT_EXECUTABLE` remains mandatory.
