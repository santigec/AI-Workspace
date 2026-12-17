# Caja de taza temática

1. Ejecutar mug-box-design para recoger temática, textos solicitados y medidas de 150 × 200 mm. Registrar como propuesta cualquier extensión de reserva central que no esté confirmada por una plantilla.
2. Usar image-analysis si hay referencias: identificar paleta, lettering, emblemas y relación con la taza, excluyendo UI comercial.
3. Usar image-generation para arte nuevo o image-editing para modificar arte existente. Producir una sola composición plana vertical y fondo continuo. Si hay frase central, incluso en lettering, aplicar siempre y = 70–85 mm desde arriba, centro objetivo y = 77,5 mm, altura máxima 15 mm. Verificar todas las líneas juntas con efectos y soporte en el archivo final; si sobresalen, reducir proporcionalmente, recentrar y repetir la medición. Dejar 70 mm arriba y 115 mm abajo.
En ausencia de frase, si el motivo central es un nombre, lettering sin frase o logotipo principal con su soporte, colocarlo 10 mm más arriba: centro en y = 55 mm, caja completa en y = 40–70 mm y altura máxima 30 mm, con reservas centrales de 40 mm arriba y 130 mm abajo. Para personajes u otros motivos centrales usar y = 50–80 mm (máximo 30 mm), con 50 mm arriba y 120 mm abajo. Usar x = 45–105 mm como ancho central propuesto; solo fondo discreto en las reservas. La variante y = 40–80 mm para personajes u otros motivos requiere solicitud explícita.
Antes de maquetar: si hay muchos motivos pequeños por lateral, usar pilas verticales compactas con rostros derechos, sin girar 90°. Con pocos pueden quedar horizontales si caben. Registrar la envolvente inferior previa y reducir proporcionalmente para no aumentar su altura hacia cortes; si falta referencia, registrar una propuesta pendiente de plantilla. Mantener un único logo central protagonista y las reservas; permitir emblemas integrados naturalmente en banderas, camisetas u objetos temáticos verificados, sin convertirlos en logos flotantes. No inventar un umbral numérico.
Comprobar que todos los elementos visibles pertenezcan al tema: bandera, uniforme, utilería, trofeos, patrones, arquitectura, emblemas y textos. No usar sustitutos genéricos; si un detalle no puede verificarse, omitirlo o declarar la limitación.
No generar borde ni marco perimetral: sin rectángulos, filetes, líneas, esquinas ornamentales o punteado en los límites. Extender el fondo continuo hasta los cuatro lados; el grid físico define el marco final.

4. Aplicar resize-to-print cuando sea necesario para maquetación física, conservando proporción, legibilidad y resolución efectiva; no convertir un reescalado en una afirmación de detalle nativo.
5. Revisar con print-ready-qa y el checklist tribe/templates/mug-box-qa.md. Mostrar imagen y archivo; indicar DRAFT si faltan parámetros de producción.

Invocación desde chat con el checkout accesible:

```text
$mug-box-design
Caja para taza de 150 × 200 mm.
Temática: [tema]. Usa la imagen adjunta como referencia.
Fondo temático continuo hasta los límites, sin borde ni marco decorativo; colores vibrantes y tipografía del tema.
Todos los objetos visibles deben ser propios de la temática; no uses banderas, uniformes ni utilería genéricos.
Artes abajo a izquierda y derecha; centro inferior libre.
Si hay frase central, incluso en lettering, aplicar siempre y = 70–85 mm desde arriba, centro objetivo y = 77,5 mm, altura máxima 15 mm. Verificar todas las líneas juntas con efectos y soporte en el archivo final; si sobresalen, reducir proporcionalmente, recentrar y repetir la medición. Dejar 70 mm arriba y 115 mm abajo.
En ausencia de frase, si el motivo central es un nombre, lettering sin frase o logotipo principal con soporte: centro y = 55 mm, caja completa en y = 40–70 mm y altura máxima 30 mm.
Para personajes u otros motivos centrales: caja completa en y = 50–80 mm y altura máxima 30 mm.
Columna central propuesta x = 45–105 mm: frase con 70 mm arriba y 115 mm abajo; nombre, lettering sin frase o logotipo principal con 40 mm libres arriba y 130 mm abajo; personajes u otros motivos con 50 mm arriba y 120 mm abajo. Solo fondo discreto en las reservas.
Mantén los artes laterales fuera de esta columna y no desbordes con letras, cabello o humo protagonista.
Genera y muestra el arte plano y continuo.
```

No añade nombre por defecto. Si se solicita personalización, incorporar el texto exacto. La invocación depende de que el entorno tenga acceso a los archivos; el repositorio no instala automáticamente la skill en ChatGPT web.
