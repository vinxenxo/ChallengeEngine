# C11E NEXT WINDOW START PROMPT V292 — 18-12-2026
## Objetivo: instalar CHVIS205 y validar el punto de continuidad Smoke18

### Contexto cerrado
El baseline nuevo ya está en Biblioteca:
`ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip`
SHA-256 `eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`

Smoke18 G4 está aceptado:
- Receipt `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`
- Manifest `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`
- Challenge 18/18 captures, 117 pairs, 234 PNG, reuso read-only.
- Loop 6/6, 3990 frames, 18 PNG; reuso read-only.
- Drill 6/6, 4380 frames, 54 PNG; seis FFmpeg video-only invocations.
- 8370 Loop+Drill compositions; 306 review PNG; 18 row receipts.
- Human review accepted by operator statement on 18-Dec.
No repetir G4 ni pedir otra revisión humana.

### Paso 1 — validar el instalador CHVIS205 (PowerShell 5.1)

Descargar al directorio Downloads los dos artefactos del paquete CHVIS205 entregados por ChatGPT:
- `SMOKE18_CHVIS205_EDITOR_LAYOUT_MUSIC_ADD_ONLY_V1.zip`
- `INSTALL_SMOKE18_CHVIS205_EDITOR_LAYOUT_MUSIC_ADD_ONLY_V1.ps1`

Ejecutar en el checkout activo:
```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Zip = Join-Path $env:USERPROFILE 'Downloads\SMOKE18_CHVIS205_EDITOR_LAYOUT_MUSIC_ADD_ONLY_V1.zip'
$Installer = Join-Path $env:USERPROFILE 'Downloads\INSTALL_SMOKE18_CHVIS205_EDITOR_LAYOUT_MUSIC_ADD_ONLY_V1.ps1'

Set-Location $Project
$PSVersionTable.PSVersion
$Tokens = $null
$ParseErrors = $null
[void][System.Management.Automation.Language.Parser]::ParseFile($Installer,[ref]$Tokens,[ref]$ParseErrors)
if ($ParseErrors.Count -gt 0) { throw 'POWERSHELL_51_AST_PARSE_FAILED' }
POWERSHELL_51_AST_PARSE=PASS
& $Installer -PackageZip $Zip -ProjectRoot $Project -Mode ValidateOnly
& $Installer -PackageZip $Zip -ProjectRoot $Project -Mode Apply
& $Installer -PackageZip $Zip -ProjectRoot $Project -Mode Apply
```

La primera llamada ValidateOnly debe escribir 0 bytes. Apply 1 añade solo archivos ausentes. Apply 2 debe reportar 0 nuevos y todos idénticos. Si un destino colisiona con contenido diferente, si un source pin difiere, o si aparece una ruta fuera del checkout, detenerse sin intentar sobrescribir ni borrar.

### Paso 2 — tests y preflight de solo lectura

```powershell
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
& $Python tests\c11d\e6\test_smoke18_editor_layout_music_preflight_chvis205_v1.py -v
& $Python tools\c11d\e6\c11e_smoke18_editor_layout_music_preflight_chvis205_v1.py --project-root $Project
```

Markers esperados:
```text
CHVIS205_BASELINE_RECONCILIATION=PASS
G4_RECEIPT=PASS
ROW_RECEIPTS=18/18
HUMAN_REVIEW=OPERATOR_ATTESTED_306_PNG
EDITOR_LAYOUT_BASELINE=PASS
G5_PARAMETER_GATE=BLOCKED_PENDING_OPERATOR_DECISIONS
G5_EXECUTION=NOT_AUTHORIZED_NOT_RUN
PROJECT_WRITES=0
GODOT=0; QIMAGE=0; D3=0; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; VIDEO_ENCODE=0; DISPATCH=0
CHVIS205_PREFLIGHT=PASS_STATIC_PREPARE_ONLY_G5_BLOCKED
```

El preflight PASS indica que el baseline y los contratos estáticos coinciden, no que G5 esté listo ni que se haya ejecutado.

### Paso 3 — única decisión pendiente que debe tratarse

Consulta `docs/current/e/smoke18/20261218/C11E_SMOKE18_MUSIC_OPERATOR_DECISION_TEMPLATE_20261218_V1.json`.

Las seis filas Challenge todavía tienen:
- `tempo_bpm=null`
- `music_duration_seconds=null`
- duración de origen 9,10,15,7,9,10 segundos a 60 fps, que no implica duración de música.

Solicita al operador BPM (global o por selector) y política de duración musical (igualar origen o regla explícita alternativa), y confirma variation index 0 solo si no existe autorización previa explícita. No adoptes 104 BPM ni 4 s por los defaults del CLI. No uses duración de juego como duración musical sin decisión expresa.

### Paso 4 — no lanzar G5

En esta ventana:
- crea el registro de decisiones versionado;
- elabora el G5 prepare-only manifest, outputs y QA;
- ejecuta solamente preflight G5 cuando todos los campos estén completos;
- presenta el SHA exacto del manifiesto y los efectos del one-shot;
- espera aprobación expresa y ligada a ese hash antes de ejecutar.

No ejecutar D3, audio, FFprobe, mux o encode con CHVIS205. G4 P14 no autoriza G5. Sin G5 manifest/approval no se consume ningún nuevo one-shot.

### Límites del proyecto
No Git/HEAD/status; no clone/checkout copy; no snapshot extraction; strict ADD_ONLY. No tocar C11-C, D4.8 V2, Matrix V5, D9.10, D-only compositor V3, gameplay seeds, timeline/RNG, ni WAV fuente. No reabrir auditorías ya aceptadas.
