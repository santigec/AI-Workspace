---
name: heart-puzzle-sublimation
description: "Crea arte de sublimación para rompecabezas corazón de 197 x 195 mm sobre una pieza física de 195 x 195 mm."
---

# Rompecabezas corazón en AI-Workspace

## Activation Contract

Activa este acceso para pedidos de sublimación de rompecabezas con forma de corazón.

## Hard Rules

- Lee y aplica el [skill de dominio](../../../tribe/skills/heart-puzzle-sublimation/SKILL.md) y todas sus referencias.
- Conserva la geometría física de 195 x 195 mm y entrega arte de 197 x 195 mm con 2 mm extra solo en el ancho total.
- Aplica tratamiento profesional de imagen central, fondo, marco, adornos y texto; la lógica visual de taza no sustituye la geometría del corazón.
- No deformes referencias ni inventes líneas internas de piezas o parámetros de producción.

## Decision Gates

| Pedido | Acción |
|---|---|
| Generación o adaptación | Sigue el flujo del skill de dominio. |
| Producción | Exige plantilla del proveedor y prueba física. |

## Execution Steps

1. Carga el skill de dominio.
2. Ejecuta su workflow y checklist QA.
3. Muestra el arte y declara sus dimensiones reales.

## Output Contract

Devuelve imagen visible, archivo descargable, medidas y estado de producción justificado.

## References

- [Skill de dominio](../../../tribe/skills/heart-puzzle-sublimation/SKILL.md)
