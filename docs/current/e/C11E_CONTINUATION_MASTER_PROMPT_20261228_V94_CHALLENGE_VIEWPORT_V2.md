# C11E Continuation Master Prompt V94 — Challenge Viewport V2 / E1 único owner

Continúa en el checkout activo `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Mantén direct active-checkout two-pass; no clones, no Git checks, no ZIP extract over checkout. ZIPs son evidencia/candidatos. `CONTINUE.md` no es proyecto. PowerShell 5.1 AST antes de cualquier runner. ADD_ONLY, SHA pins, recibos externos, idempotencia y path budget ≤220.

## Estado aceptado

H4 Challenge live static audit Windows del operador: 19/19 pins, 8/8 AST, 12/12 source assertions, 18/18 semantic assertions, cero writes/runtime/media. El closeout documental H4 informó seis documentos nuevos y cuatro pins protegidos PASS.

Viewport V1 fue 10/10 y 27/27 en Windows, pero NO usar como ruta visual Smoke18: omitía `--c11e-editorial-envelope`; el consumidor D de GeneradorMaestro solo se activa con ese argumento.

V2 está en `C11DE_H4_CHALLENGE_VIEWPORT_CAPTURE_CANDIDATE_V2.zip`, SHA `45e61243df0f49cf7b113f1c8788dac77a5af3e6129e8b2778dc1cb14ff46c79`. Builder local: 13/13 tests Python 3.13.5, 6/6 payloads, 33/33 pins en árbol sintético. Falta validación Windows del operador Python 3.13.14 sobre checkout vivo.

## Bloqueos no negociables

1. Los seis envelopes D R4.3 mantienen `player_name` y `challenge_label` en `BLOCKED_GEOMETRY_UNRESOLVED`. V2 falla cerrado. Resolver geometría y reemitir envelopes; no cambiar dispositions a mano.
2. R4.3 launcher sigue Movie Maker/AVI y mapeo candidate 60→30 `2*k`; no reutilizar. `2*k` no está adoptado.
3. E1 B1 instalado sigue PREPARE_ONLY; binding V1 apunta al PowerShell antiguo.
4. GUI mantiene Challenge `QProcess` + PowerShell; CLI sin dispatch Challenge. No crear un segundo owner.

## Primera tarea

Validar V2 como archivo ZIP fuera de checkout:
- SHA `45e61243df0f49cf7b113f1c8788dac77a5af3e6129e8b2778dc1cb14ff46c79`.
- `PYTHONDONTWRITEBYTECODE=1`.
- Python 3.13.14 `unittest discover` bajo `payload/tests/c11e` → 13/13.
- `validation/validate_candidate_v2.py --candidate-root ... --project-root $Project --check-project-pins` → payload 6/6, `SOURCE_PINS=33/33`, destinos ADD_ONLY nuevos/idénticos, cero replaces/writes.

Stop on any drift. No Godot compile, runtime or media.

## Siguiente línea de implementación

- H1 R4.4 PREPARE_ONLY: descriptor viewport PNG native 60fps, no PowerShell, C launcher, MovieWriter, 30fps/downsample ni 2*k. Consume fresh E1 intent/binding V2 + D envelopes con geometrías resueltas.
- E1 binding V2: selector variant_id, capture route `C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V2`, one E1 process owner, lock OS/inter-process exclusive, concurrency 1, runtime false.
- Un único coordinated candidate para E1 service + GUI + CLI + binding helper. E1 sole owner de Popen/lifecycle. GUI/CLI solo solicitan y consultan; no QProcess/subprocess adicional. Retirar o bloquear el antiguo Challenge QProcess en el mismo reemplazo. H2 V1 no se toca.
- Después: offline tests/preflight. Runtime solo con autorización one-shot separada y exacta.

Challenge frame sequence = 540 + 600 + 900 + 420 + 540 + 600 = 3,600 frames @60fps; viewport 540x960; una captura por selector compartida por A/B/C. Main.tscn y su timeline siguen siendo únicos. D consumer debe ver N frames y montar una vez.

Mantener audio/PCM, FFmpeg/FFprobe, mux, D9 runtime y G5 cerrados. No C++, GDExtension, MSVC, SCons, Godot-cpp ni MovieWriter personalizado. E6 0/18; release NONE.
