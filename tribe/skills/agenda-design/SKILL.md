---
name: agenda-design
description: Diseña agendas, planners, calendarios, guardas, notas, etiquetas e interiores temáticos, vibrantes, funcionales y verificables.
---

# Agenda Design

## Activation Contract

Usa este skill para generar o adaptar agendas, planners, calendarios, hojas de datos, actividades, cuadrículas y etiquetas. Recibe temática, referencias, nombre o textos exactos, años y parámetros de impresión. Si faltan años, usa la fecha del pedido en Ecuador: actual y siguiente, excepto en diciembre, cuando se usan los dos siguientes. Conserva los años de una colección iniciada salvo corrección.

## Hard Rules

- Colección: 01–04 cubiertas y guardas, 05 Datos Importantes, 06–07 calendarios, 08 cuadrícula, 09 Notas importantes, 10–11 etiquetas de 205 × 165 y 205 × 95 mm. A4 vertical por defecto; admite A3, A5 y medidas personalizadas. Opcionales: 12 lateral de 205 × 65 o 62 mm de alto y hoja de Actividades.
- Mantén 05–09 y actividades con base blanca pura (#FFFFFF), pero visualmente RICA. Bajo consumo no significa minimalismo vacío.
- Deriva de las referencias una gramática común: paleta, lettering, motivos, marco, ilustración y componentes. Aplícala a TODAS las páginas.
- Integra al menos tres capas temáticas por interior funcional: cabecera expresiva, estructura funcional tematizada y marco, pie o acento distribuido.
- Usa generación visual para ilustraciones, lettering, marcos, iconos y texturas. Compón nombres, campos, tablas, cuadrículas y fechas con herramientas deterministas.
- Calcula calendarios con biblioteca de fechas; lunes primero por defecto. No inventes feriados.
- Nunca imprimas la palabra «agenda». Mantén las respuestas de Datos vacías; el nombre artístico en cabecera y marca no rellena campos. Conserva nombre y acentos exactos donde sí se personaliza.
- Rehaz cualquier página genérica, vacía o resuelta con título plano, miniatura aislada y líneas sueltas.
- No declares `PRINT_READY` sin verificar arte real, resolución efectiva, márgenes, sangrado, encuadernación y color.
- Guarda pedidos, imágenes y datos personales fuera de Git; `design-runs/` permanece local e ignorado. Versiona solamente skills, reglas y conocimiento portable, sin bases SQLite ni archivos pesados.

## Decision Gates

| Condición | Acción |
| --- | --- |
| Prueba, revisión o continuación | Produce solo la pieza activa. Espera aprobación antes de avanzar. |
| Colección completa solicitada sin pausas | Genera el conjunto, no una lámina de muestra. |
| Réplica o corrección | Preserva lo aprobado. Para otro cliente crea una carpeta nueva sin datos del anterior. |
| Referencia vibrante o pedido “vibrante” | Usa perfil `vibrant`: lettering protagonista, marco ilustrado, iconografía, color intenso y personaje integrado. |
| Sin intensidad indicada | Usa `balanced-vibrant`; evita plantillas corporativas austeras. |
| Zona de escritura | Conserva blanco útil y baja opacidad interior; concentra saturación en perímetro, títulos y divisores. |
| Captura con UI o mockup | Extrae solo lenguaje visual; no copies interfaz, guías, precio ni marcas de producción. |
| Calendario o tabla | Genera estructura y texto con código; usa recursos visuales solo como capas decorativas. |

## Execution Steps

1. Lee la [guía de producción](references/produccion.md) y el [flujo](../../../workflows/tribe/agenda-design.md). Valida pedido con [schema](../../schemas/agenda-order.schema.json) y [especificaciones](../../knowledge/agenda-specs.json).
2. Clasifica referencias como contenido, distribución, estilo o fondo; registra la identidad de portada en ficha.json.
3. Define un mapa decorativo por pieza usando [interiores vibrantes](references/vibrant-interiors.md).
4. Genera o edita los recursos temáticos. Usa scripts/produccion.py para 05–09 y revisión técnica. Los sustitutos genéricos solo sirven para borradores.
5. Renderiza cada pieza y la vista conjunta. Evalúa páginas individualmente al 100 %, no solo como miniaturas.
6. Aplica [reglas visuales](../../standards/agenda-design-rules.md) y completa el [QA](../../templates/agenda-qa.md).

## Output Contract

Entrega piezas separadas, PDF con medidas físicas cuando corresponda, PNG de revisión, vista conjunta, inventario, resolución efectiva, recursos usados y estado `PASS`, `PASS WITH WARNINGS` o `FAIL` por pieza. Expón pendientes de impresión.

## References

- [Interiores vibrantes](references/vibrant-interiors.md)
- [Workflow](../../../workflows/tribe/agenda-design.md)
- [Reglas visuales](../../standards/agenda-design-rules.md)
- [Especificaciones](../../knowledge/agenda-specs.json)
- [Contrato de pedido](../../schemas/agenda-order.schema.json)
- [QA](../../templates/agenda-qa.md)
- [Resiliencia](../../policies/non-blocking-generation.md)
