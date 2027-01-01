# D-only Smoke18 integration target — V6 Gate A successor

## Confirmed seam

The D9.10 V1 builder returns an object whose schema is `C11E-SMOKE18-D9.10-D-ONLY-COMPOSITION-BINDING-V1` and status is `PREPARATION_ONLY_D_ONLY_COMPOSITION_BINDING_NOT_RENDERER_INPUT`. The QImage compositor's `validate_binding_request` checks those same values and then verifies the self-hash, Matrix V5 identity, row/timebase, editorial provenance, native family source branch and hard no-execution boundary. Therefore D9.10 is already a semantic request producer for the pixel compositor; it is not a renderer-native input or dispatcher.

## Existing compositor limitation

V3's policy pin refers to a different December V6 JSON and its G4 authorization requires one all-18-scenarios authorization. That is incompatible with the approved 31-Dec V6 Gate A base, which keeps separate family qualification and a family-scoped one-shot execution authorization. V4 is the ADD_ONLY successor. It does not edit V3.

## V4 safety conditions

- Verifies the approved V6 JSON, its adjacent sidecar, the Gate A record and its sidecar, the review Markdown, the governing D4.8 V2 policy and C11-C freeze manifest.
- Retains QImage SmoothTransformation, the Loop 720x1280 canvas and 504x896 viewport at (108,192), and the D9.10 request identity checks.
- Requires a future Gate C authorization per scenario and family; the Gate A approval record is not an execution credential.
- Requires an explicit evidence-backed Loop colorimetry resolution. `UNDECLARED` is never silently treated as sRGB or BT.709.
- QImage composition remains in-memory only. The module does not write output files or create processes.

## E1-owned stream sink

`c11e_smoke18_silent_rgb24_frame_sink_v1.py` accepts a stream object provided by E1, not a path or process command. It validates tightly packed RGB24 payload length, contiguous frame indexes, exact frame cardinality, partial writes and aggregate hashes. It never spawns/terminates a process or closes the supplied stream.

This closes the low-level frame-pipe adapter only. It does **not** implement an MP4 encoder or integrate the stream into E1/GUI/CLI. E1 must remain the only lifecycle owner and must later supply an authorized FFmpeg stdin stream, exact allowlisted argv/path/hash/timeout and external output path. No E4C A/V wrapper or audio/PCM/mux route is allowed.

## Remaining blockers

1. Loop colorimetry must be explicitly resolved from actual source evidence.
2. E4C visual consumer authority must be adjudicated; source bundle calls it discovery-only/unapproved.
3. The E1 batch/service integration must be coordinated with the active GUI/CLI facades and launcher; these files were not in the source export bundle.
4. A dedicated silent MP4 writer must be built and qualified at the E1 boundary.
5. Gate B full static qualification and Gate C one-shot authorization remain separate.
