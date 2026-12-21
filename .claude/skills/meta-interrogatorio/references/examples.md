# Ejemplos de meta-interrogatorio

Casos ficticios.

## Ejemplo 1 · Proyecto nuevo (web para un estudio de arquitectura)

**Operador:** "/interroga quiero hacerle la web a un estudio de arquitectura"

**Claude (tras explorar `clients/` y los briefs, donde no hay nada previo):**

> **Pregunta 1 · alcance:** ¿Es una web nueva desde cero o rediseño de una existente?
> **Mi recomendación:** desde cero, porque no hay ninguna web previa registrada.

**Operador:** "nueva, pero quieren algo muy simple"

> **Pregunta 2 · alcance:** ¿"Simple" es una sola página con contacto, o 4-5 páginas (inicio, servicios, proyectos, contacto)?
> **Mi recomendación:** 4-5 páginas, porque un estudio vende por sus proyectos y una sola página los esconde.

(Sigue rama a rama: cliente objetivo → contenido → quién redacta → plazo → precio.)

**Cierre:** resumen Decidido/Descartado/Pendiente → el operador confirma → se crea
`projects/briefs/web-estudio-arquitectura/brief.md` con `status: active`.

## Ejemplo 2 · Estresar un plan ya escrito

**Operador:** "estresa este plan" (sobre un plan para unificar artículos repetidos del blog)

**Claude:** lee el plan, el decisions-log y la memoria. NO pregunta lo que ya está decidido
allí. Ataca los huecos:

> **Pregunta 1 · riesgo:** El plan dice "de uno en uno, vigilando las visitas", pero no define cuánto esperar entre cada uno. ¿Cuál es el margen?
> **Mi recomendación:** 2 semanas por artículo, para que dé tiempo a ver el efecto en el buscador antes de tocar el siguiente.

**Cierre:** las decisiones nuevas se añaden al plan existente, no se crea un brief nuevo.

## Ejemplo 3 · Salida temprana

**Operador (pregunta 4):** "suficiente, cierra"

**Claude:** cierra SIN insistir → resumen con lo decidido en 4 preguntas y lo que quedó
abierto marcado como Pendiente → vuelca igualmente el resultado (brief o decisions-log).
