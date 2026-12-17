# CHVIS193 successor prepare-only overlay — operador

**Estado:** P13 18/18 vinculaciones aprobadas (runtime retenido); P14 nuevo pendiente; no lanzar G4 todavía.

## Propósito

Instalar solo el sucesor limpio del guard de versión Challenge. CHVIS192 y CHVIS191 quedan preservados. No reconstruye Smoke18 ni repite G0/G1/G2/Drill E4C/G3/D-only.

## Artefactos que añade

- Controller/scene CHVIS193, runner G4 CHVIS193, plan y 18 nuevos descriptores/candidatos/approvals.
- P13 register 18/18 exacto; runtime held.
- G4 manifest prepare-only y P14 pending. No contiene manifest final ni P14 binding.
- Probe headless de identidad Godot y tests Python 3.13.
- Master handover, continuation master prompt, first prompt, next-window start prompt, roadmap, phase state, evidence ledger, RCA y D+E compliance.

## Secuencia

1. Descargar ZIP + sidecar e instalador + sidecar a `Downloads`.
2. Ejecutar solo `-ValidateOnly` y comprobar el status exacto de no-escritura.
3. Ejecutar Apply 1 y Apply 2 directamente sobre `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` (mismo ZIP/installer).
4. Ejecutar tests nuevos, P13 preflight y el probe headless. Este probe solo imprime datos de versión; no abre una escena, no crea pixels, no consume el marcador G4 ni altera el checkout.
5. No ejecutar `--execute`: el P14 nuevo está pendiente.

## Versión Godot

Se valida `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`; hash Git empieza por `a13da4feb`; SHA-256 del ejecutable `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. El campo `Engine.get_version_info().string` se registra como diagnóstico solamente.

## Scope G4 propuesto

18 filas (6 Challenge + 6 Loop + 6 Drill), 8.370 composiciones, 306 PNG, concurrencia 1, `STOP_FIRST_FAILURE`, 180 s por Challenge. Música y editoriales existentes quedan preservadas; no se decodifica ni genera audio. G5 necesita autorización separada.
