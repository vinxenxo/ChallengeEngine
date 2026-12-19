# CHVIS211 — D9 PREPARE_ONLY execution adapter (19-12-2026)

## Active state

CHVIS210 was installed and validated on the active Windows checkout: PowerShell 5.1 AST PASS; 11/11 installed; idempotent 11/11; 17/17 static tests; 3/3 protected pins. Its preflight remained `PASS_POLICY_CANDIDATE_ONLY_NOT_AUTHORIZED`.

CHVIS211 adds a no-launch, PREPARE_ONLY adapter that validates the CHVIS209 plan, CHVIS210 policy/gap register, protected C11-C/D4.8/D9.10/compositor pins, Matrix V5 and the current Challenge V4 reconciliation. It rehashes the six Challenge definitions and all 18 current editorial envelope files and sidecars. It does not rerun G2, G4 or the accepted 306-PNG review package.

## Newly confirmed hard blocker: PCM leak in the historical Challenge Movie Maker route

The 2026-11-05 C11-E authority record documents that the E4A.6 Movie Maker AVI unexpectedly contains a PCM S16LE 48 kHz stereo stream even though audio export is disabled. The stream was measured as silent and discarded only in later review-video postprocessing. That does **not** make the raw capture PCM-free. CHVIS210 expressly forbids PCM creation/read/processing, so the historical Movie Maker command is **not admissible** as the new Challenge capture route. CHVIS211 emits no Godot argv and requires a distinct capture mechanism that proves zero audio/PCM streams at the raw source boundary.

## What the adapter does

- `ValidateOnly`: read-only source/policy/hash/path checks; zero writes.
- `PrepareOnly`: writes only a deterministic JSON manifest, receipt and SHA-256 sidecars below `artifacts/tests/c11e/e6_d9_execution_adapter_prepare_only/CHVIS211_20261219_V1/`.
- It emits six Challenge logical groups with three nested A/B/C binding records each, six Loop rows and six Drill rows; one visual per top-level row remains shared by A/B/C.
- It verifies the current Challenge definition hashes and all 18 V4 envelope + sidecar identities on the active checkout.
- It checks the candidate `source_index=2*output_index` arithmetic and six phase tables, but marks this rule `PROPOSAL_ONLY_NOT_ADOPTED`. No FFmpeg filter or command is generated.
- It preserves Loop `LSEQ_DIRECT_CAPTURE`/`source_frames`, `colorimetry=UNDECLARED`, and Drill video-only E4C source policy. It does not read or modify WAVs.
- Exact Godot/FFmpeg/FFprobe argv, invocation counts, timeouts, concurrency, log allowlist and stop-on-first-failure executable manifest remain null/unbound. The adapter has no process-launch API.

## What remains blocked

1. A PCM-free Challenge full-frame capture route must be implemented and proven, including no-audio raw source validation and project-write allowlist.
2. The six-selector 60→30 mapping must be explicitly adopted/rejected; arithmetic tests do not constitute authority.
3. Loop/Drill decode/encode argv and FFprobe QA argv/process counts must be pinned without guessing; Loop colorimetry remains undeclared.
4. The E6 visual-only exception must receive explicit governance approval. D4.8 V2 stays byte-identical and not superseded.
5. A separate exact SHA-bound D9 one-shot must be created/approved only after all technical and governance gates close.
6. Human review remains `PENDING_0/18`; preserve the 306 existing PNG files and do not regenerate or repeat G4.

No Godot, FFmpeg, FFprobe, D3, audio, PCM, mux, G5, dispatch or production renderer was invoked. `release_authority=NONE`.
