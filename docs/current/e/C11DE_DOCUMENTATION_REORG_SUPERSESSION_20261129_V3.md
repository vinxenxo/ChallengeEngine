# Supersesión de las propuestas documentales V1 y V2 — V3

## Resultado de los Plan anteriores

- V1 reportó un único hit, hacia V228. Su escáner ejecutaba `break` después de encontrar la primera coincidencia por archivo, por lo que omitía otras referencias dentro del mismo recibo.
- V2 corrigió el escaneo para enumerar todas las coincidencias. Tras retener V228, informó cuatro referencias adicionales en el mismo recibo histórico de instalación QImage Recovery V6: Roadmap V133, First Prompt V123, Master Handover V33 y Next Window Start Prompt V233.
- Ambos Plan fallaron antes de escribir. No se debe interpretar la diferencia de 1 a 4 como cuatro recibos diferentes ni como un cambio del checkout; son cuatro matches adicionales del mismo recibo.

## Allowlist V3

- V1: 187 candidatos.
- V2: 186 candidatos + V228 retenido.
- V3: 182 candidatos + cinco documentos retenidos (V228, V133, V123, V33 y V233).

V3 no debilita el escáner. Conserva explícitamente todos los documentos citados en el recibo y vuelve a examinar de forma exhaustiva las referencias a los 182 candidatos restantes. Cualquier hit nuevo vuelve a bloquear el proceso.

No ejecutar Apply V1 ni V2. V3 requiere un Plan vivo independiente y aprobación explícita por SHA del manifiesto V3.
