# Smoke18 P13 — registro de 18 aprobaciones individuales

**Estado:** `PASS_18_OF_18_INDIVIDUAL_P13_BINDINGS_APPROVED_RUNTIME_HELD`

El usuario aprobó expresamente los 18 candidatos exactos del dossier P13 como respuesta a la solicitud directa de vincular individualmente esas autorizaciones. Se genera un registro independiente por ordinal (001–018), cada uno enlazado a su descriptor, solicitud fuente pendiente, candidato completo, `argv` y token exactos.

## Identidad de la fuente

- Dossier: `SMOKE18_P13_CHALLENGE_AUTHORIZATION_REVIEW_V1_20261215.zip`
- SHA-256 ZIP: `c2c01ce91f30f6ae75f40e129e5a4bcd5c8abe0a1c60110d259c0582565388f6`
- SHA-256 del JSON candidato: `06665f74f16be44875e67304e835c1c38c967e076fed70154c76a57a919cf535`
- Registros individuales: 18/18

## Frontera de ejecución

Esta aprobación cierra la aprobación de candidatos P13 y su vinculación individual. **No equivale a P14 ni autoriza el lanzamiento de Godot.** Los 18 ficheros originales `AUTHORIZATION_REQUEST_*.json` siguen intactos y pendientes; no se han reemplazado ni activado. El controlador exige además que cada fichero de autorización de runtime esté en estado `APPROVED_ONE_SHOT_TEST_ONLY`, con sus sidecars y hashes coincidentes.

G4 continúa bloqueado hasta la autorización one-shot P14 y el cierre de las precondiciones técnicas del manifiesto. G5 permanece no autorizado; `E6_ACCEPTED=0/18`; `release_authority=NONE`. No se ha ejecutado Godot ni se han creado outputs.

## Destino de overlay

Añadir este directorio nuevo (sin sobrescribir los ficheros fuente):

`artifacts/tests/c11e/e6_challenge_visual_pixel_capture_p13_approval_records_v1/SMOKE18P13APPROVAL_20261215_C2C01CE9/`

Este ZIP es un overlay de evidencia ADD_ONLY, no un snapshot del checkout. No extraerlo encima del checkout completo.
