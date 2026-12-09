---
name: heart-puzzle-sublimation
description: Crea arte de 197 x 195 mm para sublimar rompecabezas corazón sobre una pieza física de 195 x 195 mm.
---

# Sublimación de rompecabezas corazón

## Activation Contract

Activa este skill para crear o adaptar arte plano destinado al rompecabezas corazón de 195 x 195 mm. Carga las [reglas geométricas](../../standards/heart-puzzle-sublimation-rules.md), el [workflow](../../../workflows/tribe/heart-puzzle-sublimation.md) y el [QA](../../templates/heart-puzzle-sublimation-qa.md).

## Hard Rules

- Conserva la geometría física canónica v2: 195 x 195 mm, entrante superior de 9.2 mm, ancho máximo de 195 mm aproximadamente a 62 mm desde arriba y ancho de 108.4 mm a 45 mm desde la punta inferior.
- Produce el arte de sublimación a **197 x 195 mm**: 2 mm adicionales en el ancho total, centrados como 1 mm por lado. No cambies la altura.
- Mantén rostros, texto, logos y detalles críticos dentro de la silueta física de 195 x 195 mm. Usa la extensión lateral solo para fondo y elementos recortables.
- No estires referencias para llenar el corazón; reencuadra, extiende el fondo o recompón sin deformar sujetos.
- No inventes líneas internas de piezas, sangrado vertical, marcas de corte ni plantilla del proveedor. No muestres guías en el arte final.

## Decision Gates

| Situación | Acción |
|---|---|
| Arte nuevo | Compón directamente con la silueta de 197 x 195 mm. |
| Adaptar referencia | Analiza, reencuadra y extiende solo fondos o zonas recortables. |
| Plantilla del proveedor disponible | Compárala con la geometría guardada y prioriza medidas confirmadas. |
| Producción sin prueba física | Entrega DRAFT; no declares PRINT_READY. |

## Execution Steps

1. Recoge temática, texto exacto, referencias y tipo de fondo.
2. Usa [la plantilla con extensión](assets/heart-artwork-197x195.svg) y conserva [el contorno físico](assets/heart-trim-195x195.svg) como zona segura.
3. Genera o edita el arte, manteniendo el foco visual dentro del corazón físico.
4. Verifica geometría, orientación, texto, resolución efectiva y ausencia de guías visibles.
5. Muestra y entrega el archivo real con estado DRAFT/PRINT_READY justificado.

## Output Contract

Entrega arte visible y descargable de 197 x 195 mm, dimensiones reales en píxeles, fondo declarado y estado de producción. Indica que los 2 mm extra son horizontales y totales.

## References

- [Reglas geométricas](../../standards/heart-puzzle-sublimation-rules.md)
- [Workflow](../../../workflows/tribe/heart-puzzle-sublimation.md)
- [Checklist QA](../../templates/heart-puzzle-sublimation-qa.md)
- [Contorno físico](assets/heart-trim-195x195.svg)
- [Plantilla de arte](assets/heart-artwork-197x195.svg)
