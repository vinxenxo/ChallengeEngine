# Smoke18 — índice de continuidad V3.2

- Evidencia V2: `SMOKE18_H2H3H4_V2_TEST_FAILURE_EVIDENCE_20261220.zip`; 8.790 bytes; SHA-256 `d921ef9af56a99e737fc7f765df3d68f6dd09cb431a13dccf422c9562f250900`.
- Instalación H2/H3/H4 previa: 29/29 ADD_ONLY; segunda Apply 0 nuevos / 29 idénticos; 7/7 pins del instalador.
- Suite V2: 98 tests, 1 failure + 13 errors; todos los 14 bloques en H1 V2 R4 legacy (20 métodos). Los otros 78 métodos de alcance actual pasaron y no se repiten.
- R4.1 20/20 y R4.2 21/21 pasaron. R4 legacy queda intacto y excluido del scope actual.
- V3.1 se detuvo antes de cualquier escritura: hardcodeó nombres `V3` mientras el ZIP contenía manifiestos `V3_1`. No hubo H2/H3/H4 ni procesos Python.
- V3.2 enlaza dinámicamente el nombre del payload manifest desde un único bundle manifest; retiene `$h4Receipt` declarado y los guards one-shot.
- Próximo: ejecutar V3.2; revisar H2/H3/H4 activos; solo con H4 completo ejecutar L4 v1.8 y H3 PrepareOnly una sola vez.
- G4 y las 306 PNG revisadas siguen cerrados. No reabrir.
- G5 CHVIS207 sigue candidato bloqueado, no final ni ejecutable; D3/audio/mux retenidos.
- Operación: checkout directo, sin clones/Git; ADD_ONLY, paths <=220, PS 5.1 AST, sin PYC, sin AGENTS.md/CONTINUE.md; runtime 0; release NONE.
