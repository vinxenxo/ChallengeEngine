# Smoke18 Loop D — verificación tipográfica estática V2

**Resultado:** `PASS_STATIC_GLYPH_COVERAGE_AND_ADVANCE_WIDTH_ONLY`  
**Canvas candidato:** 720×1280 · **bandas D:** 720×192 · **cajas candidatas:** 648 px de ancho.  
**Fuente de verdad:** los dos ficheros de fuente incluidos en el snapshot de checkout 08-12-2026.

## Ficheros de fuente fijados

| Fuente | Bytes | SHA-256 | Cobertura de los caracteres candidatos |
|---|---:|---|---|
| `assets/fonts/Inter-Bold.otf` | 631.880 | `9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d` | Completa |
| `assets/fonts/NotoSansMono-Regular.ttf` | 510.612 | `6b692c4b6d15ccf59f1c1fe8d11cb8a92f51960f3e9f1f523781755a3af7e29f` | Completa |

La medición se realizó con Pillow 12.3.0, FreeType y RAQM disponible, usando `getlength` y `getbbox` a 15 px. No se dibujó texto en una imagen ni se creó ningún píxel o QImage.

## Métricas de los tres campos

| Campo | Texto de fixture | Fuente | Avance medido | Caja | Ocupación |
|---|---|---|---:|---:|---:|
| Título | `E6 · BUCLE EN PRUEBA` | Inter Bold | 168,96875 px | 648 px | 26,1 % |
| Subtítulo | `SECUENCIA VISUAL EN PRUEBA` | Inter Bold | 235,67188 px | 648 px | 36,4 % |
| CTA | `REPETIR BUCLE` | Noto Sans Mono Regular | 117,0 px | 648 px | 18,1 % |

Los tres valores caben en una línea según el avance horizontal RAQM/FreeType. La medición confirma cobertura de todos los code points, incluido `·`.

## Geometría de coexistencia

- Título: banda superior, caja x=36, y=0, 648×92 px; fuente 15 px, line-height 19 px.
- Subtítulo: banda superior, caja x=36, y=100, 648×92 px; fuente 15 px, line-height 19 px.
- CTA: banda inferior, caja x=36, y=1151, 648×66 px; fuente 15 px, line-height 22 px.
- Viewport C11-C preservado: x=108, y=192, 504×896 px.
- El viewport y las cajas D están separados; no se propone superponer copy sobre el encabezado/pie nativo C11-C.

## Límites

Esto es únicamente evidencia de cobertura de glifos y avance tipográfico con Pillow/RAQM. No demuestra el shaping exacto de Godot, el raster final, contraste, legibilidad humana, aliasing ni visibilidad en un render. El copy sigue siendo fixture de QA, no copy comercial final. La propiedad editorial continúa `HOLD_UNCHANGED`; `field_visibility_window=NOT_APPROVED_NOT_BOUND`; campos visibles del renderer 0; `text_draw=false`. Cualquier enlace de campos al renderer necesita su propia adjudicación de ownership y autorización G4/TEST_ONLY.
