# C11DE — Roadmap factoría única C+D+E V182 (H2 GUI/CLI candidate)

**Estado:** H2 route facade preparado como candidato, no aplicado.  
**Baseline:** snapshot e0d8ca39 (SHA-256 `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`).

## Corrección H1 / R4.2

R4.2 **sí está instalado** en el checkout actualizado: receipt de código `PASS_INSTALLED_FINAL_STATE` SHA `794326f474e7ea59e2d6e40acc8c5ff6c8bedc66dd9259a4123b067983a27cac`; receipt de docs `PASS_INSTALLED_FINAL_STATE` SHA `cccbdf750f2b8d74d710aec746e98d86b0fcc9c9bc908e88211007d0263b55a5`. El canario CH004 tiene receipt `PASS_PHYSICAL_REVIEW_VIDEO_QC` SHA `905ed43a5f4f994a77dee17412cfb814c77db36cfc303efb43d428b0e6359d2a` y MP4 SHA `3512c66b6876235c3424e7c8dc2c2e83feb28b2af2ac6c958694f32dd1697c66`. `human_review=PENDING`; no equivale a aprobación humana final. No repetir instalación, tests ni canario mientras los pins estén iguales.

## H2 — Route facade común GUI/CLI

H2 resolver H2 V1 y E1 service están fijados y sin cambios. Verificación en snapshot: 13/13 pins agregados; `prepare_family_route()` real en GUI/CLI, paridad semántica PASS para Challenge (3 pins), Loop (6 pins), Drill (4 pins). La propuesta conecta ambos callers con el facade, persiste dos route plans y un recibo de paridad, y hace del resultado H2 un gate del `PASS` global de GUI/CLI.

Los dos archivos `main.py` y `c11e_production_cli.py` son reemplazos de rutas existentes y requieren aprobación SHA-bound independiente. Este paquete sólo valida; no aplica.

## Secuencia de gates

1. **H1** — R4.2 instalado y canario físico ejecutado; revisión humana del canario todavía pendiente. No reabrir sin drift.
2. **H2** — completar la conexión de route facade común; validar primero en checkout activo y autorizar únicamente los dos reemplazos por sus hashes. Mantener el servicio E1 y resolver H2 intactos. Estado candidato `PREPARE_ONLY`.
3. **H3** — Challenge seis filas con factory C existente y su propia autorización de ejecución por familia/candidato.
4. **H4** — Loop/Drill con los adapters existentes; mantener LSEQ directo para Loop y Godot/QImage para Drill; sin Media Foundation.
5. **H5** — D3/música/mux en scope independiente, no inferido de H1/H2.
6. **H6** — Smoke18 18/18 y revisión humana; conservar 306 PNG ya aceptadas, sin repetirlas si no hay drift.
7. **H7** — Matrix101/E8/cutover sólo tras aceptación y autoridad correspondiente.

## Bloqueos D9 que se mantienen

CHVIS212 es builder `PREPARE_ONLY`, no ejecutor. Siguen sin resolverse el route PCM-free para las seis capturas Challenge, argv/procesos exactos de FFmpeg/FFprobe, excepción de gobernanza y one-shot D9 con hashes finales. No ejecutar D9 ni G5 por inferencia de esta aprobación H2. No usar CHVIS213: fue descartado (no es parte de la snapshot y su capturador paralelo está excluido por la arquitectura).

## Invariantes

- C11-C freeze, D4.8 V2, Matrix V5, P14/G4 manifest y recibos permanecen inmutables.
- No tocar `GeneradorMaestro.gd`, `Main.tscn`, `AGENTS.md`, `CONTINUE.md`.
- No reejecutar auditorías aceptadas H2/H3/H4/L4, G4, 306 PNG, Drill WAV o Loop WAV si no hay drift.
- ZIP es evidencia/entrega, nunca extract-over-checkout. Aplicar directamente sólo en checkout activo tras aprobación exacta.
- `COMMITS=OPERATOR_MANAGED`; no usar Git/HEAD/status/branch.
- Autoridad release permanece `NONE`.
