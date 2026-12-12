# Agenda Design — flujo de TRIBE SPORT

## Elegir el alcance

En una prueba, presentar una pieza y esperar confirmación. Si se pide una pieza suelta, no producir las demás. Ante «continuemos», recuperar la ficha y la última versión aceptada. En colección completa producir 01–11, más lo solicitado. Las propuestas incluyen una opción fiel y otra creativa. No confundir silencio con aprobación de impresión.

## Preparar la colección

1. Aplicar product-specs y [especificaciones](../../tribe/knowledge/agenda-specs.json). Para iniciar desde un [pedido](../../tribe/schemas/agenda-order.schema.json), ejecutar desde el repositorio, con rutas de un pedido nuevo:

   ~~~powershell
   python scripts/build_agenda_plan.py design-runs/pedido/orden.json --out design-runs/pedido/plan.json --ficha design-runs/pedido/ficha.json
   ~~~

   El plan no es arte. Usar la fecha de Ecuador en el identificador: en diciembre los dos años siguientes; si se indican dos consecutivos, respetarlos. La ficha nueva recibe valores resueltos sin reutilizar recursos. No ejecutar nuevo después de --ficha. Para iniciar sin orden o reanudar una colección, seguir la [guía de producción](../../tribe/skills/agenda-design/references/produccion.md). Nunca reinicializar una ficha existente.
2. Aplicar image-analysis y professional-writing a las referencias y textos. Registrar en la ficha paleta real, tratamiento de letras, motivos, acabados y recursos de portada. Reemplazar la paleta de ejemplo. Guardar en versiones por pieza la ruta, cambios, partes conservadas y aprobación. Para otro cliente, usar carpeta nueva y verificar los textos dentro de cada recurso.
3. Usar image-generation o image-editing para ilustraciones, lettering, guardas, cubiertas, recursos transparentes y etiquetas. Respetar [interiores vibrantes](../../tribe/skills/agenda-design/references/vibrant-interiors.md). Las guardas son decorativas. Las páginas 05–09 usan blanco puro, con tres capas temáticas sin perder escritura.
4. Ejecutar el motor desde la carpeta de la ficha para 05–09. Revisar interlineado_mm, margen, inicio de semana, opacidad, años y dimensiones antes de renderizar. Para 01–04 y 10–12 ajustar el arte ya compuesto al tamaño propio de cada pieza. Pedir la lateral mediante side_label_height_mm (62 o 65). Con include_activities, componer aparte la tabla Fecha / Actividad / Prioridad / Estado / Notas: no reemplaza a 09 ni la genera el motor de interiores.

## Verificar y entregar

Aplicar resize-to-print y print-ready-qa con el [control por pieza](../../tribe/templates/agenda-qa.md). Revisar la imagen y el PDF al 100 % antes de la vista conjunta. Comprobar fechas, márgenes, contraste y textos rasterizados además de las verificaciones automáticas. Un recurso de sustitución o un calendario sin acabado temático solo sirve de borrador. Entregar modelos individuales y, para conjuntos, vista conjunta e inventario. Mantener ficha y recursos fuera del paquete imprimible y de Git.
