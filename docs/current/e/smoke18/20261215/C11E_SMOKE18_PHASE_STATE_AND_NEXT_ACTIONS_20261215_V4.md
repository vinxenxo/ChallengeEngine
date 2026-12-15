# C11-E Smoke18 — phase state and next actions V4

**Checkpoint:** 15 December 2026. **Checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

## Current state

| Area | State | Detail |
|---|---|---|
| Matrix V5 | Frozen | SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`; root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`. |
| P12 V1.2 | PASS, operator-reported | 291/291 active-checkout read-only checks. |
| D-only semantic V3 | Installed/tested | 196/196 package, 84/84 source chain, tests 17/17. |
| CHVIS191 G4 | Failed, consumed | Challenge invocation 1 exited 2 before capture; preserve marker/auth/log/state; no retry. |
| CHVIS192 payload | Prepare-only candidate | Run `CH192_F1A69E6DDED9204903F32E07DCB8DE43`; plan SHA `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970`; 18 new P13 candidates pending. |
| APPLY V1 | Failed read-only gate | Signed `ExternalAttributes` Int32→UInt32 overflow; no writes. |
| APPLY V2 | Failed read-only path gate | `.json.sha256.tmp` control temp reached 222 chars; no V2 Apply or project writes. |
| APPLY V3 | Failed read-only gate | Wrong 65-char superseded D4.8 transcription in manifest and build test; no writes. |
| APPLY V4 | Rebuilt and independently build-tested | Package/source audit 30/30; CHVIS192 identity suite 12/12; Python compile 4/4; independent V5 verified-hash oracle; 122 payloads and short temp map. Native PS5.1 and live Apply pending. |
| E6 accepted | `0/18` | No Smoke18 row accepted yet. |
| G5 / release | Not authorized / none | No FFprobe, mux, encode, dispatch or release. |

## V4 installation procedure — actual active checkout, two Apply passes

Keep these files together in `%USERPROFILE%\Downloads`: V4 ZIP, ZIP `.sha256`, V4 installer and installer `.sha256`. Do not manually extract the ZIP. Open native Windows PowerShell 5.1 at the active checkout root.

1. Verify the four file identities using the exact hashes supplied with this V4 delivery. Run `-ValidateOnly`. Required status: native PS5.1 AST PASS; 125/125 ZIP members; 122/122 payloads; 32/32 live source pins; 2/2 immutable anchors; CHVIS191 incident preserved; all 122 destination/temp paths and six control-temp paths <=220; `ADD_ONLY_PREFLIGHT=PASS`; `INSTALL_STATUS=VALIDATE_ONLY_PREFLIGHT_PASS_NO_CHECKOUT_WRITES`.
2. **Pass 1:** run this exact V4 installer with `-Apply` on the real active checkout. Require `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`, 122 payload files, durable journal before payload writes, receipt and sidecar.
3. **Pass 2:** run the exact same V4 installer + same ZIP with `-Apply` again in the same checkout. Require `PASS_ALREADY_INSTALLED_IDENTICAL`, `ADD_ONLY_NEW_FILES=0`, `IDENTICAL_FILES_UNCHANGED=122`. This is a read-only idempotence verification.
4. Run the V4 installed-state test and the existing version identity suite:

```powershell
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_apply_installed_state_v1.py
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_version_identity.py
```

5. Run the read-only P13 preflight and inspect all 18 candidate files.

No clone, checkout copy, stage checkout or extracted snapshot. `-ValidateOnly` is not counted as a pass. If a journal exists without committed receipt, stop and preserve all evidence; same-run retry is prohibited. Do not switch installers/ZIPs between passes.

## Next Smoke18 sequence

After the two passes and tests:
1. P13 read-only preflight; inspect exact candidate/index hashes and obtain fresh explicit 18/18 P13 approval. CHVIS191 approvals are not transferable.
2. Bind new P13 approvals, then build and independently verify the final CHVIS192 G4 runner/manifest with the exact scene argv.
3. Obtain fresh P14 one-shot approval bound to the exact final G4 manifest SHA.
4. Install and execute G4 once; STOP_FIRST_FAILURE/no retry.
5. If G4 completes, human-review all 18 rows; only then update E6 acceptance.

## G4 scope and invariants

18 top-level rows; 18 Challenge A/B/C invocations; 3,990 Loop LSEQ direct/QImage SmoothTransformation compositions; 4,380 Drill existing MP4 video-only FFmpeg RGB24 pipe/QImage compositions; 8,370 total; 306 review PNG; concurrency 1; STOP_FIRST_FAILURE; Challenge timeout 180s. No audio, WAV mutation, D3, FFprobe, mux, encode, dispatch, G5 or release. Colorimetry remains `UNDECLARED`. C11-C/D4.8 anchors, core audio, timeline, RNG/canonical seeds and previous accepted evidence remain untouched.

## Roadmap after E6

E6 Smoke18 → E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill) → E8 full C11-C→D+E visual/audio/layout/editorial/GUI/CLI regression and independent acceptance → separately authorized cutover. C11-C remains production authority.
