# Smoke18 Loop visual/layout next gate V1

## Completed evidence

- Six LSEQ source manifest files: exact SHA/byte pins and 6/6 row identity.
- Total timeline: 3,990 frames, 133 seconds at 30 fps.
- Candidate geometry: 720×1280 canvas; 504×896 source viewport at (108,192); top/bottom bands 720×192; zero geometric overlap.
- Pinned font files and D proposals: V4 audit 7/7 pre/post.
- Family music source identity: L01–L05 10/10 WAVs and five identical A/B pairs; L06 separate native A/B source pair, explicit profile/seed lineage, file SHA and RIFF header pass.

## Pending source check

The current AI-work snapshot includes the six source-frame manifests but not the 3,990 PNG source payloads (representative media mode). V5 must inspect those paths against the active checkout. It reads only PNG header/chunk metadata; it does not decode the pixel data.

## Pending editorial/layout check

Six full-span `[0, frame_count)` windows are prepared for `title`, `subtitle`, and CTA, with `language` metadata-only. These remain proposals. No D binder destination is defined; ownership stays held. No runtime font shaping, visual legibility approval, or rendered row review is claimed.

## Exit criteria of this V5 run

- `LSEQ_PNG_HEADERS=3990/3990` and six source manifests pass; or a precise failure report is emitted.
- D field-window/bridge pins and existing contract tests pass without promoting approval state.
- Source pins and protected anchors remain equal pre/post.

A V5 PASS closes path/header availability only. It is not pixel verification, visual QA, E6 acceptance, G4/G5 approval or release authority.
