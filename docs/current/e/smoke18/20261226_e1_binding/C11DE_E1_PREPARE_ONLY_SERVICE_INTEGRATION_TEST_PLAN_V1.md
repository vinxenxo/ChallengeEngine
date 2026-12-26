# C11-E PREPARE_ONLY service integration test plan V1

## 1. Objetivo exacto

Ejercitar el E1 service instalado como módulo Python en un proceso de prueba separado para comprobar su integración interna con el binding helper versionado, limitado a `PREPARE_ONLY_NOT_DISPATCHED`.

No es prueba end-to-end. No ejecuta la GUI, el CLI, el renderer ni un adaptador de familia.

## 2. Prerrequisitos y pins

Revalidar antes de importar:

- `c11c-suite/c11c-producer/c11e_production_service.py` SHA-256 `9a104d03e8d1fc62240430f080d73815330bee0d7bc001d367cc1879c2f6cfa7`.
- `tools/c11d/e6/c11de_e1_family_adapter_binding_v1.py` SHA-256 `fe533734fc118efbbcaec18a2c26578ab66a2683c2de5521efb904a273c0b37f`.
- Los 12 pins protegidos H4 y el recibo de auditoría estática vigente.
- Python `3.13.14` fijado por el operador.

El harness, fixtures, logs y recibos se ubicarán fuera del checkout, por ejemplo bajo `Downloads\E1B1_SERVICE_TESTS\<run-id>`.

## 3. Modo de prueba

- Importar únicamente el E1 service por ruta exacta y tras comprobar el SHA.
- Usar `resolver_module` inyectado para que la prueba no tenga que cargar el resolver D9 real.
- Usar fixtures deterministicos para las funciones de construcción de contrato musical y los límites de preparación Loop/Drill que no están bajo prueba en este ensayo.
- Mantener la función real `_load_family_adapter_binding_module`, la comprobación SHA del helper, `build_family_adapter_binding`, `validate_family_adapter_binding` y `validate_c11e_production_intent`.
- El helper real debe verificar los source pins vivos de las rutas Challenge/Loop/Drill. No importar los archivos de los adaptadores.
- La fixture del resolver debe satisfacer el contrato exacto de `_assert_resolver_result` y devolver request/editorial/plan hashes deterministas.

## 4. Matriz mínima

| Caso | Entrada | Afirmaciones |
|---|---|---|
| C1 | Challenge + origin GUI | E1 intent válido; binding Challenge PREPARE_ONLY; `NOT_CONNECTED_E1` intacto |
| C2 | Mismo Challenge + origin CLI | Identidad semántica igual; origen se conserva; binding válido |
| C3 | Loop + origin TEST | Binding Loop; selector `family_id`; referencia de preparación sellada; no invocación |
| C4 | Drill + origin TEST | Binding Drill; selector `family_id`; no ejecutor mixto A/V |
| C5 | Paridad C1/C2 | `PASS_E1_GUI_CLI_FAMILY_BINDING_PARITY_PREPARE_ONLY` |
| C6 | Tamper del binding | Self-hash/validación rechaza modificación |
| C7 | Drift del helper | El pin del helper bloquea antes de usar código distinto |
| C8 | Authorization flags alterados | Fallo cerrado ante dispatch/renderer/audio/mux/media autorizados |

## 5. Guardas de proceso y filesystem

Antes de llamar E1:

- Instalar guardas que rechacen `subprocess.Popen`, `run`, `call`, `check_call`, `check_output` si fueran alcanzados.
- Rechazar imports de módulos de adaptadores H1, LSEQ, Drill E4C, launchers, renderer, D3, MovieWriter, muxers y wrappers multimedia.
- Mantener un request ID sintético reservado y comprobar que su `artifacts/production/c11e/<request_id>` no existe antes y después.
- Registrar el hash de un inventario pequeño de archivos de control antes y después; no recorrer ni escribir todo el checkout.
- Capturar los contadores de guardas; todos deben ser cero.

No crear logs, requests, outputs, receipts ni fixtures dentro del checkout.

## 6. Assertions finales obligatorias

Para cada familia:

- `intent.status == PREPARED_E1_NOT_DISPATCHED`.
- `intent.family_adapter.status == NOT_CONNECTED_E1`.
- `binding.status == FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED`.
- `binding.adapter.entrypoint_activation_status == DECLARATIVE_REFERENCE_ONLY_NOT_INVOKED`.
- `binding.adapter.family_binding_may_invoke_entrypoint == false`.
- `binding.governance.dispatch_authorized == false`.
- `adapter_invoked == false`, `renderer_dispatch_invoked == false`, `godot_invoked == false`, `ffmpeg_invoked == false`, `ffprobe_invoked == false`, `d3_invoked == false`, `audio_generated == false`, `mux_invoked == false`, `media_created == false`.
- `release_authority == NONE`; `d4_8 == BLOCKED`.
- `validate_c11e_production_intent` y `validate_family_adapter_binding` pasan.
- `validate_c11e_family_adapter_binding_gui_cli_parity` pasa para el par semántico GUI/CLI.

## 7. Fuera de alcance

- Ejecutar `main()` del CLI: queda para una fase independiente.
- Iniciar Qt/Producer GUI o invocar `_run_d9_universal_plan`: fuera de alcance; dicho handler escribe evidencia y lanza los CLIs D9 y E1 como subprocesos.
- Invocar cualquier `prepare_entrypoint` de familia.
- Cargar H1, LSEQ o E4C como módulos ejecutables.
- Godot, FFmpeg, FFprobe, audio, mux, captura, MP4, D9, G5, renderer o release.

## 8. Resultado esperado

Un recibo externo con resultado `PASS_E1_SERVICE_PREPARE_ONLY_INTEGRATION`, cuatro casos de familia/origen, paridad GUI/CLI semántica, ocho assertions de guardia y contadores de procesos/adaptadores/media en cero. Un fallo detiene la secuencia; no se reintenta con pins relajados.

Este test requiere autorización específica del operador para importar y llamar E1 service. La autorización de instalación E1B1 V2 no cubre este ensayo dinámico.
