# G4 execution plan — CHVIS194

CHVIS194 replaces only the consumed failed CHVIS193 run. Its exact fix is canonical forward-slash normalization in the 18 newly bound P13 authorization-text values. The controller already globalizes its project path with `/`; all P13 tokens now use the same representation.

- Run ID: `CH194_81E289B7E148B599720A766DADC9B875`
- Manifest ID: `SMOKE18G4_20261217_CHVIS194_DONLYV3`
- P14 ID: `P14-SMOKE18-G4-ONE-SHOT-20261217-CHVIS194`
- Final G4 manifest SHA-256: `04238ba8f605f95f69d3a12224ee68080440c037352b1a2f18fa23fa6b3b4055`
- P14 source receipt SHA-256: `cb3bab7242a6f668dae4c2cb5997aaa6780ea5ae316927885a8acdb8cea27581`
- P14 binding SHA-256: `41ba31eb308537cc9efddfaef5ebc0150ee602a58d801495721dedb639df5fea`
- Runner: `tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis194_v1.py` / `3bd5b2648f99082a9ff699c37c9f491e5d4e35813e697a3cb49a6172010bbdb9`
- Challenge P13: 18/18 fresh candidates and approval records.
- Challenge capture controller: `tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS194.gd`; scene `tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS194.tscn`.
- Existing approved D-only V3, Loop LSEQ and Drill sources reused by exact existing pins.
- Runtime is not started by Apply. Run `--preflight-only` once; only on its exact PASS run `--execute` once.
