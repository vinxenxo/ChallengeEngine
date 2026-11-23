# E6 L4 Incident Register V1

L4 no era Smoke18; buscaba seis capturas Loop frame-zero por consumidor D-only QImage.

**Precedentes aceptados, no repetir:** executor install 20/20, receipt `fdb5874c15d9d6c48c6704e5750ccf98294e9c6890aeca3c773d11b05c6505a5`; tests 48/48. Gate V3.1 tests 91/91, install 16/16 ADD_ONLY, receipt `49eac4b1d2ee4865d188a12ddf17984ccebd4f2394b3e676ec8e0b7667f46665`.

**Attempt 1:** blocked `L3_NEGATIVE_CONTROL_CARDINALITY_MISMATCH`; L3 receipt tenía nueve negative controls, todos `REJECTED_AS_EXPECTED`, pero no los dos contadores numéricos requeridos. Shim derivó contadores en memoria, sin mutar receipt.

**V6:** runner SHA `e2b30c11be668fcc1c9b859de5e5f47c2d5b030a44e0b2770ac4bddda0d5d46e`, 30423 bytes. PS5.1 AST/CRLF, runtime, Godot pin preflight launches=0, source pins, shim SHA `c36b7b1987b064e56e34aacc4a6fffcccefab37d2de3b4b7962e7be9d056b99c`, py_compile y 12/12 tests pasaron. Prep audit bloqueó `PINNED_FILE_SHA256_MISMATCH` para `FractalBloomRenderer.gd`, digest reportado `78102f64829dba24ae56d50b5ad16a69b8674569b22133509e335649f08861f7`.

La inspección encontró archivo 3478 bytes con ese mismo SHA; el pin L2_V4 de prep V1.7 también declaraba el mismo SHA. R1P receipts: PIN_COUNT=30, cero diferencias, cero renderer pins. Causa raíz desconocida; pycache stale no fue probado. Godot launches=0; no QImage; no auth creada.

Decisión: no reintentar V6, no ejecutar L4 runners previos, no crear V7/adaptador por conjetura. Si L4 vuelve a ser necesario, primero debe identificarse la causa real con evidencia nueva y autorización de alcance.
