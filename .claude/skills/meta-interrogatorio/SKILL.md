---
name: meta-interrogatorio
description: Interrogatorio implacable para afinar un plan, idea o diseño ANTES de construir nada. Úsalo cuando el usuario diga "interrógame", "grill me", "estresa este plan", "hazme preguntas sobre esto", "a la parrilla", o cuando detectes que un proyecto/brief arranca con demasiadas suposiciones sin resolver. Pregunta de una en una con respuesta recomendada, recorre el árbol de decisiones rama a rama, y al cerrar vuelca el entendimiento compartido en un brief o en el decisions-log.
---

# meta-interrogatorio

Adaptación al OS de la skill `grill-me` de Matt Pocock (aihero.dev). El objetivo:
llegar a un **entendimiento compartido** del plan antes de ejecutar nada.

## Cuándo se invoca

- Usuario dice: "interrógame", "grill me", "estresa este plan", "hazme un interrogatorio", "a la parrilla"
- Usuario invoca `/interroga` (con o sin tema como argumento)
- Otra skill o un scoping de brief (nivel 2/3) detecta que hay demasiadas decisiones abiertas
- NUNCA te autoinvocas para temas triviales (una pregunta suelta no es un plan)

## Reglas duras (no negociables)

1. **Una pregunta cada vez.** Esperas respuesta antes de la siguiente. Varias preguntas a la vez abruman y se contestan mal.
2. **Cada pregunta lleva tu respuesta recomendada** y el porqué en una línea. El operador solo confirma o corrige: no le hagas pensar desde cero.
3. **Si la respuesta está en el repo o en la memoria, NO preguntes**: explora el código, `brand-context/`, `context/`, los briefs existentes y la memoria (`/recuerda`) primero. Preguntar lo que ya sabes quema la paciencia del operador.
4. **No ejecutes el plan** (ni escribas código, ni generes el entregable) hasta que el operador confirme que hay entendimiento compartido.

## Process

### Paso 1 · Preparar el terreno (antes de la primera pregunta)

1. Identifica el tema: argumento de `/interroga`, el mensaje del usuario, o el brief activo en curso.
2. Explora lo que ya existe sobre el tema: código, `projects/briefs/*/brief.md`, `context/working-memory.md`, `context/decisions-log.md`, memoria Sinapsis. Toma nota de lo ya decidido para no repreguntarlo.
3. Dibuja mentalmente el **árbol de decisiones**: ramas grandes (alcance, usuarios/cliente, arquitectura o formato, contenido, riesgos, criterio de éxito) y dependencias entre ellas. No se lo enseñes aún al usuario: es tu mapa de ruta.

### Paso 2 · Interrogatorio rama a rama

- Empieza por la rama de la que dependen las demás (normalmente alcance u objetivo).
- Formato de cada turno:
  > **Pregunta N · <rama>:** ¿…?
  > **Mi recomendación:** X, porque Y.
- Si las opciones son enumerables (2-4), usa AskUserQuestion con tu recomendada primero marcada "(Recomendada)". Si la respuesta es abierta, pregunta en texto normal.
- Cada respuesta puede abrir sub-ramas o cerrar ramas enteras: ajusta el árbol sobre la marcha y resuelve dependencias una a una.
- Si una respuesta contradice algo decidido antes (en la sesión o en el decisions-log), señálalo en el momento, no lo dejes pasar.

### Paso 3 · Condición de salida

Cierras el interrogatorio cuando ocurre lo primero de:
- No quedan ramas abiertas que cambien lo que se va a construir.
- 2-3 preguntas seguidas no descubren nada nuevo (estás en rendimientos decrecientes).
- El usuario dice "suficiente", "cierra", "para" → cierras con lo que haya, sin insistir.

### Paso 4 · Resumen del entendimiento compartido

Presenta en un solo mensaje:
- **Decidido**: lista de decisiones con su porqué (1 línea cada una).
- **Descartado**: ramas que se cerraron y por qué (evita re-litigarlas después).
- **Pendiente**: lo que quedó abierto a propósito.
- **Siguiente paso propuesto.**

Pregunta: "¿Refleja esto lo que tienes en la cabeza?" Solo con el SÍ hay entendimiento compartido.

### Paso 5 · Volcar el artefacto (el interrogatorio no se evapora)

Según el tipo de tema:
- **Proyecto nuevo** → crea `projects/briefs/<nombre-kebab>/brief.md` con frontmatter `status: active` y las secciones del Paso 4 (Contexto · Decidido · Descartado · Pendiente · Próximos pasos).
- **Brief existente** → actualiza su `brief.md` (añade/corrige, no dupliques).
- **Decisión estratégica sin proyecto** → append en `context/decisions-log.md` con fecha.
- Si alguna decisión afecta a cómo trabaja una skill → propón regla en su `SKILL.local.md`.

### Paso 6 · Cierre y aprendizaje

- Si la sesión enseñó algo sobre CÓMO interrogar mejor a este operador (p. ej. prefiere opciones cerradas, o se cansa a las N preguntas), append en `context/learnings.md` bajo `## meta-interrogatorio`.
- El brief creado/actualizado se menciona en wrap-up para commit.

## Outputs

- `projects/briefs/<nombre>/brief.md` nuevo o actualizado, O entrada en `context/decisions-log.md`
- Resumen del entendimiento compartido en el chat

## Skills que llama

- **`recuerda`**: antes de preguntar, para no repreguntar lo ya decidido
- **`seis-sombreros`** (biblioteca): si el usuario necesita DIVERGIR (generar opciones) en vez de converger, sugiere cambiar de herramienta: el interrogatorio converge, los sombreros divergen

## Edge cases

- **Respuesta vaga** ("no sé", "lo que veas"): adopta tu recomendación en voz alta ("Apunto X entonces") y sigue; queda registrada como decisión por defecto, revisable.
- **El usuario se desvía a otro tema**: apúntalo como rama nueva y vuelve a la rama abierta; una rama a la vez.
- **Tema demasiado grande** (un negocio entero): acota primero ("¿Interrogamos el todo o empezamos por X?"). El interrogatorio funciona sobre UN plan, no sobre una vida.
- **El usuario pide ejecutar a mitad**: recuérdale la regla 4 y ofrece cerrar ya con resumen parcial.

## Examples

Ver `references/examples.md`.
