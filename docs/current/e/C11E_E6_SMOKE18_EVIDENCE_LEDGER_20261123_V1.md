# E6 Smoke18 Evidence Ledger V1

| Dominio | Evidencia | Estado | Falta |
|---|---|---|---|
| Challenge static consumer | Receipt `b12e3e45e48917b6f4af7aa6b0e54f113473e17825641482f6c39763feab1eb0`; plan `e6ee9c9ac850df2a5579c26743c116392ade1ae349fb905a36b55f907dd43e82` | 18 envelopes; runtime readback NOT PERFORMED | Readback autorizado + cinco A/V frescos |
| CH004 | Source `d99cec7ac6b0edb71665eadfd25314bd4eebece0bca9e17f05fa9cf943fa6ebd`; semantic `ded460447cf69f9360d5761627b0ae6a191a6c687043d8ae2ba4eeeeb01a105a`; requal `2071d276429fa102c080018ee1421f5397cc3c5be74a7b0451e2ccad2ced494d` | Candidate; human acceptance absent | Ledger predicates + human acceptance |
| Loop | Seis closeouts históricos | Candidate only | Source closure + seis D composites + receipts |
| Drill | Seis closeouts históricos | Candidate only | Runtime readback + seis receipts |
| QImage L1 | 23/23 pins; 37/37 tests; 7 iterations; p50 4.7681ms, p95 5.5743ms | Synthetic native pixel PASS | Preview review; no end-to-end inference |
| Preview PNGs | Tres V2.7 | Review pending | Operator decision by hash |
| L4 | V6 blocked | No Godot launch | No retry |

Conteos: 18 rows; 13 reuse candidates; 0 E6 accepted; 5 Challenge A/V frescos; 6 Loop D composites pendientes; 6 Drill readbacks pendientes. CH004 conditional. CH_008/009 held; CH_003 excluded.

Estados no intercambiables: CANDIDATE, REQUALIFIED, TECH_PASS, HUMAN_ACCEPTED, E6_ACCEPTED.
