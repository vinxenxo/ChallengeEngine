# C11-E Smoke18 — D4.8 successor policy V6 (review draft)

**Status:** `DRAFT_FOR_OPERATOR_REVIEW_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED`  
**Date:** 31 December 2026  
**Revision:** V6 — replaces the obsolete V5 proposal as the current review draft only.  
**Original D4.8 V2:** immutable; no edit, replacement, or in-place migration is permitted.

## 1. Purpose and decision structure

V6 defines a bounded Smoke18 governance proposal around the exact Matrix V5 identity. It does **not** grant permission to execute any media/runtime operation.

Three independent decisions are required and must never be collapsed:

| Gate | Decision | Effect |
|---|---|---|
| A. Smoke18 policy exception | Approve this exact V6 policy hash for the exact 18-row Smoke18 scope | Establishes a narrow policy basis only; no test or runtime execution |
| B. `TEST_ONLY` qualification | Run and pass a separately specified static qualification, producing a hash-bound receipt | Proves declared source/contracts/governance; no capture, rendering, encoding or media writes |
| C. Execution authorization | Separately approve a one-shot, exact-hash execution manifest after A and B | Only this may authorize the specific listed processes and side effects |

A PASS at A cannot imply B. A PASS at B cannot imply C. The Challenge R4.3 PREPARE_ONLY PASS is input evidence for preparation only and cannot satisfy C.

## 2. Immutable baseline and exact scope

- C11-C frozen manifest SHA-256: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 R1V V2 path: `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json`.
- D4.8 R1V V2 SHA-256: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cd59301c8f3208239c07` (protected; unchanged).
- Matrix V5 SHA-256: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`.
- Matrix V5 row-root SHA-256: `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`.
- Scope: exactly 18 top-level rows: 6 Challenge, 6 Visual Loop, 6 Visual Drill. The three Challenge A/B/C variants remain nested under each of the six Challenge rows.
- Purpose: `TEST_ONLY`; visual gate: `G4_VISUAL_ONLY`.
- Excluded: Matrix99, any other matrix, production promotion, release, G5, and any amendment to global D9.11.

**Important:** Matrix identity in historical documents is not proof of the current checkout's live pin. Qualification must verify the active file and row root.

## 3. Architecture — one C factory plus D+E

The production architecture remains the existing C11-C factory extended additively by D+E. E1 is the sole lifecycle/process owner. Challenge, Loop and Drill keep distinct family adapters and contracts.

Prohibited: a second factory/Producer/renderer/dispatcher/process owner; a standalone D+E factory; C++, GDExtension, MSVC/SCons/godot-cpp, native MovieWriter, Media Foundation Source Reader, and Qt Multimedia decoding.

### Challenge

The new Challenge R4.3 PREPARE_ONLY receipt is:

- Status: `PASS_E1_R43_CHALLENGE_BATCH_PREPARE_ONLY`
- SHA-256: `658382a8f54da0ae8f4ecf162d35e318f0edd412aec73a35f77ec2d0eb3f93ad`
- Prepared: 6/6 selectors, 72/72 payloads, 3,600 source frames at 60 FPS.

It proves preparation only. It does not authorize Godot, capture, pixel output, encoding, FFmpeg/FFprobe, or any media creation. The 60→30 delivery mapping remains `NOT_ADOPTED`.

### Visual Loop

The proposed visual contract remains six rows and 3,990 source frames (133 s), 720×1280 canvas, native viewport 504×896 at (108,192), and `QImage_SmoothTransformation`. Canonical input is LSEQ `source_frames` only; no historical MP4 or `composited_frames` fallback.

Blocking items remain: reconcile preparation V1.8 with the full-timebase executor V1.7/V1 lineage; close source colorimetry; complete full-sequence visual/resampler review. Do not infer color normalization.

### Visual Drill

Six rows and 4,380 in-memory QImage compositions remain the visual source contract. A dedicated silent visual-only sink must be qualified at the existing C+D+E/E1 ownership boundary. The E4C A/V execution engine is prohibited for D9 visual-only work. Media Foundation is removed from the design, not an optional fallback.

## 4. Gate A — Smoke18 policy exception

The proposed exception is limited to the exact Matrix V5 SHA and row-root above, exactly 18 top-level rows, and `TEST_ONLY / G4_VISUAL_ONLY`.

Approval of this policy:
- does not authorize a qualification runner;
- does not authorize Godot, FFmpeg, FFprobe, Media Foundation, capture, QImage materialization, rendering, encoding or media writes;
- does not authorize audio, PCM, mux, dispatch, BatchId, G5, release or production;
- does not waive family-specific blockers or global D9.11 policy.

## 5. Gate B — separate TEST_ONLY qualification

Qualification is a static/read-only gate. It may verify file hashes, JSON/schema, source pins, receipts/sidecars, PowerShell 5.1 AST, Python AST/compile, source/call graphs, ownership boundaries, and negative governance assertions.

A synthetic in-memory test may be included only if separately enumerated and statically proven not to launch external processes or create media. Qualification must not invoke E1 runtime, GUI/CLI dispatch, Godot, FFmpeg, FFprobe, Media Foundation or another decoder; it must not write project files, allocate BatchId or create media.

Required terminal status: `PASS_TEST_ONLY_STATIC_QUALIFICATION`.

The qualification receipt must state `PROJECT_WRITES=0`, `PROCESS_ATTEMPTS=0`, `GODOT=0`, `FFMPEG=0`, `FFPROBE=0`, `MEDIA_FOUNDATION=0`, `MEDIA=FALSE`, `AUDIO=FALSE`, `PCM=FALSE`, `MUX=FALSE`, `DISPATCH=0`, `BATCH_ID=0`, `RELEASE_AUTHORITY=NONE`.

A qualification PASS is not execution permission.

## 6. Gate C — independent one-shot execution authorization

No execution authorization currently exists. A future authorization must be a separate artifact and a separate explicit operator decision. It must bind:
1. exact approved V6 policy SHA-256;
2. qualification receipt and sidecar SHA-256;
3. Matrix V5 file and row-root identities;
4. every executable path, version and SHA-256;
5. exact per-family process counts and argument vectors;
6. exact input/output allowlists and expected cardinalities;
7. the sole process owner (E1), concurrency, timeout and stop-first-failure rules;
8. no-retry and partial-evidence preservation semantics;
9. allowed/forbidden side effects, fresh one-shot ID, expiry and consumption rules.

Blank fields, candidate values, prior approvals or PREPARE_ONLY receipts cannot be interpreted as consent. If any family is not ready, that family is excluded and the manifest remains unarmed. No blanket “all families” authorization is implied.

## 7. Absolute prohibitions and stop rules

Stop and preserve evidence on any protected-pin mismatch, matrix mismatch, missing evidence, unresolved family contract, second process owner, prohibited technology, process attempt, project write, media/audio/PCM/mux side effect, or ambiguity in authority.

No automatic repair, pin substitution, retry, fallback decoder, output overwrite, or release promotion.

## 8. Current state

- V6 policy: draft, not approved.
- TEST_ONLY qualification: not run, not passed.
- Execution authorization: not issued.
- Challenge R4.3: PREPARE_ONLY PASS only.
- Loop: blocked on prep/executor compatibility, colorimetry and full-sequence review.
- Drill: blocked on dedicated silent visual sink qualification; Media Foundation excluded.
- G5: `NOT_AUTHORIZED`.
- E6: `0/18`.
- Release authority: `NONE`.

## 9. Required review decisions

Before V6 can be approved, the operator must review the exact V6 JSON and Markdown, confirm the Matrix V5 live identity, confirm that the removed Media Foundation route is not reintroduced, and accept the three-gate separation. This review does not itself authorize TEST_ONLY qualification or execution.
