# imagenes llavero

Desde [el skill](../../tribe/skills/imagenes-llavero/SKILL.md) consulta [principios](../../tribe/standards/design-principles.md) y [resiliencia](../../tribe/policies/non-blocking-generation.md).

1. product-specs: confirma lienzo vertical 32 × 45 mm de keychain_llavero. Separa proveedor, sangrado, perforación, margen, resolución y espejo pendientes.
2. Para arte nuevo usa image-generation sin exigir foto. Con referencias usa image-analysis. Para editar exige original accesible; usa preserve-original-art e image-editing con rostros protegidos. Si falta el original necesario, informa el bloqueo.
3. En draft muestra archivo real y pendientes. Sin archivo no declares DRAFT. Con ficha de producción confirmada aplica sublimation-layout, resize-to-print y print-ready-qa. Solo declara PRINT_READY con QA completo.

## Comprobaciones

- Foto horizontal de grupo y fondo espacial: ninguna cara cortada o regenerada; extensión vertical solo del entorno.
- Pedido sin referencias: generar arte nuevo sin nombres heredados; no sustituir transparencia solicitada por blanco.
- Falta plantilla física: permitir borrador sin inventar la zona de anilla ni aprobar impresión.
