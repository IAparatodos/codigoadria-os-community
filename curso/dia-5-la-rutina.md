# Día 5 · La rutina

**Objetivo:** que esto siga funcionando dentro de seis meses sin que tengas que
acordarte de nada.

**Rato:** 20 minutos.

---

## Los dos comandos que sostienen todo

Todo lo demás es opcional. Estos dos, no:

```
/start-here     ← al empezar el día
/wrap-up        ← al terminar
```

`/start-here` te pone al día: qué dejaste a medias, qué decidiste ayer, qué toca hoy.
`/wrap-up` guarda lo hecho para que mañana el arranque sepa de qué habla.

**Si un día solo haces una de las dos, haz `/wrap-up`.** Sin cierre no hay memoria, y
sin memoria esto es un Claude cualquiera con carpetas bonitas.

### Y si has tocado varias cosas en el día

```
/eod
```

`/wrap-up` cierra **este** proyecto. `/eod` cierra **el día entero**: recorre todo lo que
has tocado hoy (aunque fueran tres clientes distintos) y lo guarda junto. Mañana el
sistema te recibe con el resumen de todo, no solo de lo último.

No hace falta acordarse: al terminar, `/wrap-up` te lo sugiere él si toca. Y si vas con
prisa, `/eod --quick` lo genera solo, sin preguntarte nada.

## Buscar lo que ya pasó

Cuando no te acuerdes de algo (una decisión, un dato, qué acordasteis con un cliente):

```
/recuerda <lo que buscas>
```

Busca en tu histórico y responde **citando de dónde lo ha sacado**. Si no lo encuentra,
lo dice; no se lo inventa. Esa distinción es importante: puedes fiarte de lo que te
conteste.

## Enseñarle cosas sobre la marcha

Dos formas, según la situación:

- **`/aprende`**: después de hacer algo bien, para que la próxima vez arranque desde
  ahí.
- **"recuerda que…"**: en mitad de cualquier conversación, para apuntar algo suelto:
  *"recuerda que a este cliente le facturamos a 60 días"*.

## Mantenimiento: cuatro cosas y espaciadas

| Cuándo | Qué | Para qué |
|---|---|---|
| Cuando algo raro pase | `/doctor` | Revisa la instalación entera y te dice qué arreglar |
| Una vez al mes | `/actualiza` | Trae mejoras y skills nuevas sin tocar lo tuyo |
| Antes de actualizar, o de vez en cuando | `/backup` | Copia de seguridad de tu configuración y tu memoria |
| Si una actualización te rompe algo | `/restaura` | Vuelve al estado anterior, código y datos |

Sobre `/actualiza`: **nunca toca lo tuyo**. Tu marca, tus clientes, tus proyectos y tus
skills propias están protegidos por diseño. Lo que se actualiza es el motor.

## Cuando quieras más

- `/skills`: el catálogo. 18 instaladas y 20 más esperando; instala solo lo que uses,
  porque cada skill instalada ocupa sitio en cada conversación.
- `/install-mcp`: conectar herramientas externas que ya uses.
- `/deep-dive`: una entrevista larga que afina tu contexto mucho más que el arranque
  del día 1. Cuando lleves unas semanas y notes que quieres más precisión.
- `/loops`: para trabajo muy repetitivo, convertirlo en un circuito con verificación.

Nada de esto hace falta la primera semana. Está aquí para cuando lo necesites.

---

## Antes de irte

- [ ] Sé con qué empiezo y con qué cierro el día
- [ ] He probado `/recuerda` con algo de estos cinco días
- [ ] Sé qué hacer si algo se rompe (`/doctor`) y si una actualización me lo rompe
      (`/restaura`)
- [ ] He hecho un `/backup`

## El error típico del día 5

Leer la tabla de mantenimiento y no hacer nunca el primer `/backup`. Hazlo hoy, que son
diez segundos, y olvídate.

---

## Y ya está

Cinco días. A partir de aquí no hay más curso: hay trabajo. Lo que decide si esto te
cambia la semana o se queda en una carpeta más es una sola cosa, la misma del principio:
**abrir desde la carpeta y cerrar con `/wrap-up`**.

Si te atascas, no pierdas la tarde: abre una incidencia en
<https://github.com/IAparatodos/codigoadria-os-community/issues>.

← [Chuleta de comandos](chuleta.md) · [Volver al índice](README.md)
