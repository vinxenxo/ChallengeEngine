# C11-E Engineering Authority V20 — 2026-11-25

## Current authority and phase

The active Windows checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` is the sole execution authority. The operator-provided `ChallengeEngineV01_STATELESS_CHECKOUT_25112026.zip` is a read-only comparison baseline, SHA-256 `0575704d199e3fe4a1ce917e8521fc649c504565b62bf2c72cf4662196757cbc`; never extract it over the checkout.

E6 Smoke18 is active: 18 audiovisual top-level rows (6 Challenge, 6 Loop, 6 Drill), matrix not frozen, `E6_ACCEPTED=0`. E4A/B/C are accepted only in their documented family scopes. E5 is `PASS_CLOSED_TEST_ONLY`. E1 remains PREPARE_ONLY and family adapters remain `NOT_CONNECTED_E1`.

## Immutable production baseline

C11-C 2.19.12 remains the only production video factory until E8 and explicit governance cutover. Frozen manifest: 796,318 bytes, SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. D4.8 V2 SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remains immutable/BLOCKED. No changes to protected C11-C mechanics, generators, core audio, canonical definitions, frozen manifest, or D4.8.

## Operator rules

- `GIT_CHECKS=SKIPPED`; `COMMITS=OPERATOR_MANAGED`; `SOURCE_FILE_PINS=ENFORCED`. Never inspect Git branch, HEAD, status or commit state in runners/installers.
- Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2.
- Before any installer write: verify ZIP/member inventory, all SHA fields are 64 lowercase hex, every preimage and byte count, every ADD_ONLY destination, protected anchors, archive sources and receipt destinations. Validate all postimages and receipt sidecars afterward.
- Every overlay is tested against an isolated copy of the exact baseline before delivery. This simulation does not substitute for the operator's Windows PowerShell 5.1 AST/runtime check.
- Never rerun accepted L4 visual review, LSEQ tests 1–42, or closed E4/E5 gates without a concrete regression. On a failure, preserve logs and partial evidence; never retry consumed one-shot authorization.
- Every overlay includes its own installer, current documentation, master handover, continuation master prompt, first prompt, and next-window start prompt.

## Current Loop checkpoint

L4 frame-zero visual review is accepted 6/6; it is not complete-sequence or A/V acceptance. LSEQ runtime attempt `LSEQFULLTIMEBASEV1_20261124T212607Z_F998EB70`: Godot import PASS, GDScript capture parse FAIL at `CaptureLoopFullSequence.gd:260`, source PNG 0, QImage 0. Its authorization was consumed and must never be reused. LSEQV6 installer stopped before writes because its package-manifest preimage digest was malformed. The V8 repair installer must validate all 9 replacement preimages and 20 ADD_ONLY targets before any write, and run only new tests 43–55 (13 total); tests 1–42 remain accepted/not repeated.

## Roadmap

1. E6 Loop: import + GDScript `--check-only` preflight + six full-timebase direct scene sequences; QImage PNG composition; operator visual review; resolve the two source-closure pending predicates (colorimetry and operator/resampler review) and verify real RGB24 buffers.
2. E6 Challenge: six runtime/editorial readbacks, 18 A/B/C envelope alignment, five fresh A/V groups; CH004 conditional. CH008/009 held (11-second declaration vs 12-second phase sum).
3. E6 Drill: six row readbacks, family-specific phase/END_CTA rules and evidence review.
4. Freeze exact 18-row evidence/seed/profile/duration/timebase/predicate matrix; prepare a separate Smoke18 D4.8 successor and separately approved media authorization; create A/V outputs with family music, FFmpeg mux, FFprobe, sync QA, receipts and human review.
5. E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill; 99 provisional until CH008/009 resolved); E8 full historical C→E regression, independent acceptance, immutable freeze and explicit cutover.

Smoke18 or PNG-only Loop completion does not by itself replace C11-C. D+E cutover also requires E1 family adapters connected, family-specific D consumers/orchestration and audio paths, deterministic seed isolation, production A/V QA/dispatch, E7, E8 and independent governance approval.
