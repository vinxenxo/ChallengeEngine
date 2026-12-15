# Smoke18 V6/V2 contract validator — V1

Read-only validator for the exact approved Policy V6 and Output Contract V2 bytes plus the separately recorded exact-hash approval binding. It validates contract consistency and current gate states only. It does not execute Godot, FFmpeg, QImage, audio, mux, media or dispatch and writes no files.

Run from the active checkout after installing the V7 overlay:

```powershell
python -B tools/c11d/d9/c11e_e6_smoke18_v6_v2_contract_validator_v1.py --project-root .
python -B -m unittest discover -s tests/c11e -p "test_c11e_e6_smoke18_v6_v2_contract_validator_v1.py" -v
```

Expected suite: 24 tests. This new contract suite does not repeat D9.10 (22/22), D9.11 (33/33), Matrix preflight (9/9), Challenge preflight (114/114) or G2 (18/18).
