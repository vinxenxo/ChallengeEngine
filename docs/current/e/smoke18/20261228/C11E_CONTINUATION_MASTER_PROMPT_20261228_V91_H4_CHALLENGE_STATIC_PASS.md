# C11-E Continuation Master Prompt V91 — H4 Challenge static PASS / PCM-free readback design

Continue the active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` from the state below. The operator has now run the H4 Challenge live static auditor and supplied the JSON receipt contents and console output.

## Accepted current evidence

**H4 Challenge live static audit:** `PASS_LIVE_CHALLENGE_SOURCE_STATIC_RECONCILIATION`; 19/19 source pins; 8/8 Python AST; 12/12 source assertions; 18/18 semantic assertions. Runner-reported receipt SHA-256: `1e654aa1fa1e0b605543caa6bef9dfce0bafbd021e9333555eb6cbbaea2db2b2`. Project imports/execution/writes/subprocesses: 0/false/0/0. Godot/FFmpeg/FFprobe/audio-or-PCM/mux/media: 0/0/0/false/0/false. The pasted JSON and output are operator-provided; the raw receipt and sidecar were not uploaded for independent byte-level rehash here.

Prior real D9 E1→D9 Loop/Drill PREPARE_ONLY remains accepted (receipt SHA `aa7b23df54311fd241620fb3f5821e130748c10792c86d9236ce05cf00a56c09`). Do not rerun it absent source drift. Preserve accepted LSEQ, WAV, 306 G4 PNG review and Drill composition evidence.

## Challenge interpretation

The live audit closes static source reconciliation only. Existing C11-C Movie Maker `--write-movie` AVI route remains blocked because historical raw AVI contained PCM S16LE 48 kHz stereo despite `-NoSound` / omitted `--audio-output`. Later FFmpeg `-map 0:v:0 -an` only makes the delivery MP4 silent. No replacement PCM-free route is implemented/proven. `source_index=2*k` remains proposal-only/not adopted. CHVIS210 approval false. Challenge stays `PREPARE_ONLY_READY; CAPTURE_BLOCKED`.

The preferred static design candidate is a GDScript viewport readback driver sampling the existing root viewport after `RenderingServer.frame_post_draw`, with no MovieWriter and PNG-only output to an isolated TEST_ONLY root. It is NOT implemented, statically bound or runtime-authorized. Reconcile the actual scene lifecycle, render cadence, selector/seed/envelope and E1 ownership before implementation. Do not reimplement gameplay or create another renderer/process owner.

## Next bounded task

Perform read-only source-flow reconciliation for viewport readback feasibility. Identify the exact post-draw insertion point, deterministic 60 fps frame progression, frame completion signal, viewport identity/dimensions, selector/phase boundaries, and safe ADD_ONLY driver activation without editing protected C11-C source. If the scene requires MovieWriter or deterministic progression cannot be proven, stop and report. Do not invoke Godot or create PNGs.

Keep the Challenge acquisition budget at 3,600 native frames/60 fps (540, 600, 900, 420, 540, 600 per selector). Do not apply 60→30 mapping or `2*k` selection; that requires a separate approval/decision record.

## Other family blockers

Loop: close prep V1.8/executor V1.7 mismatch, bind full sequence, resolve colorimetry/range/primaries/transfer/matrix/chroma/resampler, and bind sink argv/process bounds. Preserve accepted LSEQ and prior 13 synthetic sink tests. Drill: specify dedicated silent visual writer; do not use mixed E4C A/V execution or Media Foundation. Shared: exact argv/process/timeouts/log allowlists and exact-SHA 18-row D9 one-shot remain unbound.

## Operating constraints

Active checkout only; ZIPs are evidence/overlay. No Git/HEAD/status/branch. Do not edit `CONTINUE.md`. PowerShell 5.1 AST before runner execution. ADD_ONLY, SHA pins, receipts, idempotent apply, path budget ≤220. No C++, GDExtension, Godot, FFmpeg, FFprobe, QImage pixel reads/writes, capture, audio, PCM, mux, D9 dispatch, G4 repeat, G5 or release without separate explicit hash-bound authorization. E1 remains sole process/lifecycle owner. Preserve C11-C freeze, D4.8 V2, H2 V1, E1 contracts and Matrix V5.

**Gates:** H4 `OPEN`; D9 media `0/18`; final video review `0/18`; G5 `NOT_AUTHORIZED`; E6 `0/18`; release authority `NONE`.
