# Arte para rompecabezas corazón

1. Ejecutar `heart-puzzle-sublimation` y recoger temática, texto exacto, referencias, estilo y fondo solicitado (`transparent`, `solid` o `themed`).
2. Confirmar la pieza física de 195 x 195 mm y el arte de 197 x 195 mm con extensión horizontal total de 2 mm.
3. Clasificar cada referencia como original, contenido, estilo o fondo. Usar image-analysis para decidir entre preservar la foto, extraer el sujeto o recomponer.
4. Construir la composición según `tribe/skills/heart-puzzle-sublimation/references/professional-composition.md`: fondo continuo, foco central, marco integrado, adornos subordinados y texto legible.
5. Usar image-generation para arte nuevo o image-editing para adaptación. Reencuadrar sin deformar; igualar iluminación, color, escala y bordes al combinar elementos.
6. Inspeccionar el resultado contra el original y revisar con `tribe/templates/heart-puzzle-sublimation-qa.md`; mostrar el arte real y el archivo descargable.
7. Usar resize-to-print y print-ready-qa solo con parámetros confirmados. Declarar DRAFT mientras falten plantilla del proveedor o prueba física.

Invocación orientativa:

```text
$heart-puzzle-sublimation
Tema: [tema]. Texto exacto: [texto].
Crea un arte plano de 197 x 195 mm para el rompecabezas corazón físico de 195 x 195 mm.
```

Los archivos de pedidos reales permanecen fuera de Git.
