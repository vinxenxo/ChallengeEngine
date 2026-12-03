# Challenge editorial field reconciliation — V3 — 2026-12-02

## D1 mapping and layout remain unchanged

D1.1 still contains nine rows and preserves UNKNOWN native timing/geometry. D1.7 still contains nine unique declarative mappings; selected six use the inherited `instagram_reels_v1` logical 540×960 layout, 720×1280 delivery relation, with unknown timing, copy, typography, safe areas, CTA geometry and asset-fit. D1.5 remains the 540×960 Header/Body/Footer topology only. No value is inferred or normalized.

## V1.7.1 helper failure is not source drift

The `SOURCE_BYTES_MISMATCH` was caused by reversed tuple-to-function positional arguments. Source records are `(path, byte_count, sha256)`, while `verify_file` accepts `(root, path, sha256, byte_count)`. V1.7.1 passed byte count as SHA and SHA as byte count in three source-check locations. D1.1's displayed 2260 bytes was consistent with the snapshot; the SHA string was merely being interpreted as expected size. Do not edit the source document or update its pin.

## V1.7.2 route verification

A canonical adapter corrects the order for both the eight D1/renderer route pins and eight execution-source pins, including the post-write rehash. The 16-pin snapshot cross-check is independent corroboration only; the new helper still has to rehash the active checkout at runtime. Regression coverage explicitly asserts correct order and fail-closed drift checks.

## D9.9 semantics and gate

`title`, `subtitle`, `call_to_action`, `player_name` and `challenge_label` remain separate universal editorial fields. They are not aliases for phase windows `hook`, `reveal` or `cta`. Player/challenge identity fields remain not-drawn until geometry is approved; language remains metadata-only. The current consumer and E4A pixel runner remain CH004-only. D renderer visual payload consumption remains 0/14 and approved Challenge universal-field windows remain 0/5.

No geometry, typography, safe-area, field window or runtime decision is made by this reconciliation.
