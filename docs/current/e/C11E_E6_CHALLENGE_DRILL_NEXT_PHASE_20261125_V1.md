# C11-E E6 Challenge + Drill Next-Phase Plan — V1 — 2026-11-25

## Purpose

Prepare both remaining families for bounded E6 runtime readback without reopening E4/E5 or launching unapproved media. This is PREPARE_ONLY. It does not create a new renderer, binder, Producer or family adapter.

## Challenge preparation

- Existing installed static live-consumer readback contract: 18 envelopes (six selectors × A/B/B_REPEAT/C_CHANGED_MUSIC_SEED) and 117 vectors. Treat the existing receipt and source pins as authoritative; no regeneration.
- Selectors: CHALLENGE_001, 002, 004, 005, 006, 007. CH003 excluded for seed collision; CH008/009 held for 11s/12s timing discrepancy.
- Read-only checks: exact receipt/sidecar; all 18 envelope hashes; selector and variant mapping; 117 vector count; consumer and adapter pins; HOOK/CTA ownership; field windows; source native fps/timebase/frame ranges; output collision and path containment.
- Runtime successor must enumerate exact Godot executable/version/hash, scene and script hashes, argv, process ceiling, timeouts, source inputs, output root, stop-on-first-failure and cleanup. No runtime until separate exact TEST_ONLY approval.

## Drill preparation

- Preserve E4C `ACCEPTED_20_OF_20`, accepted visual consumer and A/V receipts. No accepted E4C batch or A/V media is regenerated.
- Read-only checks: six E6 row references to existing Drill types/variants; exact E4C receipts and nested media hashes; current Drill consumer/binder/source pins; review envelope; phase order `PRE_ROLL/GAME/END_CTA/DONE`; 3-second PRE_ROLL and END_CTA ownership/precedence; family music profile and seed separation; native timebase/frame count.
- Runtime successor must use the existing Drill scene/consumer seam and family binder. No new binder or universal Challenge timeline. Exact process/output/argv policy and one-shot TEST_ONLY approval are required before Godot/media.

## Shared exit criteria

Challenge and Drill each produce a read-only source/receipt reconciliation and an exact runtime readback plan. Any missing hash/path/selector/phase mapping blocks only the affected family and is repaired narrowly. After both are source-closed, obtain separate approvals for the two runtime readback scopes. A runtime readback is not an A/V Smoke18 row until family music, mux, FFprobe/audio QA, negative controls and operator review are also satisfied.
