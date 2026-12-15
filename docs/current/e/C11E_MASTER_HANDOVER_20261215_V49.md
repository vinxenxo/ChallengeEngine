# C11-E master handover V49 — Smoke18 CHVIS192 APPLY V4 and E roadmap

**Checkpoint:** 15 December 2026, 21:36 UTC. **Current continuity authority for this workstream.**

## 1. Active checkout and non-negotiable rules

- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- 14-Dec uploaded snapshot SHA `8705c58e606e418c34b697615cea3db0e8078fd9b7ed1e61503f64f4fc51c396`, 72,255,294 bytes: read-only evidence/context only. Never extract it over the checkout.
- No Git/HEAD/status assumptions, no clone, no full checkout copy or staging checkout. Operator-managed commits.
- Windows PowerShell 5.1 native AST before installer mutation; Python 3.13.14; PySide6 6.11.2; Godot 4.7.1 Mono; FFmpeg 9.0. No FFprobe in G4.
- Strict ADD_ONLY, no overwrite, exact package/member/hash/sidecar, source-pin, path and reparse validation. Preserve first failures and consumed one-shot markers.
- C11-C production/freeze, D4.8 V2, core audio, timeline, RNG/canonical seeds and existing WAV bytes remain untouched. C11-C remains production authority.
- G4 visual only: no audio processing, D3, FFprobe, mux/encode, dispatch, G5 or release.
- `AGENTS.md` and `.continue/rules/CONTINUE.md` are not continuity requirements/protected pins.

## 2. Mission and roadmap

Complete E6 Smoke18, then E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill), then E8 C11-C→D+E full historical visual/audio/layout/editorial/GUI/CLI regression and independent acceptance, then a separate cutover decision. E6/E7 are not cutover. C11-C remains production authority until governance approves otherwise.

Current roadmap: `docs/current/e/smoke18/20261215/C11D_TO_C11E_FULL_FAMILY_ROADMAP_V169_20261215.md`.

## 3. Frozen lineage and accepted evidence

- Matrix V5 SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`; root identity `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`.
- Output Contract V2 `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a`; Policy V6 `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d`; P08 `3591af634204a05e463a3e78863814022823e75e716fc26202cd107aa6b82f52`.
- Immutable anchors: C11-C `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
- P12 V1.2 operator result 291/291 PASS. D-only semantic V3 installed: 196/196 package, 84/84 source chain, 17/17 tests PASS.
- Reuse accepted G0, G1 LSEQ, G2 Challenge, Drill E4C, G3 CLI receipt `G3CLI_20261127T205708Z_1D456212`, existing Drill audio readback `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463` (operator-approved), and full-frame visual `DRILLE6FULLFRAME_20261201T213314Z_349D64B4` (4,380/4,380 QImages). Do not duplicate them without a real regression.

## 4. CHVIS191 G4 failure — preserve, never retry

CHVIS191 G4 manifest SHA `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b`; package ZIP SHA `5f417ff5fa1874bc6e4342c64948ec954566569efe4c8dc743e2f29f597281b6`. Preflight passed, first Challenge process exited 2 at version-identity guard. Godot banner contained `4.7.1.stable.mono.official.a13da4feb`; controller compared that to `.string`, although `.hash` is a distinct field. `G4_RUN_STATE` has `completed_stages=[]`; ordinal 1 failed, not ordinal 2.

Preserve old state, consumed marker, first runtime authorization+sidecar and process log. No capture, Loop, Drill, QImage, FFmpeg or audio processing started. Never rerun or reset CHVIS191.

## 5. CHVIS192 clean prepare-only successor

Run ID: `CH192_F1A69E6DDED9204903F32E07DCB8DE43`. Plan SHA `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970`. Binding SHA `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`. Controller SHA `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d`. Scene SHA `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516`. Actual P13 process argv includes the CHVIS192 scene directly (no late rewrite).

Controller contract checks:
- `Engine.get_version_info().string` == `4.7.1.stable.mono.official`.
- `Engine.get_version_info().hash` starts `a13da4feb` (min prefix 9).
- Full Godot executable SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d` and exact path retained.

There are 18 new P13 candidates pending. CHVIS191 approval records cannot be transferred. No P13 approval, new P14, runtime authorization or G4 permission is present in CHVIS192.

## 6. APPLY V1/V2 failures and V4 correction

V1 `-ValidateOnly` stopped before writes because ZIP `ExternalAttributes` is signed Int32 and the direct UInt32 cast overflowed at `-2119958528`. V2 corrected this using `BitConverter`, retaining symlink detection, but then failed a later read-only check because it appended `.tmp` to the full journal sidecar name and measured 222 characters. The V2 attempt stopped before directory creation, journal creation or payload writes. Neither V1 nor V2 was applied.

APPLY V3 `-ValidateOnly` then stopped at `PROTECTED_ANCHOR_PIN_IDENTITY_INVALID`, also before writes. Its manifest and its build test copied the 65-character `superseded_transcription` from the D4.8 reconciliation record instead of the authoritative 64-character `verified_sha256`. The V3 build test repeated the same wrong literal, so its 35/35 PASS was not an independent source-of-truth check and must not be treated as anchor verification. The live D4.8 anchor was not shown to have drifted. The correct verified value is taken from `authority_pin_correction.verified_sha256`, cross-checked against `source_rebind_verification.protected_anchors`, and required to be 64 lowercase hex characters with 12,996 bytes. APPLY V3 was never applied.

V4 is a coherent rebuild from the verified V2 source package, not a patch over V3. It retains the bit-preserving archive attribute reader and `0xA000` symlink rejection. It defines six short same-directory control temporaries up front, uses the same variables for preflight and actual writes, and tests every payload target/temp and control target/temp against the 220-character cap. It installs 122 exact payloads, including a target installed-state audit test. The build test independently loads the V5 reconciliation record and verifies that the installer pin, manifest pin, manifest provenance and installed-state test all use the `verified_sha256` value and reject the superseded transcription. See the V4 RCA and compliance record.

## 7. Required active-checkout Apply procedure — two actual passes

Both Apply passes run directly on the actual active checkout, as was done for the C branch. No clone, full checkout copy or staging checkout.

1. Keep exact V4 ZIP + sidecar and V4 installer + sidecar together in Downloads. Verify the supplied SHA-256 values. Run V4 `-ValidateOnly` from checkout root; it must pass native PS5.1 AST, 125 ZIP entries, 122 payloads, 32 live pins, 2 immutable anchors, CHVIS191 incident preservation, ADD_ONLY/collision/reparse and all 220-char target/temp/control-path gates. It must report zero checkout writes.
2. **Pass 1:** run exact V4 `-Apply` once on active checkout. Expected `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`, 122 payloads, durable precommit journal, receipt+sidecar.
3. **Pass 2:** run the same exact V4 installer and ZIP with `-Apply` again on that same active checkout. Expected `PASS_ALREADY_INSTALLED_IDENTICAL`, 0 new, 122 identical. Verify first receipt+journal+sidecars and all 122 postimages; no payload writes.
4. Run `test_c11e_smoke18_chvis192_apply_installed_state_v1.py` and the existing version-identity test, then read-only P13 preflight.

`-ValidateOnly` is not counted as a pass. If a journal exists without committed receipt, preserve it and stop; same-run retry is prohibited. Do not switch package or delete transaction artifacts.

## 8. Next gates — no skipping

After V4 Apply pass 2 and the installed-state/version tests:
1. Run CHVIS192 P13 read-only preflight and inspect all 18 candidate hashes.
2. Obtain fresh explicit P13 18/18 approval; CHVIS191 approval records cannot transfer.
3. Create bound P13 records; build and independently verify the final CHVIS192 G4 runner/manifest with exact scene argv.
4. Obtain fresh P14 one-shot approval bound to the exact final G4 manifest SHA.
5. Install the authorized G4 package and execute CHVIS192 once; STOP_FIRST_FAILURE/no retry.
6. On G4 complete, review all 18 rows visually; only human review updates E6 acceptance.

## 9. G4 scope and roadmap integrity

18 rows; 18 Challenge invocations; 3,990 Loop compositions from LSEQ direct QImage SmoothTransformation; 4,380 Drill compositions from existing MP4 through video-only FFmpeg RGB24 pipe to QImage; 8,370 compositions and 306 review PNG. Concurrency 1, STOP_FIRST_FAILURE, 180s per Challenge. No audio processing/WAV mutation/D3/FFprobe/mux/encode/dispatch/G5/release. Loop colorimetry remains UNDECLARED.

`E6_ACCEPTED=0/18`. Next after E6: E7 Matrix101 → E8 full C→D+E regression → separately authorized cutover. Preserve all accepted prior evidence and keep prompts updated with the current exact state.


## 10. Current latest build status

APPLY V4 package is built and its archive, 122 payloads, six control-temp paths, signed ZIP attribute vectors and Python tests passed on the build host. Native Windows PowerShell 5.1 AST and active-checkout ValidateOnly/Apply pass 1/pass 2 have not been run here. Do not report them as PASS until the operator output proves them.
