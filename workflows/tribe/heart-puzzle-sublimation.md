# Arte para rompecabezas corazón

1. Ejecutar `heart-puzzle-sublimation` y recoger temática, texto exacto, referencias y fondo solicitado.
2. Confirmar la pieza física de 195 x 195 mm y el arte de 197 x 195 mm con extensión horizontal total de 2 mm.
3. Usar image-analysis cuando exista referencia; separar el contenido crítico del fondo recortable.
4. Usar image-generation para arte nuevo o image-editing para adaptación. Reencuadrar sin deformar sujetos ni texto.
5. Revisar con `tribe/templates/heart-puzzle-sublimation-qa.md`; mostrar el arte real y el archivo descargable.
6. Usar resize-to-print y print-ready-qa solo con parámetros confirmados. Declarar DRAFT mientras falten plantilla del proveedor o prueba física.

Invocación orientativa:

```text
$heart-puzzle-sublimation
Tema: [tema]. Texto exacto: [texto].
Crea un arte plano de 197 x 195 mm para el rompecabezas corazón físico de 195 x 195 mm.
```

Los archivos de pedidos reales permanecen fuera de Git.
