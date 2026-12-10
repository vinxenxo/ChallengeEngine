# E6-L-06 — reconciliación de linaje musical nativo LOOP22

**Estado documental:** `PASS_METADATA_LINEAGE; ACTIVE_CHECKOUT_NATIVE_WAV_REHASH_REQUIRED`  
**Fila:** `E6-L-06` — `geometric_waves/interference_plane`  
**Ejecución histórica:** `L22_191801_27ABF3`  
**Gameplay seed:** `100002` · **Music seed:** `500002` · **Perfil:** `CIRCUIT_PULSE` · **Familia:** `C11C_FAMILY_MUSIC_V4`.

## Evidencia cruzada

La revisión V3.1 había quedado en pendiente porque su scanner omitió el `loop22_av_report.json` de 992.067 bytes. El snapshot nuevo contiene el informe completo y el run manifest/receipt del mismo run. Los tres archivos cruzan sus hashes y el mismo `run_id`.

El run manifest contiene exactamente los trabajos R02 A/B para `c11c_geometric_waves_v1`, `interference_plane`, gameplay seed 100002 y music seed 500002. En cada entrada correspondiente del AV report, `audio.commands.music` invoca `C11CSafeAmbient.py`, dirige el output al WAV nativo A/B exacto y pasa `500002`, `3` ciclos, `23.0` segundos, `geometric`, `loop` e `interference_plane`. El mismo registro declara `music_profile_id=CIRCUIT_PULSE` y un WAV de 44.1 kHz, estéreo, PCM 16-bit, 1.014.300 frames y 23 segundos.

`geometric.zip` aporta además los archivos authoring y manifest de ambos R02: ambos confirman `FAMILY_MUSIC_V4`, `CIRCUIT_PULSE`, seed 100002, gramática `interference_plane`, 690 frames, 30 fps y duración 23 s. El modo `sound_enabled=false` de la captura visual corresponde al clip fuente sin audio; no invalida el WAV de música generado por separado a través de `C11CSafeAmbient.py`.

## Identidad de las fuentes WAV

| Repetición | Ruta relativa | Bytes | SHA-256 esperado |
|---|---|---:|---|
| A | `native_audio/geometric/A/L22_191801_27ABF3_R02_A_native_44100.wav` | 4.057.244 | `8f3c5276ad21cc6fb28f75cdab14fbc2877262b841348496a792eb900df6f874` |
| B | `native_audio/geometric/B/L22_191801_27ABF3_R02_B_native_44100.wav` | 4.057.244 | `8f3c5276ad21cc6fb28f75cdab14fbc2877262b841348496a792eb900df6f874` |

PCM content digest recorded historically: `235417d1a1a24e6b9d5d40dd1fbb637fd2512d069a47134a545fa21723442e1b`. The uploaded snapshot's media inventory records the same byte count and file hash, but does not embed these WAV payloads. The V4 one-shot therefore rehashes both exact active-checkout payloads and reads only the RIFF/fmt/data headers. It seeks over sample data and does not decode or play audio.

## Separation of assets and canonical input

- `native_audio` is the original family-native WAV candidate.
- `delivery_pcm` at 48 kHz is the resampled downstream output; its separate identical A/B hash does not make it the original generator output.
- Historical MP4/AAC is not extracted or re-used.
- Smoke18 Visual Loop remains `LSEQ_DIRECT_CAPTURE`; neither the native WAV nor historical MP4 is a visual input.

## Disposition

The documentary linkage is now complete. Active checkout file identity is confirmed only when V4 reports both WAV paths `PASS_FILE_HASH_AND_RIFF_HEADER_NO_DECODE`. This does not grant E6 row acceptance, human review, render, audio decode, playback, generation or mux. Existing historical human listening/visual review is reused rather than repeated. `E6_ACCEPTED` remains `0/18` until independent row predicates are adjudicated.
