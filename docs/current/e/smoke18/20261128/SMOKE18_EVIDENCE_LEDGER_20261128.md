# Smoke18 — ledger de evidencias 28/11/2026

| Dominio | Run / artefacto | Estado terminal | SHA-256 / identidad | Acción |
|---|---|---|---|---|
| G0 | `G0A3_20261127T164951Z_CE264929` | PASS | `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4` | No repetir |
| Challenge G2 | `E6CHALLENGERB_20261126T162227Z_8A803EE5` | 18/18 PASS_TEST_ONLY | `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94` | No repetir |
| Loop LSEQ | `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` | 3990 + 3990 | `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f` | No repetir |
| Drill readback | `E6CDREADBACK_20261125T191800Z_FCEBD2BB` | 6 receipts, 1680 checks | `04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867` | No repetir |
| G3 CLI | `G3CLI_20261127T205708Z_1D456212` | PASS | `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e` | Cerrado |
| Matrix V4 | `C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json` | 18 identities pass; not frozen | `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa` | Candidata |
| Local media revalidation | Operator transcript `Texto pegado(20261128-105349).txt` | `PASS_SOURCE_MEDIA_REVALIDATION`, exit 0 | Transcript `7e3259f7d53d6ac2cbfaa69d5e9b5c935755fdbd22832377a25b62c075d7995a`; parsed JSON `4baffefbacbd777182fd6d81caaf6052cceafd77198cb47b814d5693ab4517f0` | Reuse candidates |
| Drill schema reconciliation | 6 E4C receipts vs matrix | 6/6 rows pass, 6/6 MP4 mapping, 18/18 WAV mapping | `2774bc378a3fd0c5788ced6b6aa1f172d680b491959bbc363847981767471a11` | Corrected |
| Prior PLAN V2 | `E6SMK18PLANV2_20261128T091114Z_AF988A87` | 268/268 | `bace4d46c4a76bb80eb8451533a058420aa8c03a9de39ff93852709f24809c89` | Histórico válido |
| Prior PLAN V2 | `E6SMK18PLANV2_20261128T091115Z_A66AB383` | 268/268 | `533db1cb3f95f1d670ab83cee3ccb3803e1744422663796216d039906770895c` | Histórico válido |
| Prior ORCH V1 | `E6SMK18ORCHV1_20261128T100235Z_2815C656` | 18 blocked, 268 checks | `920182b741377891df5303b041119a55279bea6d5789c00ee036663efed43adc` | Superseded, snapshot scope |
| Prior ORCH V1 | `E6SMK18ORCHV1_20261128T100243Z_5A637D62` | 18 blocked, 268 checks | `196de06e2b5030fe7e29d08fcaefb1bd060b2666fcbfa21a27d19a0beb593ebd` | Superseded, snapshot scope |
| Integrated overlay tests (installed clone) | two independent processes | 57/57 each | Logs in `docs/evidence/smoke18/20261128/tests/` | Current code validation |

## Auditoría de medios local (transcript operador)

- Loop: 6/6 MP4, 12/12 JSONL manifests, 3.990 + 3.990 records, 7.980 PNG checks PASS, 0 missing, 0 mismatch.
- Drill: 6/6 receipts, 6/6 native MP4, 18/18 WAV; SHA/bytes recorded and actual coincide en transcript. La reconciliación independiente de JSON E4C y matriz corrige los nombres de campos y obtiene 6/6 + 18/18 bindings.
- `external_processes_invoked=0`; `media_created=0`; `project_files_written=0`.

**Importante:** el transcript de Windows lo ejecutó el operador en el checkout local; no es una reejecución del binario desde Linux. La revisión de los JSON E4C frente a la matriz sí se realizó sobre la copia ZIP aportada.
