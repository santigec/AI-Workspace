---
name: agenda-design
description: "Trigger: agenda, planner, interiores de agenda. Agenda Design de TRIBE SPORT: crea, continúa o replica portadas, guardas, datos, calendarios, cuadrículas, notas y etiquetas."
license: Apache-2.0
metadata:
  author: santigec
  version: "0.3.0"
---

## Activation Contract

Activa este skill para crear o adaptar agendas, planners, calendarios, hojas de datos, actividades, cuadrículas y sus etiquetas.

## Hard Rules

- Lee primero [el skill de dominio](../../../tribe/skills/agenda-design/SKILL.md) y todas sus referencias obligatorias.
- En pruebas, entrega una pieza y espera aprobación. Genera el conjunto sin pausas solo si se solicita completo y no hay revisión por etapas.
- Calcula calendarios con código. Nunca uses fechas dibujadas por un modelo generativo.
- Conserva el nombre exacto y deja las respuestas vacías aunque uses el nombre en cabecera y marca de agua. Nunca imprimas la palabra «agenda».
- Trata “bajo consumo” como fondo blanco puro en las hojas funcionales, NO como minimalismo vacío.

## Decision Gates

| Entrada | Acción |
| --- | --- |
| Hay referencias | Extrae su lenguaje visual y aplica su intensidad a cada interior. |
| Se pide estilo vibrante | Usa el perfil `vibrant` de la referencia visual del skill. |
| No se define intensidad | Usa `balanced-vibrant`; evita plantillas austeras. |

## Execution Steps

1. Clasifica referencias como contenido, estilo o fondo.
2. Define un sistema visual común antes de maquetar.
3. Compón cada página según su función con arte temático integrado.
4. Renderiza, inspecciona cada pieza a tamaño legible y corrige.
5. Valida fechas, medidas, texto, escritura útil y continuidad visual.

## Output Contract

Entrega piezas separadas, vista conjunta, inventario, estado de QA y advertencias de impresión.

## References

- [Contrato completo](../../../tribe/skills/agenda-design/SKILL.md)
