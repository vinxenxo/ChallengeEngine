# Smoke18 — índice de continuidad V3.3

- V2 failure evidence SHA-256 `d921ef9af56a99e737fc7f765df3d68f6dd09cb431a13dccf422c9562f250900`: 98 tests, 14 bloques legacy R4, 78 actuales PASS. No repetir.
- V3.2 activo: 15/15 pins; ocho documentos ADD_ONLY instalados y verificados; 12/12 tool/fixture pins. Se detuvo en la regex del runner, antes de H2/H3/H4.
- Hallazgo V3.2: el patrón omitía la comilla tras `intent`; R4.1/R4.2 sí contienen ambos accesos correctos a `seed_domains`.
- V3.3: confirma los ocho postimages V3.2, añade siete documentos/prompts ADD_ONLY, corrige el test estático del schema y continúa H2/H3/H4; no reinstala V3.2 ni repite unittest.
- Solo H4 completo PASS permite L4 v1.8 PrepareOnly y H3 PrepareOnly; los outputs existentes bloquean repetición.
- G4 y 306 PNG revisadas siguen cerrados. G5 sigue candidato bloqueado; D3/audio/mux retenidos.
- Operación: checkout directo, sin clones/Git; ADD_ONLY, paths <=220, PS5.1 AST, sin PYC/AGENTS.md/CONTINUE.md; runtime 0; release NONE.
