# Challenge — reconciliación de semillas y plan A/B/C (28/11/2026)

El módulo `tools/c11d/d9/c11e_e6_smoke18_challenge_seed_binding_v1.py` está pinneado por el orquestador y ejecuta plan-only. Compara los SHA de las definiciones canónicas, el selector y gameplay seed de la matriz; además valida las relaciones históricas G2.

| Selector | Gameplay seed canónica | A | B_REPEAT | C_CHANGED_MUSIC_SEED |
|---|---:|---:|---:|---:|
| CHALLENGE_001 | 193847 | 840001 | 840001 | 840002 |
| CHALLENGE_002 | 987654 | 840001 | 840001 | 840002 |
| CHALLENGE_004 | 314159 | 840001 | 840001 | 840002 |
| CHALLENGE_005 | 998877 | 840001 | 840001 | 840002 |
| CHALLENGE_006 | 884422 | 840001 | 840001 | 840002 |
| CHALLENGE_007 | 7770001 | 840001 | 840001 | 840002 |

6 definiciones × 3 variantes = 18 bindings. A y B repiten gameplay y music seeds; C repite gameplay y cambia music seed. E1 tempo/duration se mantienen null por contrato. El módulo declara `intent_creation=NOT_EXECUTED`, Godot 0, renderer input false, media 0, FFmpeg/FFprobe/audio/mux/dispatch false.

No se repite el G2 histórico. La semilla canónica aquí se revalida como requisito para el próximo AV batch, no como autorización para renderizar.

La existencia de un consumer D con un seed hardcodeado en el modelo editorial es un defecto del adaptador actual (CH004 seed 314159). El próximo adaptador debe recibir la seed por fila desde `challenge_config` sellado y comprobarla contra `seed_domains.gameplay`; no puede fijar 314159 para los seis selectores.
