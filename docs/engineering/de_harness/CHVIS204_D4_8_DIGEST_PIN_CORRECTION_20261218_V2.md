# CHVIS204 V2 — corrección del digest protegido D4.8

Fecha: 2026-12-18.

## Incidente V1

El materializador `APPLY_SMOKE18_CHVIS204_SUCCESSOR_V1.py` contenía para `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` el valor de 63 caracteres:

`<valor truncado a 63 caracteres>`

El checkout activo mostró el hash de 64 caracteres:

`0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`

La diferencia es una `d` omitida entre `ca28` y `dcd`. El C11C Freeze SHA coincidió. CHVIS204 V1 paró en `live(root)` antes de escribir payloads, por lo que su prueba no quedó instalada y `unittest discover` produjo `NO TESTS RAN`. Ningún ancla fue modificada.

## Corrección V2

El materializador V2 fija el valor correcto, exige 64 caracteres hexadecimales para todos los pins protegidos y compara el valor D4.8 del manifiesto de ejecución con el mismo literal verificado. El prompt Master Handover V65 corrige la variante de 65 caracteres que aparecía en V64. No se toca el JSON D4.8, el manifiesto G4, el runner, P14, run ID, escenarios, semillas, argumentos, capturas, editorial ni composición.

## Estado y próximo gate

ValidateOnly y Apply V2 deben ejecutarse directamente en el checkout activo. Solo después de que pasen ValidateOnly, Apply 1, Apply 2 y los tests instalados debe ejecutarse `--preflight-only`. El runtime one-shot queda prohibido hasta preflight PASS. Si preflight pasa, el mismo P14 CHVIS204 autoriza el intento único de Drill con STOP_FIRST_FAILURE_NO_RETRY.

No borrar raíces anteriores ni volver a ejecutar Challenge/Loop. No G5/audio, FFprobe, mux, encode, dispatch ni release.
