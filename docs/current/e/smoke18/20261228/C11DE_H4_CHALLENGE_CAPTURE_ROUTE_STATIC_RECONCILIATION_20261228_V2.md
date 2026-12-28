# C11DE H4 Challenge capture route — live static source reconciliation V2

**Date:** 2026-12-28  
**Classification:** `LIVE_STATIC_SOURCE_RECONCILIATION_PASS; CAPTURE_BLOCKED; NO_RUNTIME_OR_MEDIA`  
**Active checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Reference snapshot:** `ChallengeEngineV01_STATELESS_AI_WORK_20261223_121114_506_b6aea467.zip`  
**Reference SHA-256:** `e90db9a72e655711c0902a35888e8c1fc5e84dfcb41921c53744ab61974fb0fc`

## 1. Decision

The active-checkout H4 Challenge source-only audit has now been run and returned:

`PASS_LIVE_CHALLENGE_SOURCE_STATIC_RECONCILIATION`

The operator supplied the complete JSON receipt text and the matching PowerShell runner output. The run reports 19/19 source pins, 8/8 Python AST checks, 12/12 source assertions and 18/18 semantic assertions. This closes the scoped live static identity/AST/contract reconciliation for the allowlisted Challenge sources.

**It does not close Challenge capture readiness.** The same receipt explicitly records the historical Movie Maker AVI PCM leak, no replacement capture route implemented or proven, the 60→30 mapping not adopted, no process argv/count/timeout binding, and execution authorization false. Challenge remains `PREPARE_ONLY_READY; CAPTURE_BLOCKED`.

## 2. Live receipt identity and counts

Receipt path reported by the operator:

`C:\Users\vinxe\Downloads\C11DE_H4_CHALLENGE_ROUTE_LIVE_STATIC_AUDIT_V1\C11DE_H4_CHALLENGE_ROUTE_LIVE_STATIC_AUDIT_RECEIPT_V1.json`

Receipt `created_utc`: `2026-12-28T21:31:12.373744+00:00`  
Receipt SHA-256 printed by the runner: `1e654aa1fa1e0b605543caa6bef9dfce0bafbd021e9333555eb6cbbaea2db2b2`

| Check | Live result |
|---|---:|
| Fixed source pins | 19/19 |
| Python AST | 8/8 |
| Source assertions | 12/12 |
| Semantic assertions | 18/18 |
| Project imports / project execution | 0 / false |
| Project writes / subprocess attempts | 0 / 0 |
| Godot / FFmpeg / FFprobe | 0 / 0 / 0 |
| Audio or PCM read/created / mux / media | false / 0 / false |
| Release authority | `NONE` |

The receipt JSON lists matching expected/actual bytes and SHA-256 for all 19 source pins. It explicitly reaffirms the protected C11-C freeze, D4.8 V2 and Matrix V5 identities. The Matrix V5 canonical identity remains `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`.

**Evidence handling qualification:** the operator pasted the full JSON and repeated the runner output, including its computed receipt SHA-256. The separate `.sha256` sidecar and raw JSON file have not been uploaded in this evidence exchange, so this document records the operator-reported hash and receipt contents; it does not claim independent byte-for-byte rehashing of the Windows files by this environment.

## 3. What the 12 source assertions establish

The live receipt affirms the source-level markers for:

- C11-C Movie Maker AVI capture;
- `-NoSound` omitting the explicit `--audio-output` path;
- later silent MP4 mapping with `-map 0:v:0 -an`;
- FFprobe source inspection selecting only `v:0`;
- H1/R4.3 envelope and `-NoSound` requirements;
- embedded even-frame FFmpeg filter and recorded `2*k` mapping;
- required runtime authorization;
- the GDScript audio pipeline hook and CLI output-path requirement;
- no direct MovieWriter call in the inspected GDScript capture path.

The 18 semantic assertions confirm CHVIS212 is an 18-row, 6+6+6 PREPARE_ONLY plan with 10,170 output frames, 18 envelopes and six definitions; Challenge capture remains blocked; the 2*k timebase is not adopted; all runtime counters remain zero; CHVIS210 remains draft/unapproved; protected D4.8 and Matrix V5 identities remain unchanged; historical Movie Maker PCM is acknowledged; and a replacement route is missing.

## 4. Capture boundary finding — unchanged

The source route uses Godot Movie Maker `--write-movie` to create an AVI. `-NoSound` omits the explicit `--audio-output` argument, but that is not proof that the raw AVI contains zero audio streams. The historical E4A.6 raw AVI contained PCM S16LE, 48 kHz stereo even though audio export was disabled and `--audio-output` was omitted.

The later FFmpeg path maps video only and uses `-an`. That can produce a silent delivery MP4 from an input AVI that already contains PCM. It does not erase the fact that the raw source boundary created a PCM stream. The inspected FFprobe source query selects only `v:0`; it is not a complete zero-audio-stream assertion.

**Disposition:** do not reuse or generalize the historical Movie Maker route under the CHVIS210 no-PCM scope. A later silent MP4 is not evidence of PCM-free acquisition.

## 5. R4.3 and timebase status

H1 R4.3 remains a six-selector PrepareOnly derivative. It prepares descriptors/envelopes and launcher metadata; it does not provide a new raw capture backend and it has not captured media. The receipt confirms `source_index = 2 * output_index` remains `PROPOSAL_ONLY_NOT_ADOPTED`, and no filter is emitted as an adopted policy.

Do not promote the even-index rule based solely on arithmetic or the CH004 precedent. A separate six-selector timebase decision must reconcile phase boundaries and timing before any 60→30 conversion policy is adopted.

## 6. Next technical candidate

The separate `C11DE_H4_CHALLENGE_PCM_FREE_FRAME_READBACK_DESIGN_20261228_V2.md` records viewport image readback as the preferred static design candidate: run the existing scene without MovieWriter, wait for `RenderingServer.frame_post_draw`, read the rendered viewport image, and persist only PNG frames to an isolated TEST_ONLY directory. This avoids MovieWriter's explicit audio-mix/capture path, but it is not yet implemented, statically bound to the live lifecycle, runtime-tested or accepted.

No new renderer, mechanics implementation, dispatcher, process owner, C++/GDExtension, MovieWriter, FFmpeg or FFprobe is proposed for this candidate. E1 remains the sole lifecycle/process owner.

## 7. Required next gates

1. Reconcile the candidate driver against the live `Main.tscn`, `GeneradorMaestro.gd`, E1 intent and D-only composition lifecycle using read-only source evidence. Do not edit protected sources.
2. Define exact frame acquisition cadence, post-draw ordering, monotonic frame indexing, 540×960 source image dimensions, format/stride, per-selector frame counts, timestamps and failure behavior.
3. Keep all 3,600 native Challenge frames at 60 fps in the acquisition design. Do not apply 60→30 sampling until a separate policy is adopted.
4. Specify an isolated output root, no-overwrite rule, output allowlist, frame ledger and receipt. No output may be written inside the checkout.
5. Keep any Godot pixel-capture proof behind a separate hash-bound runtime authorization. Static audit PASS is not that authorization.
6. Close Loop executor/version + colorimetry/resampler gaps and Drill silent-writer gaps before H4 family matrix can authorize a global one-shot.

## 8. Global gates and invariants

Matrix V5 remains the 18-row Smoke18 identity (6 Challenge + 6 Loop + 6 Drill). C11-C freeze, D4.8 V2, H2 V1, E1 base contracts and accepted visual/WAV/LSEQ evidence remain preserved. One E1 lifecycle/process owner; no second factory, renderer, dispatcher or process owner. No Git checks. Do not edit `CONTINUE.md`.

D9 media remains `0/18`; final-video review remains `0/18`; G5 remains `NOT_AUTHORIZED`; E6 remains `0/18`; release authority remains `NONE`.

**No runtime, capture, QImage pixel processing, Godot, FFmpeg, FFprobe, audio, PCM, mux, D9 dispatch, G4, G5, production, promotion or release is authorized by this static PASS.**
