---
description: Interrogatorio implacable para afinar un plan o idea antes de construir. Pregunta de una en una con respuesta recomendada, recorre el árbol de decisiones y vuelca el resultado en un brief o en el decisions-log. Uso: /interroga [tema]
---

# /interroga

Adaptación al OS de la skill `grill-me` de Matt Pocock: entrevista implacable hasta
llegar a un entendimiento compartido del plan. Converge (afina UN plan); para divergir
(generar opciones) está `seis-sombreros`, en la biblioteca.

Ejecuta la skill `meta-interrogatorio` siguiendo todos sus pasos al detalle
(`.claude/skills/meta-interrogatorio/SKILL.md`). Si existe `SKILL.local.md`
en su carpeta, léelo DESPUÉS del `SKILL.md`: sus reglas mandan.

Recuerda las 4 reglas duras:
- **Una pregunta cada vez.** Espera respuesta antes de la siguiente.
- **Cada pregunta con tu respuesta recomendada** y el porqué en una línea.
- **Lo que responda el repo o la memoria NO se pregunta.** Explora primero.
- **NO ejecutes el plan** hasta que el operador confirme el entendimiento compartido.

Al cerrar: resumen Decidido/Descartado/Pendiente → confirmación → volcado a
`projects/briefs/<nombre>/brief.md` (proyecto) o `context/decisions-log.md` (decisión).

Si el usuario pasa un tema como argumento, arranca directamente sobre ese tema.
