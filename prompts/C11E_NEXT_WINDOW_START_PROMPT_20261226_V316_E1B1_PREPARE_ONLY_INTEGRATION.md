# C11E Next Window Start Prompt V316 — E1 PREPARE_ONLY integration

## Lee primero

`docs/current/e/C11E_MASTER_HANDOVER_20261226_V91_E1B1_POSTINSTALL_CLOSEOUT.md`

## Hechos comprobados

La instalación E1B1 V2 y su auditoría estática posterior están cerradas. 35/35 destinos, 12/12 pins protegidos, 3/3 backups y 65/65 controles estáticos PASS en Windows/Python 3.13.14. Los seis módulos se analizaron por AST/compile-in-memory; no se importó ni ejecutó ninguno durante esa auditoría.

## Objetivo siguiente

Desarrollar la prueba dinámica más estrecha posible del E1 service instalado, en proceso aislado, PREPARE_ONLY. El servicio debe generar y validar bindings para Challenge/Loop/Drill, conservar el intent sellado `NOT_CONNECTED_E1` y producir paridad semántica entre dos origins GUI/CLI.

## Prohibiciones

No iniciar Qt/Producer GUI. No ejecutar CLI `main()`. No invocar `_run_d9_universal_plan`; este handler escribe evidencias y lanza dos subprocesos CLI. No importar adaptadores, launchers, renderer, MovieWriter, D3 ni módulos multimedia. No escribir en checkout. No crear output-root de producción. No ejecutar Godot, FFmpeg, FFprobe, audio, mux, captura, D9 o G5.

## Autorización

La autorización anterior cubría instalación. Antes del ensayo dinámico, obtener consentimiento explícito para importar y llamar el servicio E1 en una prueba PREPARE_ONLY aislada. Mantener todos los guardas de proceso/adaptador/media en cero.
