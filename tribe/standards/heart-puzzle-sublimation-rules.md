# Reglas de sublimación para rompecabezas corazón

## Geometría física aprobada v2

Usa coordenadas en milímetros, con origen en la esquina superior izquierda:

- caja envolvente: **195 x 195 mm**;
- eje vertical: x = 97.5 mm;
- entrante superior central: y = 9.2 mm;
- ancho máximo: 195 mm aproximadamente en y = 62 mm;
- ancho: 108.4 mm en y = 150 mm, equivalente a 45 mm desde la punta inferior;
- punta inferior: (97.5, 195).

La fuente editable es `../skills/heart-puzzle-sublimation/assets/heart-trim-195x195.svg`. No sustituyas el contorno por un corazón genérico.

Esta geometría se calibró sobre la referencia aprobada por el usuario el 2026-12-09. El contorno observado ocupó 804 x 788 px y se normalizó a 195 x 195 mm. Los hitos normalizados fueron:

| Distancia desde arriba | Ancho aproximado |
|---:|---:|
| 20 mm | 169.5 mm |
| 40 mm | 188.7 mm |
| 60 mm | 195 mm |
| 90 mm | 184.8 mm |
| 120 mm | 154 mm |
| 150 mm | 108.4 mm |
| 180 mm | 50.5 mm |

El SVG canónico usa curvas Bézier simétricas ajustadas a estos hitos. La referencia visual confirma la forma; el SVG conserva la geometría reutilizable sin almacenar la fotografía privada.

## Extensión para sublimación

El arte final usa **197 x 195 mm**. Los 2 mm adicionales corresponden al ancho total: 1 mm por el lado izquierdo y 1 mm por el derecho al centrarlo sobre la pieza física. Escala el contorno solo en x por 197/195; conserva todas las coordenadas y proporciones verticales.

La extensión lateral es tolerancia de cobertura, no margen seguro. Mantén texto, rostros, logos y elementos críticos dentro del contorno físico. No añadas extensión vertical sin una nueva medición confirmada.

## Producción

- Entrega arte plano, no mockup.
- Oculta contornos, cotas y guías en la exportación final.
- No inventes el trazado interno de las piezas del rompecabezas.
- A 300 ppp, 197 x 195 mm equivale aproximadamente a 2327 x 2303 px; informa siempre los píxeles reales.
- Mantén estado DRAFT hasta validar la plantilla del proveedor y una prueba física.
