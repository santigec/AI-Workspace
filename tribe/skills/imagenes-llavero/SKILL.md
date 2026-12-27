---
name: imagenes-llavero
description: imagenes llavero genera o adapta imágenes para llaveros rectangulares verticales de 32 × 45 mm, con rostros protegidos y fondos temáticos, sólidos o transparentes.
---

# imagenes llavero

Aplica el [workflow](../../../workflows/tribe/imagenes-llavero.md) al [llavero](../../knowledge/product-catalog/keychains.yaml) con el [schema de pedido](../../schemas/order-schema.yaml). Producto keychain_llavero, workflow imagenes-llavero, requested_dimensions: width_mm 32 y height_mm 45. Si piden otra medida u orientación, confirma el cambio de producto antes de adaptar.

## Composición vertical

Crea una pieza plana por cara solicitada. Prioriza sujeto y texto legible a tamaño real. Con una foto horizontal, ajusta proporcionalmente y completa arriba y abajo con entorno compatible. Nunca estires, cortes caras ni inventes zonas de perforación. Respeta la plantilla del proveedor si existe. No heredes nombres ni textos anteriores; omite interfaz y precios ajenos al arte.

## Personas y fondo

Distingue original, contenido, estilo y fondo. Conserva cada rostro original, expresión, rasgos, tono de piel y proporciones; no embellezcas, suavices ni reconstruyas. Aísla el sujeto, genera solo el entorno y recompón con la capa original protegida. Si no puedes asegurar esa separación, entrega solo el fondo como alternativa explícita o pide el original; nunca sustituyas la cara. Compara con la fuente antes de entregar.

Respeta output.background: transparent (alfa real), solid (blanco opaco si se pide superficie blanca) o themed con background_description y referencias de fondo. Usa la temática solicitada sin invadir caras ni texto. No elimines el fondo por defecto. Si solo cambia el fondo, conserva sujeto, texto y lienzo.

## Entrega

Genera, inspecciona y muestra el arte con enlace de descarga, tamaño físico, píxeles reales, fondo y pendientes. A 300 ppp solicitados, objetivo redondeado 378 × 531 px; no inventes resolución efectiva. Para medida exacta coloca el arte proporcionalmente en documento de 32 × 45 mm explicando ajuste de fondo o márgenes. No apliques espejo automáticamente.
