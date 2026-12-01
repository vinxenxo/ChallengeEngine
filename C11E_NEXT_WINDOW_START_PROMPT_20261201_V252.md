# C11-E Next Window Start V252 — 2026-12-01

Continue from the operator-confirmed Drill V1.1.3 direct install and these exact successful readbacks:

- PLAN_ONLY run `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`; report `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4`; receipt `6d00285750ed98787a1268899eecb7fe25cab2026801973194e716fcf0a46152`; six plans, 4,380 frames, 30 component hashes pre/post, 11 pins.
- Visual sample run `DRILLE6VISUALTEST_20261201T195905Z_AB887645`; report `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699`; receipt `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`; six rows, 18 in-memory QImages, 30 component hashes pre/post, 11 pins.

The next overlay V1.2.0 is a single ZIP containing updated docs/status/ledger/authority/roadmap/index/contracts/prompts, compliance record, 11 static unit tests, the read-only Drill WAV source readback and a uniquely named direct-checkout installer. Do not upload documentation separately to Library.

First target-side action: extract only the overlay package to a short Downloads delivery folder (not into the project), then use the packaged installer `C11E_SMOKE18_AUDIO_SOURCE_READBACK_DIRECT_INSTALLER_V1_2_0_20261201.ps1` in native Windows PowerShell 5.1 with `-Mode Verify`. It must read the ZIP directly and check the one active checkout; no clone/copy/stage/robocopy. Review exact receipt before separately approved Apply. The package README provides the commands.

After Apply, run the new Python script under Python 3.13.14. It audits 18 existing Drill WAVs and all 30 native components read-only; it does not play or generate audio, mux, encode or create media. Do not repeat PLAN_ONLY or QImage tests.

Then keep focus on Challenge + Loop + Drill: Challenge six-selector executor/CH004; Loop source branch/colorimetry/resampler operator decision before coding; Drill full-frame composition after source audit. G0/G1/G2/E4C/G3 remain closed.

Never duplicate the checkout. No Git. Current `E6_ACCEPTED=0/18`, Matrix V4 candidate/not frozen, G3b incomplete, G4 blocked, G5 not authorized, release authority none. No final Smoke18 media generation until independent G4/G5 authority.
