# C11-E E6 CLI Vertical Slice to Smoke18 — V4 — 2026-11-27

## Purpose

Complete the finite G3 proof via the already-existing CLI and shared E1/D9 service. Do not add a new CLI, Producer, service, binder, timeline or adapter. The active checkout remains authoritative; snapshot data is only a review/test fixture.

## Existing entry points

- `c11c-suite/c11c-producer/c11e_production_cli.py` — E1 adapter.
- `c11c-suite/c11c-producer/c11e_production_service.py` — shared E1 service.
- `tools/c11d/d9/universal_producer_cli.py` — D9 CLI.
- `tools/c11d/d9/universal_producer.py` — canonical D9 resolver.
- `tools/c11d/d9/universal_editorial_model.py`, `editorial_render_bridge.py`, `d_render_adapter.py` — existing D9 editorial and D9.10 plan seams.

## Supported command contract

For each family request file, D9 is called as:

`python -B tools/c11d/d9/universal_producer_cli.py --request <request.json> --output <temp-result.json>`

E1 is called as:

`python -B c11c-suite/c11c-producer/c11e_production_cli.py --request <request.json> --origin CLI --output <temp-result.json>`

Calls are sequential, `shell=False`, with independent stdout/stderr capture and a 180-second per-process timeout. No extra execution option is permitted. The E1 output must be `PASS_E1_PREPARATION_ONLY`, validation valid, renderer false, media false, dispatch false and release authority NONE. E1 CLI remains PREPARE_ONLY. The planned output root must remain absent.

## Canonical G3 requests

| Family | Canonical selection | Mode | Gameplay seed | Music seed | Profiles |
|---|---|---|---:|---:|---|
| Challenge | `challenges / key / CHALLENGE_001` | REVIEW | 193847 | 840001 | REVIEW_720 / social_default_v1 |
| Loop | `visual_loops / c11c_fractal_bloom_v1 / radial_bloom` | PRODUCTION | 100006 | 500006 | REVIEW_720 / social_default_v1 |
| Drill | `visual_drills / tracking / tier-2` | PRODUCTION | 12345 | 840001 | REVIEW_720 / social_default_v1 |

`personalization_enabled=false`; `editorial_profile={}` and `production_override={}`. Canonical editorial values therefore remain UNKNOWN, not silently populated. Gameplay and music seed values remain separate, explicit request fields and forbidden from cross-domain sharing.

## Expected family semantics

- **Challenge:** D3 V5 `challenge_8bit_v1` planning binding only; no audio engine invoked and no Challenge editorial field consumed by E1. This is not the earlier 18-probe replay.
- **Loop:** preserve `ORGANIC_BLOOM` C11-C family music profile, radial_bloom grammar, REVIEW_720 720x1280@30 composition, identity frame order/no temporal resampling, `-NoSound`; UNKNOWN title/subtitle/CTA suppress with no visibility window. Audio is not selected/generated/materialized in G3.
- **Drill:** preserve `PRESERVE_EXISTING_C11C_FAMILY_MUSIC_V4`, `FLOWING_VECTOR`, request.music_seed domain; preserve native phase sequence PRE_ROLL/GAME/END_CTA/DONE and native CTA precedence; no launcher and `-NoSound`.

## Evidence linked before CLI

G0 active receipt `G0A3_20261127T164951Z_CE264929`; G1 LSEQ 6/6 receipt; G2 Challenge 18/18 receipt; Drill readback 6 rows/91 pins/1,680 historic checks; Drill preparation matrix with six E4C receipt hashes and bytes. Check only the six small E4C receipt JSON objects, not their media and not their 91-file source trees. Hydration V2 is 1,801/1,803 BLOCKED and preserves two CH004 NO_AUTO_WAIVER divergences; do not infer a global PASS or waiver.

## G3 receipt and boundaries

A PASS receipt links G0/G1/G2/Drill reuse evidence, all 11 source pins before/after, both D9/E1 result JSONs per family, the hash parity, seeds, editorial fields and side-effect readbacks. Output exists only under `artifacts/tests/c11e/g3_cli_plan_readbacks/<RUN_ID>/`. Request files and CLI result files are in the evidence run folder. Planned `artifacts/production/c11e/<request_id>` folders must not be created.

G3 PASS is only a plan/readback proof; it is not an E6 A/V result and does not freeze the matrix. The subsequent gate is independent G3b matrix review/freeze, then G4 authority preparation. E6 accepted remains 0/18.


## G3 delivery correction — 2026-11-27 V1.2

G0 A.3 remains closed; G1 LSEQ, G2 Challenge and historical Drill evidence are reused without rerun. The first G3 installer was retired for a 65-character D4.8 pin typo; V1.1 was retired because the launcher expected a stale 25-test summary. V1.2 corrects the 64-character immutable pin and uses the manifest-driven Python suite count (34 tests). The suite covers exact D9/E1 plan-only argv, package-only metadata boundaries, 22 ADD_ONLY destinations, SHA/size shape and launcher governance checks. The external Windows PowerShell 5.1 rehearsal must parse the harness/launcher/installer, reject a deliberate conflicting preimage without changing it, then prove 22/22 first install and 22/22 idempotent second install in isolated temporary roots. The rehearsal receipt embeds all 22 destination paths/SHA-256 postimages and the exact 24-file temporary path set; the outer launcher compares both sets with the final ZIP manifest and binds the rehearsed installer SHA to its manifest row. It skips live checkout preflight and G3 execution. Do not use the active-checkout launcher until the native AST and rehearsal receipt both PASS. G3 remains NOT RUN; E6 acceptance remains 0/18; `release_authority=NONE`; renderer, dispatch and media remain OFF.
