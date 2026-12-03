# Challenge editorial field reconciliation — V5 — 2026-12-02

## D1 mapping and layout remain unchanged

D1.1 still contains nine rows and preserves UNKNOWN native timing/geometry. D1.7 still contains nine unique declarative mappings; selected six use the inherited `instagram_reels_v1` logical 540×960 layout, 720×1280 delivery relation, with unknown timing, copy, typography, safe areas, CTA geometry and asset-fit. D1.5 remains the 540×960 Header/Body/Footer topology only. No value is inferred or normalized.

## V1.7.1 helper failure is not source drift

The `SOURCE_BYTES_MISMATCH` was caused by reversed tuple-to-function positional arguments. Source records are `(path, byte_count, sha256)`, while `verify_file` accepts `(root, path, sha256, byte_count)`. V1.7.1 passed byte count as SHA and SHA as byte count in three source-check locations. D1.1's displayed 2260 bytes was consistent with the snapshot; the SHA string was merely being interpreted as expected size. Do not edit the source document or update its pin.

## V1.7.2 route verification

A canonical adapter corrects the order for both the eight D1/renderer route pins and eight execution-source pins, including the post-write rehash. The 16-pin snapshot cross-check is independent corroboration only; the new helper still has to rehash the active checkout at runtime. Regression coverage explicitly asserts correct order and fail-closed drift checks.

## D9.9 semantics and gate

`title`, `subtitle`, `call_to_action`, `player_name` and `challenge_label` remain separate universal editorial fields. They are not aliases for phase windows `hook`, `reveal` or `cta`. Player/challenge identity fields remain not-drawn until geometry is approved; language remains metadata-only. The current consumer and E4A pixel runner remain CH004-only. D renderer visual payload consumption remains 0/14 and approved Challenge universal-field windows remain 0/5.

No geometry, typography, safe-area, field window or runtime decision is made by this reconciliation.


## V1.7.2 / V1.7.3 output-root incident

V1.7.2's route-source evidence and static analysis completed, but its helper output declaration remained on the V1 folder despite the V2 marker and runner contract. The read-only recovery audit reconciled the existing evidence; no source mappings or source pins changed. V1.7.3 changes only the new helper's output-root contract to V2 and re-tests the marker/root binding. This is not a D1 editorial or layout change.


## V1.7.3 installer preflight collision / V1.7.4 packaging disposition

V1.7.3 direct installer Verify stopped before Apply on one `ADD_ONLY` collision at the existing pixel-layout V2 document path. The destination scan rehashed 19/19 archive members and 24/24 protected pins, and found 17 absent destinations plus that one conflict. The active V2 file was 3,583 bytes / SHA `7a0ea16c9e2e266bfee8ee6159a670a5794f8e45b6331f355450b8043ec0982d`; the new design payload was 8,321 bytes / SHA `07fb69074c876103acbd4a64e3fb374d41048f21fb05cdb457a58b947f60f0a0`. V1.7.4 does not modify any D1 source or pin; it preserves the V2 document and adds the payload at a V3 filename. The route and geometry findings remain unchanged and no runtime authority is granted.


## V1.8.0 assertion semantics (2026-12-03)

The field contract is evaluated per bound E6 envelope and source frame; fixture values are not copied into a replacement policy. `title` and `subtitle` are HEADER/HOOK fields; `call_to_action` is FOOTER/CTA; all intervals are half-open. Empty strings and zero-width windows remain suppressed exactly as declared—there is no GAME or REVEAL fallback. `player_name` and `challenge_label` remain blocked/not drawn until geometry is proven; `language` remains metadata-only.

The static helper now cross-checks each of the 117 sample states against phase ranges, field ranges, the exact visible-field set, reserved header/footer backgrounds and native CTA ownership. A runtime summary must later measure the owner counters; the static fixture assertion is not a proof of runtime ownership.

E6 fixture text must be read from the exact envelopes. This document deliberately does not hardcode row text or treat the family fixture's candidate copy as already consumed output. Human visual/copy acceptance remains pending actual D-consumed pixels.
