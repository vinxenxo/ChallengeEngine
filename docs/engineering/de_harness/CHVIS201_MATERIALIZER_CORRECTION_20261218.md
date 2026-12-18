# CHVIS201 — corrección del materializador V2

Fecha: 2026-12-18

## Causa raíz

El materializador CHVIS201 V1 codificó el pin SHA-256 de D4.8 R1V V2 con 63 caracteres: omitió una `d` después de `ca28`. El checkout del operador y el snapshot base del 2026-12-14 contienen los mismos 12.996 bytes y el hash íntegro de 64 caracteres:

`0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`

El pin C11C Freeze coincidía. El bloqueo sucedió en ValidateOnly/Apply antes de crear archivos; no se modificaron anclas ni payloads en el checkout. No se debe cambiar D4.8 para acomodar el error del instalador.

## Corrección V2

- Se corrige únicamente el digest hardcodeado del ancla D4.8.
- Se añade comprobación de formato SHA-256 (exactamente 64 caracteres hexadecimales) para todos los pins antes de validarlos contra el checkout.
- Se corrige en el README el comando de pruebas a `python -m unittest discover -s tests\c11e -p test_chvis201_drill_region_compat.py -v`.
- Se mantiene el ZIP funcional CHVIS201, mismo runner, mismo manifest de ejecución, mismo P14, mismo run `CH201_8E3A29C7F1044BD08C2F61A9B7D5E403`, mismo scope y mismas aprobaciones. No se regeneran escenarios, semillas, argumentos, capturas, editorial ni composición.
- Modo ADD_ONLY, dos pasadas directas sobre checkout activo, runtime no iniciado por el materializador.

## Restricciones

C11C Freeze y D4.8 R1V V2 siguen protegidos e inmutables. No reejecutar CHVIS200, Challenge ni Loop. No borrar `v15`; `v16` se crea solo por la ejecución CHVIS201. No G5, audio, FFprobe, mux, encode, dispatch ni release.
