# C11DE H4 Challenge capture route — static source reconciliation V1

**Date:** 2026-12-28  
**Classification:** `READ_ONLY_SOURCE_CLOSURE; NO_RUNTIME_OR_MEDIA`  
**Reference:** `ChallengeEngineV01_STATELESS_AI_WORK_20261223_121114_506_b6aea467.zip`  
**Reference ZIP SHA-256:** `e90db9a72e655711c0902a35888e8c1fc5e84dfcb41921c53744ab61974fb0fc`  
**Active checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

## 1. Decision summary

The Challenge route is **not ready for H4 execution binding**. The C11-C Challenge launcher writes its source through Godot Movie Maker (`--write-movie`) to an AVI. Its `-NoSound` switch suppresses the explicit `--audio-output=<pcm>` argument and the later FFmpeg delivery path uses `-map 0:v:0 -an`, but this is not proof that the raw Movie Maker AVI has zero audio streams. The historical E4A.6 source AVI actually contained PCM S16LE, 48 kHz stereo while audio output was disabled. CHVIS212 consequently blocks that source route under the CHVIS210 no-PCM candidate policy.

The R4.3 PrepareOnly generator derives a temporary C-launcher script and carries an explicit `-NoSound` requirement, an editorial-envelope argument, a silent MP4 mapping and zero-audio final-output assertion. It does **not** implement a new raw capture backend: the underlying source remains the existing Movie Maker AVI route. R4.3 has not captured media. Its `source_index = 2 * output_index` mapping and even-frame filter remain candidate data because CHVIS210 has not adopted the mapping.

This review closes a source-level ambiguity; it does not solve the PCM-free route. Do not use the historical E4A.6 AVI or generalize its postprocess to Smoke18.

## 2. Source inventory (reference snapshot identities)

| Source | Bytes | SHA-256 | Static role |
|---|---:|---|---|
| `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1` | 18,191 | `c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5` | Existing C11-C Movie Maker capture/delivery wrapper |
| `Main.tscn` | 1,086 | `5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7` | Scene root binds `GeneradorMaestro.gd` |
| `GeneradorMaestro.gd` | 39,767 | `d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82` | D-only Challenge composition and phase loop in the reference snapshot |
| `tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py` | 34,918 | `2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c` | H1 base prepare/builder and derived C launcher |
| `tools/c11d/e6/c11de_challenge_c_factory_h1_v2_r4_3_prepare_only.py` | 47,367 | `da5ec39cc1b3e9c6e493fe327d79431a9db4a45b42684305a7a5f2f1a97dd20c` | Six-selector R4.3 metadata/launcher derivative preparation |
| `tools/c11d/e6/c11de_family_dispatcher_h2_v1.py` | 15,878 | `36f7b866a079ada7753b0d6c865d99796b05e95bdcd21623e442dab84a63b597` | Immutable H2 route declaration |
| `c11c-suite/c11c-producer/c11e_production_service.py` | 89,605 | `9a104d03e8d1fc62240430f080d73815330bee0d7bc001d367cc1879c2f6cfa7` | Installed E1 V2 service pin (postimage) |
| `tools/c11d/e6/c11de_e1_family_adapter_binding_v1.py` | 19,516 | `fe533734fc118efbbcaec18a2c26578ab66a2683c2de5521efb904a273c0b37f` | Installed family binding helper pin |
| `tools/c11d/e6/c11e_smoke18_d9_execution_adapter_chvis212_v1.py` | 25,131 | `0432d92ca2643f6d5a2a915970c917ce5f65c10928ee69e3eeffddff45cee5c4` | CHVIS212 manifest builder; no external process API |
| CHVIS212 execution contract | 11,288 | `6178b664c285b8bd822e8e5765573abb99b296b6521b197b29170c0c61ddba92` | Family-specific frame/output/gating contract |
| CHVIS210 policy candidate | 19,556 | `21b7bf7c619454f13db092475b4f79ce7bbd57382f8d1c9986e9e1f9a22e051b` | E6-scoped visual-only policy draft |
| CHVIS212 execution manifest | 67,452 | `c6c5bb5c5201a93ca7c24873e986996064629d49762b849c80fe3f41e3defd91` | 18-row PREPARE_ONLY manifest |
| CHVIS212 receipt | 855 | `9341ea361fa0faa9e2acfb48ca97fc724f466ed8a70154aa09b319c6a734f49e` | Records execution blocked, media false |
| Challenge capture route auditor | 35,213 | `288fdf5b9bc579e766d6a57e07ee2199c6eaea9054ab8b355f9a38db3fab978d` | Read-only route-audit implementation |
| Challenge visual capture PrepareOnly builder | 52,669 | `a4d9d18828f6db2f7f879ac75f2d705f5efabf5d80917b8b472bca1b06888847` | Descriptor and authorization-request preparation |

These are exact reference-snapshot source identities except the two E1B1 postimages, which are pinned to the installed V2 package. They are **not** a new live Windows rehash. The companion audit runner rechecks all 19 allowlisted paths against the active checkout before a subsequent implementation step.

## 3. Actual call / artifact chain

1. E1 `prepare_c11e_production_intent` resolves the Challenge request and creates a sealed `PREPARED_E1_NOT_DISPATCHED` intent.
2. H1 base `prepare()` validates the E1 intent, Challenge selector, REVIEW mode, `audio_enabled=false`, `REVIEW_720`, seed domains and 60 fps/even-frame envelope. It builds a D editorial envelope, derives a temporary C launcher from the C11-C wrapper and creates a runtime-authorization template marked `NOT_APPROVED`.
3. R4.3 PrepareOnly expands the approved six selector set, reuses accepted H3 prepare receipts where applicable, prepares missing CH004 metadata in memory, verifies 48 even phase boundaries, and derives temporary launcher postimages from the pinned R4.2 launcher. It writes PREPARE_ONLY metadata/payloads only when its own prepare operation is invoked; no Godot process or media is part of the R4.3 builder.
4. The derived C launcher, if ever separately authorized, still uses the C11-C Challenge runner and Godot Movie Maker `--write-movie` path. The current H1/R4.3 derivative adds the D envelope and hard `-NoSound` assertion, then later maps the AVI's video stream only for silent MP4 delivery.
5. CHVIS212 builds the global 18-row execution manifest without launching a process. It leaves Godot/FFmpeg/FFprobe argv, process counts and timeouts unbound and sets execution authorization false.

## 4. The Movie Maker / PCM distinction

The static source text establishes two different boundaries:

- **Raw capture boundary:** Godot Movie Maker is directed to create an AVI. The C11-C `-NoSound` branch merely omits `--audio-output=<pcm>`; it does not replace Movie Maker or provide a zero-audio proof for the AVI container.
- **Post-capture delivery boundary:** the later FFmpeg path explicitly maps `0:v:0` and uses `-an`, so it can produce a silent MP4 from an input AVI that contains PCM. This only proves the delivered MP4 is silent; it does not prove that the raw capture never created a PCM stream.

The C11-C source probe function uses `-select_streams v:0` and checks video width, height, FPS and frame count. It does not assert that the raw AVI has no audio streams. The historical E4A.6 AVI's observed PCM is therefore a real counterexample, not merely a missing static assertion.

`GeneradorMaestro.gd` also contains the existing C7 audio export hook. It calls `_process_audio_export_pipeline()` before the frame loop. That function reads `runtime_context.canonical_v2.audio`; when a valid audio profile is present it requires `--audio-output` and calls `AudioExportBridge`. An `audio_enabled=false` E1 envelope and `-NoSound` launcher control this route, but the separate Movie Maker container behavior still has to be resolved at the raw source boundary.

## 5. R4.3 timebase candidate is not an adopted policy

R4.3 checks that the six selector phase ranges are contiguous, even-boundary aligned and collectively match the declared source frame count. It records `source_index=2*output_index` and derives an even-frame selection filter in a temporary launcher candidate. CHVIS212 explicitly records `timebase_policy.status=PROPOSAL_ONLY_NOT_ADOPTED` and `no_filter_emitted=true`; CHVIS210 still requires an explicit decision before a one-shot manifest. The CH004 historical boundary-pair precedent is not automatic authority for all six selectors.

## 6. H4 readiness consequence

Challenge remains `PREPARE_ONLY_READY / CAPTURE_BLOCKED`:

- H1 R4.3: six selector descriptors prepared; no capture.
- E1 Challenge dynamic intent validation: previously accepted; no D9 Challenge media route call has been exercised by the 12/28 Loop/Drill pass.
- PCM-free source route: not implemented/proven.
- 60→30 mapping: proposal only, not adopted.
- exact Godot argv/process count/timeout: unbound.
- exact FFmpeg/FFprobe argv/process count/timeout: unbound.
- CHVIS210 policy: draft, approval false.
- exact-SHA D9 one-shot: absent.

**Do not reuse or generalize the historical E4A.6 Movie Maker AVI route under the CHVIS210 no-PCM scope.** Do not treat final `-an` or a silent MP4 as proof of a PCM-free source capture.

## 7. Recommended next engineering increment

1. Run the companion active-checkout source audit and preserve its external receipt. Stop on any source pin drift; never refresh expected pins from observations.
2. Design a genuinely different PCM-free Challenge source acquisition path. It must specify when the rendered frame is sampled, how deterministic source frame cadence is guaranteed, how the exact D-composited 540×960 viewport is read, and how raw video bytes reach the existing silent sink without an audio-capable Movie Writer. No new renderer/process owner and no C++.
3. In a separate proposal, decide the 60→30 frame-selection policy for all six selectors. The even-index candidate may be evaluated against all phase boundaries, but remains unadopted until an explicit decision record exists.
4. Only after the PCM-free design is statically reviewed should a separately authorized synthetic/no-media or bounded pixel-capture proof be specified. This report authorizes no Godot, FFmpeg, FFprobe, QImage, capture, audio, mux or media execution.

## 8. Global Smoke18 state remains unchanged

Matrix V5 remains the 18-row identity (6+6+6). D9 Loop/Drill real PREPARE_ONLY was accepted on 2026-12-28 (4 calls, 2 parity pairs, 123 live source pins before/after). That result does not close Challenge capture, Loop colorimetry/full-sequence writer, or Drill silent writer. H4 is not closed; D9 media 0/18; final video review 0/18; G5 unauthorized; E6 accepted 0/18; release authority `NONE`.
