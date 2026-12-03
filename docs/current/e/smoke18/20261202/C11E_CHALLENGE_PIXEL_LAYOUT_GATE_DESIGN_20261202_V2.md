# C11-E Challenge Pixel/Layout Gate Design — V2 — 2026-12-02

## Status

Design advanced to a source-derived logical-geometry `PREPARE_ONLY` implementation in overlay V1.6.0. No active-checkout Verify/Apply has been run for V1.6.0; this is not a pixel execution approval.

## Inputs already closed

Use the V1.5.2 consumer contract run `CHALLESIXVISCONTRACT_20261202T102621Z_3C23022A`, exactly once. Contract SHA `f228aa7d9f484a594143f10c625699d58c1d1cc07eef6ed64a1712edc41e49ff`, report SHA `002f67a2b442be7501b27fb2f3aa263d0505b33ae3b042ac78890952ef3fea1d`, receipt SHA `498cb4bfcaef05afd01e87a65244ebef8c2a547d23490cef436f23e41bb09419`. It contains six rows, 18 nested probes, six logical slots, 117 sample descriptors and 6/6 A/B/C projection matches. Lineage 36 content + 36 sidecars = 72 checks. Do not rerun it or G2.

## Source-derived layout model

Live preflight inputs include the 24 source pins and three further layout dependencies, including `PresentationProfile.gd` and the two fonts. Expected model from the read-only snapshot, to be rehashed live:

- logical source canvas 540x960;
- header: `(x=0,y=0,w=540,h=144)`;
- body: `(0,144,540,672)`;
- footer: `(0,816,540,144)`;
- `social_default_v1`, header/footer ratios 0.15 each;
- header label: `(0,0,540,120)`, centered/bottom, clip, Inter Bold 29/17;
- header rule: `(36,140,468,1)`;
- footer label: `(0,850,540,110)`, centered/top, clip, Noto Sans Mono 16/12, wrap width 508;
- footer rule: `(36,830,468,1)`;
- D reserved bands opaque black.

The output master canvas is 1080x1920. Its 2x dimension ratio is descriptive only; do not use it as pixel transform until a runtime proves it.

## Field policy

- `title`, `subtitle`: HEADER, HOOK only, and only while a matching non-empty window is active.
- `call_to_action`: FOOTER, CTA only, and only when its window is active.
- `player_name`, `challenge_label`: remain blocked; geometry unresolved; do not draw.
- `language`: metadata only; do not draw.
- E4A presentation approval applies only to CHALLENGE_004, not the six-selector scope.

## Required future pixel assertions

For each of 117 target samples, a future runtime must capture native frame immediately before and composed frame immediately after D application, without source mutation. Verify dimensions, pixel format, stride, byte length, source-frame identity, body pixel preservation, opaque reserved bands, title/subtitle/CTA pixel bounds and phase windows, hide inactive labels/rules, prevent stale phase leakage, prove blocked fields are not drawn, and report actual header/footer/native CTA owner frame counts. A/B/C visual comparison may compare shared gameplay/editorial pixels; music-seed difference must not be interpreted as visual difference.

## Runtime seam and limits

The D consumer is one-envelope-per-instance. Plan for 18 sequential consumer invocations, maximum concurrency one, unless source-level evidence proves another safe design. No MovieWriter, mux, delivery exporter or audio path. Godot headless viewport pixel support is not proven and must be narrowly demonstrated first. Runtime policy must specify exact Godot path, version token and SHA; exact argv/import/execution order; environment; process/timeouts/failure handling; output allowlist/cardinality; cleanup; report/receipt schema; pre/post source rehash and pins; and prohibited side effects.

Generic TEST_ONLY continuation does not authorize runtime execution. Exact policy and manifest hashes require separate operator approval, fresh one-shot ID and independent G4/G5 gates. No use of consumed G2 approval.
