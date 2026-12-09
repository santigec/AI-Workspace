---
name: heart-puzzle-sublimation
description: Crea arte de 197 x 195 mm para sublimar rompecabezas corazón sobre una pieza física de 195 x 195 mm.
---

# Sublimación de rompecabezas corazón

## Activation Contract

Activa este skill para crear o adaptar arte plano destinado al rompecabezas corazón de 195 x 195 mm. Carga las [reglas geométricas](../../standards/heart-puzzle-sublimation-rules.md), la [composición profesional](references/professional-composition.md), el [workflow](../../../workflows/tribe/heart-puzzle-sublimation.md), los [principios de diseño](../../standards/design-principles.md), la [resiliencia](../../policies/non-blocking-generation.md) y el [QA](../../templates/heart-puzzle-sublimation-qa.md).

## Hard Rules

- Conserva la geometría física canónica v2: 195 x 195 mm, entrante superior de 9.2 mm, ancho máximo de 195 mm aproximadamente a 62 mm desde arriba y ancho de 108.4 mm a 45 mm desde la punta inferior.
- Produce el arte de sublimación a **197 x 195 mm**: 2 mm adicionales en el ancho total, centrados como 1 mm por lado. No cambies la altura.
- Mantén rostros, texto, logos y detalles críticos dentro de la silueta física de 195 x 195 mm. Usa la extensión lateral solo para fondo y elementos recortables.
- No estires referencias para llenar el corazón; reencuadra, extiende el fondo o recompón sin deformar sujetos.
- Clasifica cada imagen como original a preservar, contenido, estilo o fondo. Extrae sujetos solo cuando lo pida la composición; conserva identidad, proporciones, bordes naturales y tonos de piel.
- Integra imagen central, fondo, marco, adornos y texto como una sola composición profesional. No pegues una foto rectangular dentro del corazón ni dejes vacíos laterales sin intención.
- Hereda de `mug-sublimation` el tratamiento de referencias, fondos, acabados y entrega, pero nunca sus medidas ni su banda horizontal: la geometría del corazón siempre manda.
- No inventes líneas internas de piezas, sangrado vertical, marcas de corte ni plantilla del proveedor. No muestres guías en el arte final.

## Decision Gates

| Situación | Acción |
|---|---|
| Arte nuevo | Compón directamente con la silueta de 197 x 195 mm. |
| Foto completa relevante | Reencuadra proporcionalmente y conserva su ambiente; no extraigas por defecto. |
| Sujeto central con fondo descartable | Extrae con bordes limpios y crea un fondo integrado acorde al tema. |
| Captura o referencia comercial | Elimina UI, precio, cursor y elementos ajenos al arte. |
| Fondo transparent, solid o themed | Respeta el tipo solicitado; PNG no implica transparencia. |
| Plantilla del proveedor disponible | Compárala con la geometría guardada y prioriza medidas confirmadas. |
| Producción sin prueba física | Entrega DRAFT; no declares PRINT_READY. |

## Execution Steps

1. Recoge temática, texto exacto, referencias, estilo y tipo de fondo; no heredes datos de otros pedidos.
2. Clasifica las referencias y decide si preservar la foto completa, extraer el sujeto o crear arte nuevo.
3. Usa [la plantilla con extensión](assets/heart-artwork-197x195.svg) y conserva [el contorno físico](assets/heart-trim-195x195.svg) como zona segura.
4. Construye fondo, imagen central, marco, adornos y jerarquía tipográfica conforme a la [composición profesional](references/professional-composition.md).
5. Genera o edita el archivo real; inspecciona rostros, bordes, texto, continuidad del fondo y equilibrio dentro del corazón.
6. Verifica geometría, orientación, píxeles, fondo real y ausencia de guías; aplica QA y muestra el resultado.

## Output Contract

Entrega arte visible y descargable de 197 x 195 mm, dimensiones reales en píxeles, fondo declarado, tratamiento de la imagen central, adaptaciones realizadas y estado de producción. Indica que los 2 mm extra son horizontales y totales.

## References

- [Reglas geométricas](../../standards/heart-puzzle-sublimation-rules.md)
- [Composición profesional](references/professional-composition.md)
- [Workflow](../../../workflows/tribe/heart-puzzle-sublimation.md)
- [Checklist QA](../../templates/heart-puzzle-sublimation-qa.md)
- [Principios de diseño](../../standards/design-principles.md)
- [Generación no bloqueante](../../policies/non-blocking-generation.md)
- [Contorno físico](assets/heart-trim-195x195.svg)
- [Plantilla de arte](assets/heart-artwork-197x195.svg)
