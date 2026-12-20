# C11-E Next Window Start V298

Continuar desde R3 instalado (106/106 PASS) y el estado R4.1 investigado. R4.1 se instaló y pasó tests/ValidateOnly/PrepareOnly, pero el AST del launcher derivado reveló `DuplicateKeyInHashLiteral: color_range`. Causa: R3 ya define `color_range='tv'` en el manifiesto y R4.1 la duplica al añadir `video_profile`.

R4.2 ADD_ONLY contiene la corrección y un test de cardinalidad. Staging 21/21 PASS. Siguiente paso: instalar el bundle R4.2 en carpeta nueva, ejecutar 21 tests, ValidateOnly, PrepareOnly, AST PS5.1 de helpers y launcher derivado con rutas absolutas y comprobar hashes de los tres ejecutables.

No crear autorización R4.1 ni reusar su `required_approval_text`. No ejecutar runtime antes de AST limpio y revisión de frase R4.2. H1 es una canaria silenciosa CH004. Música audible requiere D3/G5 separada y autorización propia.

Mantener C11-C freeze, launcher C, D4.8 V2, 306 PNG y resultados E4B/E4C/E5 intactos. No editar `AGENTS.md` ni `CONTINUE.md`; no instalar CHVIS213.
