# Smoke18 — evidence ledger V31 — 18-12-2026

## Baseline and snapshot provenance

- Archivo: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip`
- SHA-256: `eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`
- Tamaño: 76.599.794 bytes.
- Miembros ZIP: 31.776 (31.774 miembros del proyecto más recibo y checksum).
- Archivos de proyecto incluidos: 31.774.
- Bytes de payload declarados: 250.975.724.
- Modo de medios: `Representative`.
- El recibo informa `external_processes=0`, `checkout_writes=0`, `media_created=0`, `git_checks=NOT_RUN`.
- El recibo y sidecar `.sha256` coinciden con el SHA recalculado.

El ZIP es evidencia de lectura del checkout del operador y fuente de preparación; nunca se extrajo sobre el checkout activo.

## Identity anchors

| Item | SHA-256 |
|---|---|
| C11-C freeze manifest | `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` |
| D4.8 R1V qualification V2 | `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` |
| Matrix V5 file | `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f` |
| Matrix V5 root identity | `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9` |
| D9.10 D-only semantic consumer JSON | `af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f` |
| D-only QImage compositor V3 | `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae` |
| CHVIS204 G4 runner | `bfa38a9a1586ebfd17c6b4b294fc820b4f4265042de429a7664808c49beb22fe` |
| CHVIS197 Challenge controller | `ec1f5a437e745cfa92b2a05febb1eb7f87c48f84c6cc7086e71cb63e43dd4c4b` |
| CHVIS197 scene | `dfc6cda191b3a5cc637dbbc5d19e67d09c1ca3ec139110a6cb97735e456b74a8` |
| Output Contract V2 | `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a` |
| Policy V6 | `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d` |
| P08 approval | `3591af634204a05e463a3e78863814022823e75e716fc26202cd107aa6b82f52` |
| G4 global receipt | `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74` |
| P14 approval receipt | `2e3a073878af1eb00f11b939fd602b0b7aa0321f6b47946e0e92447084317ae0` |
| P14 final binding | `e988232df9456f5a9992e24827ab40c8df33a166811edbdb3a7cbc1a370465b3` |
| P14-bound final G4 manifest | `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6` |

## G4 facts

- `manifest_id`: `SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH`
- `manifest_sha256`: `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`
- `G4_authorized=true`; `G5_authorized=false` in this historical receipt.
- `first_failure_or_null=null`.
- Challenge PNG 234; processes 18; sample pairs 117.
- Loop frames 3.990; review PNG 18.
- Drill frames 4.380; review PNG 54.
- `total_pixel_compositions=8.370` (Loop + Drill).
- `total_review_pngs=306`; row receipts 18.
- Challenge and Loop reused read-only; Challenge relaunches 0.
- Drill-only execution in CHVIS204; six decoder invocations.
- No audio processing, WAV mutation, D3, FFprobe, mux, video encode, dispatch or release.

## Row receipt pins

Each of the following files existed in the ZIP and its bytes matched the SHA recorded in the G4 global receipt. The preflight tool rechecks all 18:

| Scenario | Receipt SHA-256 |
| E6-CH-01 | `badb59bf7856f94a956e11ad1679573056dc1cc2cebfcde6c0de2816113caf4e` |
| E6-CH-02 | `6ec8055e50515825dd090d4ef11d8f7d7befd3ef4a517ae8a9c5b61ac8fb8e4f` |
| E6-CH-04 | `bf3e53b730c7682878a687844f51b6b8b20d709a2c2c335c46135c28624dbf63` |
| E6-CH-05 | `b53bfd2e935b44d4618422f716fc3b17bc86bd49562411b0c51f3a550e318e59` |
| E6-CH-06 | `1b65fb9112d6ad76548ea31c2bb6b06f3115e0b46d3e3944acefd3e53cf4e523` |
| E6-CH-07 | `d44548ff63892102f2bbee1b57eb460f63277ce798a1baad83afa53e52709a05` |
| E6-L-01 | `49551bc656497a40b24e6ddd6ecfcd62f08c7d801c0b487ea9c15ca209b3e887` |
| E6-L-02 | `15effd87c4fa5a2e4f3492e95d6038d65acab8390aef5bd864cf207dc1238d68` |
| E6-L-03 | `36860dd9fdb234ae7c07d132460ed76080043bd8dc34a757add19d1c8e9482e8` |
| E6-L-04 | `9acc2cf584870acaa2c5daea16041f42cd9f3174281dab229ecc9af352dc2d9d` |
| E6-L-05 | `252f29ba2f5abc62baca17137e3699a32d8b074b19e86e0a59c65a0aa347c828` |
| E6-L-06 | `0e320b01bd399de6a464e5885a4e946835b45e41af57ae7f3a8ecef7cb3a7268` |
| E6-DR-01 | `c72331ca473b4df7a0c692609d39501ab1352468f14b5f40e8b95a993f99f66e` |
| E6-DR-02 | `c75af35d4b2681adcfe952d14af58c82b3001979b71a3ad53ee5c6287fc22585` |
| E6-DR-03 | `2c217f0949b3e6f523f5ce10dc511ef06af7b5184b9c1c620c5b103b8efedf9b` |
| E6-DR-04 | `affe10d85b8e23ab4a83db7c14d24dfc3bc9a3ec916f2f53f4ba111f0172ddce` |
| E6-DR-05 | `bc71f781a18e47321055ba4f0a4d5f0699f33fdf528bfb6ad6215433410b282b` |
| E6-DR-06 | `d1be82e7e9e3e852b40ec3b0a219d54bac104089509005a49d8619e94298f69b` |

## Music source pins — configuration only, not runtime approval

| Item | SHA-256 |
|---|---|
| Challenge music parameter register | `2840ec5c342d2ddd479d673e21f9c3ed201667c29d1a109cabc344a427ee374f` |
| D3 V5 / E1 music contract | `12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8` |
| D3 V5 engine | `03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1` |
| D3 V5 spec | `8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2` |
| `challenge_8bit_v1` profile | `0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de` |

The register remains `PARAMETERS_PENDING_OPERATOR_DECISION_NOT_GENERATED`. `tempo_bpm=null` and `music_duration_seconds=null` for all six Challenge selectors. The engine is pinned, but engine identity is not authorization to invoke it.

## Evidence boundary

The snapshot omitted the 306 PNG files because it uses Representative media. The G4 receipt, 18 row receipts and other manifest data remain available. Human acceptance is documented separately in the operator attestation file. No receipt is rewritten.
