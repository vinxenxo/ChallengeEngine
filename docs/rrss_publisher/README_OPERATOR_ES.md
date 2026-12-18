# RRSS Publisher — Guía de arranque para el operador (ES)

## Propósito

Este overlay prepara una línea de trabajo paralela dentro del checkout ChallengeEngine. La implementación la realizará un agente IA con acceso a tu Windows; no es una modificación del generador ni una autorización para publicar vídeos reales.

## Archivos

- `RRSS_PUBLISHER_AI_AGENT_DOCS_OVERLAY_V1.zip`: documentación, contratos, ejemplos, ADRs y prompts.
- `INSTALL_RRSS_PUBLISHER_AI_AGENT_DOCS_OVERLAY_V1.ps1`: instalador ADD_ONLY con `ValidateOnly` y `Apply` idempotente.
- `RRSS_PUBLISHER_AI_AGENT_START_PROMPT_20261218_V1.md`: prompt de arranque M0.

## Instalación sobre el checkout activo

1. Descarga el ZIP y el instalador en `Downloads`.
2. Verifica sus SHA-256 contra el fichero `.sha256` suministrado.
3. Abre Windows PowerShell 5.1.
4. En PowerShell 5.1, parsea el instalador con el parser AST nativo antes de ejecutarlo:

   ```powershell
   $Tokens = $null
   $ParseErrors = $null
   [void][System.Management.Automation.Language.Parser]::ParseFile(
       $Installer, [ref]$Tokens, [ref]$ParseErrors
   )
   if ($ParseErrors.Count -gt 0) { $ParseErrors | Format-List; throw 'PS51_AST_PARSE_FAILED' }
   ```

5. Ejecuta el instalador primero con `-Mode ValidateOnly`, luego dos veces con `-Mode Apply`.
6. No extraigas el ZIP manualmente sobre el checkout.
7. Si aparece cualquier colisión o discrepancia, detente y conserva la salida completa.

El instalador solo crea archivos ausentes en estas rutas:

- `docs/rrss_publisher/**`
- `prompts/RRSS_PUBLISHER_AI_AGENT_MASTER_PROMPT_20261218_V1.md`
- `prompts/RRSS_PUBLISHER_AI_AGENT_START_PROMPT_20261218_V1.md`
- `services/rrss_publisher/**`

No sobrescribe. No elimina. No modifica C11-C, D+E, Smoke18 ni el generador.

## Arranque del agente IA

Abre una ventana/contexto nuevo en el agente que tenga acceso al checkout. Adjunta o referencia:

- `prompts/RRSS_PUBLISHER_AI_AGENT_MASTER_PROMPT_20261218_V1.md`
- `prompts/RRSS_PUBLISHER_AI_AGENT_START_PROMPT_20261218_V1.md`
- `docs/rrss_publisher/INDEX.md`

Primera instrucción: ejecutar exclusivamente M0 (reconciliación del checkout) sin código ni escrituras. El agente debe informar pins, colisiones y cualquier avance del checkout desde el baseline. No se autoriza saltar directamente a M1.

## Reglas para el trabajo posterior

- Hacer M1–M4 offline con fake adapters y datos sintéticos.
- No conectar cuentas reales, usar OAuth real ni publicar sin autorización específica posterior.
- TikTok API permanece deshabilitada; V1 entrega un paquete de publicación manual.
- No integrar el publisher con el generador. La importación V1 es explícita por CLI.
- No procesar `REVIEW_720`, Smoke18, G4, PNG de revisión, test assets ni vídeos sin elegibilidad de distribución.
- Los datos de runtime, secretos y media se almacenan fuera del checkout.

## Hito de entrega por agente

Cada hito debe incluir: archivos modificados, hashes, pruebas ejecutadas/resultado, pruebas no ejecutadas, side effects, cero o número de llamadas de red, decisiones pendientes y estado de autorización de publicación. Usar `29_AGENT_MILESTONE_REPORT_TEMPLATE.md`.
