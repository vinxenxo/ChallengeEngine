# C11-D → C11-E Full-Family Roadmap — V151 — 2026-11-25

## Product objective

Complete one D+E production service for Challenge, Visual Loop and Visual Drill while preserving C11-C mechanics, simulation truth, canonical definitions, family-specific binders/timelines and family music. C11-C 2.19.12 remains the sole production video factory until E1 connection, E6 Smoke18, E7 Matrix101, E8 historical regression, independent acceptance, immutable freeze and explicit governance cutover.

## Phase state

- E0 CLOSED.
- E1 PREPARE_ONLY; family adapters NOT_CONNECTED_E1.
- E4A/B/C accepted within their declared scopes.
- E5 PASS_CLOSED_TEST_ONLY.
- E6 Smoke18 ACTIVE, 18 A/V rows; `E6_ACCEPTED=0`; matrix not frozen.
- E7 Matrix101 pending: 54 Challenge + 27 Loop + 20 Drill; CH008/009 held (11s declared versus 12s phase sum), 99 provisional.
- E8 independent acceptance, historical C→E regression, immutable freeze and explicit cutover pending.

## E6 progress

### Loop

Full-timebase sequence run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` is a technical PASS for 6/6 selectors and 3,990 source/3,990 QImage PNGs, with Godot import/parse-only/capture exit zero. The operator approved full-sequence visual review 6/6. No rerun. Metadata exporter is installed after a corrected exact source pin; the compact export remains pending. Source Closure V2 remains historical 116 PASS/2 PENDING/0 FAIL. Colorimetry UNDECLARED and the separate synthetic resampler gate remains pending.

### Challenge

Static readback contract: six selectors, 18 A/B/B_REPEAT/C_CHANGED_MUSIC_SEED envelopes, 117 vectors. Read-only reconciliation is prepared. The D9 multi-selector runtime orchestrator is missing; existing E4A.6/E4A.7 are CH004-specific and E3 audio is CH001-pilot-specific. Five fresh A/V groups remain and CH004 reuse is conditional. Next: D9-owned PREPARE_ONLY selector-generic orchestration; exact TEST_ONLY authority before Godot/media.

### Drill

Six E4C A/V reuse candidates are identified and pinned. Historical Hydration V2 reports 1,680/1,680 nested Drill checks PASS and six receipts; its two historical failures concern CH004 only. A new audit rehashes the six receipts and 91 distinct source files, checks family/timeline/seed/timebase invariants and honors the explicit November 12 D-owned design decision. No E4C rerun. A/V reuse candidacy is not E6 acceptance.

## Ordered path

1. Finish LSEQ compact metadata export; do not copy source/composited PNGs.
2. Run current-checkout Challenge/Drill readback audit once.
3. Implement Challenge D9 selector-generic orchestrator PREPARE_ONLY, with no second Producer/binder/renderer.
4. Reconcile Drill rows against E6 row predicates and existing E4C evidence; do not regenerate media.
5. Freeze exact 18-row matrix and evidence reuse rules.
6. Prepare D4.8 Smoke18-only successor, exact process/output allowlists and independent one-shot TEST_ONLY approvals. No general approval bypass.
7. Execute bounded A/V tests, QA and human review only after authority passes.
8. E7 Matrix101; E8 historical C→E acceptance and explicit cutover.

## Invariants

Frozen C11-C manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` unchanged. No core/generator/mechanics/audio/binder/RNG changes, no sixth suite module, no parallel Producer. `renderer=OFF`, dispatch/media false, `release_authority=NONE`. No Git checks; operator manages commits; SHA pins enforced.
