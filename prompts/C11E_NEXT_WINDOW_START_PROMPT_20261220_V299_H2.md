# Next Window Start V299 — H2 GUI/CLI candidate

## Base y restricciones

- Checkout activo: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Última snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261220_220459_504_e0d8ca39.zip`; SHA-256 `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`.
- ZIP evidencia; no extraer encima. No clones. No Git/HEAD/status/branch. Commits operator-managed. Path budget 220.
- PS 5.1 AST requerido. C11-C freeze / D4.8 V2 / Matrix V5 / P14/G4 inmutables.
- CHVIS213 retirado; no ejecutar. `AGENTS.md` / `CONTINUE.md` prohibidos.

## Últimos resultados

- R4.2 instalado (código y docs) y CH004 canary `PASS_PHYSICAL_REVIEW_VIDEO_QC`; human_review sigue PENDING.
- H2 active route preflight 13/13 pins PASS; H2 GUI/CLI facade real paridad semántica PASS en Challenge/Loop/Drill (3/3, 6/6, 4/4 pins). Preparación sin adapter/runtime/media.
- V3.4.3 HF1 H2/H3/H4/L4 reconciliado; receipt `fa2a11e3371d1978727ee01609c51b0a92d1491a97a2c66517aaa63affccc200`.

## Primer paso

Ejecutar ValidateOnly del kit `SMOKE18_H2_GUI_CLI_WIRING_CANDIDATE_V1` en Windows; verificar 13 hashes protegidos, Python 3.13 SHA, AST PS51, 10 tests y paridad real de tres familias. Output fuera del checkout.

No aplicar los dos source replacements hasta aprobación SHA-bound literal para `main.py` y `c11e_production_cli.py`. El servicio E1 y H2 resolver no se reemplazan. No hay Apply aún.

D9/G5 no autorizados: CHVIS212 conserva los gaps PCM-free capture, argv FFmpeg/FFprobe, gobernanza y one-shot. Release NONE.
