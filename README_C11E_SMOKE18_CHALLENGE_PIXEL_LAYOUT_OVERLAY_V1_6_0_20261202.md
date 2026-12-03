# C11E Smoke18 Challenge Pixel/Layout Prepare-Only Overlay V1.6.0 — 2026-12-02

## Purpose

This add-only overlay advances the Challenge family after the completed V1.5.2 six-selector consumer contract. It installs a fail-closed `PREPARE_ONLY` helper that rechecks the exact V1.5.2 contract/report/receipt, all 18 bound envelopes and sidecars, six canonical Challenge definitions, 24 protected source pins and three additional layout dependencies. It derives logical editorial geometry from the pinned C11C presentation sources and emits a reviewable six-row / 18-probe layout plan for the 117 existing sample descriptors.

This overlay does **not** capture pixels, run Godot, create QImages, perform rendering, invoke D3/FFmpeg/FFprobe, generate audio, mux, encode or create media. It is not a MovieWriter or a multi-selector runtime orchestrator. The policy installed by this overlay is a draft and is not executable or approved.

## Exact installation contract

- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` only.
- PowerShell: native Windows PowerShell 5.1 AST required.
- Mode `Verify`: read-only against the checkout; writes only an external preflight receipt and sidecar.
- Mode `Apply`: add-only to 16 new destinations after exact archive SHA, exact active root, exact preflight receipt and sidecar, and the bound approval token.
- 24 protected source pins; 16 ADD_ONLY payload destinations; path budget 220 characters.
- No clone, staging, mirror, full checkout copy, Robocopy or manual extraction into the checkout.
- Rollback, if ever separately required, removes only exact postimages created by its own receipt.

## Payloads

The 16 destinations are:

1. `tools/c11d/d9/c11e_e6_challenge_pixel_layout_prepare_only_v1.py`
2. `tests/c11d/d9/test_c11e_e6_challenge_pixel_layout_prepare_only_v1.py`
3. `definitions/c11e/test_only/C11E_E6_CHALLENGE_PIXEL_LAYOUT_POLICY_PROPOSAL_V1.json`
4. 13 README, authority, roadmap, index, ledger, gap-matrix, design, contract, status-delta, human-review and continuity-prompt documents under `docs/current/e/` and `docs/current/e/prompts/`.

See the ZIP `OVERLAY_MANIFEST.json` for exact paths, sizes and hashes.

## Expected local checks

Build-host checks: Python compilation PASS; 31 focused tests PASS; source-derived layout extraction against the supplied read-only snapshot PASS (27/27 sources; logical regions header 540x144, body 540x672, footer 540x144); static proposal JSON equals independently derived proposal. These checks do not replace the target-host Windows Verify or the helper's live-source rehash.

The snapshot used for design is `ChallengeEngineV01_STATELESS_AI_WORK_20261201_222244_079_8a6ac3d0.zip`, SHA-256 `71eed957d3a78a4c4be7830bb9333e2bb01fc5f97966d8b04e0c263a30b246c3`, 71,054,977 bytes. It is a point-in-time read-only snapshot, not live checkout truth. The helper must rehash live inputs before emitting a plan.

## Helper execution after Apply audit

Run only after the installation receipt, all 16 postimages and 24 protected pins have been checked. Use Python 3.13.14:

```powershell
$ErrorActionPreference = 'Stop'
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Python = 'C:\Users\vinxe\AppData\Local\Programs\Python\Python313\python.exe'
$Helper = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_challenge_pixel_layout_prepare_only_v1.py'
if (-not (Test-Path -LiteralPath $Helper -PathType Leaf)) { throw 'PIXEL_LAYOUT_HELPER_MISSING' }
$env:PYTHONDONTWRITEBYTECODE = '1'
& $Python $Helper --project-root $ProjectRoot
if ($LASTEXITCODE -ne 0) { throw "PIXEL_LAYOUT_PREPARE_ONLY_FAILED: exit=$LASTEXITCODE" }
```

This helper has a single-use marker at `artifacts/tests/c11e/e6_challenge_pixel_layout_prepare_only_v1/PREPARE_ONLY_CONSUMPTION_MARKER_V1.json`. Do not rerun it if the marker exists. Preserve output and marker on failure; investigate and issue a new versioned successor only after a concrete diagnosis.

## Expected result

- 6 Challenge rows; 18 envelope-bound probes; 6 logical visual source slots; 117 sample frame descriptors.
- 18 envelope content files + 18 envelope sidecars = 36 lineage checks.
- 24 protected pins + 3 additional layout dependencies + 6 canonical definitions rehashed.
- Logical geometry parsed from active source: 540x960, header 144 high, body 672 high, footer 144 high.
- `player_name` and `challenge_label` stay blocked and are not drawn; `language` remains metadata-only.
- Runtime pixel backend remains `UNKNOWN_NOT_PROVEN`; master output transform is not runtime-verified.

## Next stages

A separate, exact, hash-bound runtime design and one-shot approval are required before any Godot or pixel capture. The existing G2 one-shot authorization is consumed and must not be reused. Challenge BPM/duration are still null for the five fresh A/V rows; do not invoke D3 or copy historical CH004 defaults. Drill final D+E outputs and sync require separate media authority and must reuse existing MP4/WAV. Loop remains blocked on source lineage, colorimetry and resampler decisions. Smoke18 remains 0/18 accepted; G4 blocked; G5 not authorized; release authority none.
