# Smoke18 evidence ledger V30 — 2026-12-17

- CHVIS192: failed one-shot preserved; no retry.
- CHVIS193: installed successor preparation PASS (180/180, two-pass idempotence); P13 18/18 and P14 bound; first Challenge invocation failed before capture with `RUNTIME_AUTHORIZATION_TEXT_MISMATCH`; marker consumed; no successful output accepted.
- RCA: authorization text used backslashes in project-root token, controller used forward slashes after globalize path; first difference position 306.
- CHVIS194: fresh run identity `CH194_81E289B7E148B599720A766DADC9B875`; 18 new P13 bindings; authorization text canonicalized to lowercase forward slashes; same scenario semantics; new P14 manifest binding and output roots. Runtime pending operator preflight/one-shot execution.
- Reused evidence: G0/G1/G2/Drill E4C/G3, Matrix V5, D-only semantic V3, LSEQ direct capture, existing Drill sources and WAV identity. No audits rerun.
