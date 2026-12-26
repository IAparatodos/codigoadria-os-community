# Día 4 · Tus clientes, cada uno en su sitio

**Objetivo:** que trabajar para un cliente no contamine lo de los demás ni lo tuyo.

**Rato:** 25 minutos.

> Si no trabajas con clientes (vendes producto propio, formación abierta, contenido)
> este día te sirve igual: cambia "cliente" por "línea de negocio" y monta una carpeta
> por cada una. El mecanismo es el mismo.

---

## El problema que resuelve

Cuando trabajas para varios, todo se mezcla: la voz de uno se cuela en el texto de
otro, no encuentras lo que entregaste en marzo, y acabas explicando el mismo contexto
por tercera vez.

Aquí cada cliente vive en su propia carpeta, con **su** voz, **su** contexto y **su**
histórico. Cuando trabajas para él, el sistema usa lo suyo y no lo tuyo.

## 1. Crea tu primer cliente

```
/add-client
```

Te preguntará el nombre y te ofrecerá cuatro plantillas según a qué se dedique:

| Plantilla | Para |
|---|---|
| `freelance-ia` | Profesionales independientes que venden servicios de IA |
| `agencia-marketing` | Agencias con varias cuentas |
| `formador-online` | Formadores, cursos, comunidades |
| `consultoria-b2b` | Consultoría a empresa |

Elige la que más se acerque; no tiene que ser exacta. La plantilla solo deja preparadas
las carpetas y las preguntas típicas de ese tipo de negocio.

## 2. Dale su contexto

Entra en `clients/<nombre>/` y rellena lo básico. No hace falta que sea perfecto hoy:

- **Su voz**, si le escribes cosas. Mismo método que el día 2, pero con material suyo.
  Ojo: **su** voz, no la tuya. Es el error más caro de todos.
- **Qué vende y a quién.**
- **Lo que no se toca**: temas prohibidos, cosas que no se publican sin su visto bueno,
  gente a la que no se escribe.

Ese último punto parece menor y es el que te salva de un disgusto.

## 3. Deja escrito lo que se decide

Cada vez que se tome una decisión con ese cliente (un cambio de rumbo, un precio, un
"esto no lo hacemos") guárdala. No hace falta comando, se dice y ya:

```
Apunta que hemos decidido [qué] porque [por qué]
```

Se guarda en el diario de decisiones del cliente, que es un archivo al que solo se
añade: nunca se reescribe lo que ya se decidió.

Dentro de cuatro meses, cuando alguien pregunte por qué se hizo así, la respuesta está
escrita y con su motivo. Es la diferencia entre un proveedor y alguien que lleva la
cuenta de verdad.

## 4. Comprueba que no se mezclan

Prueba a pedir algo para ese cliente:

```
Escribe [algo] para el cliente <nombre>
```

Si sale con su tono y su contexto, y no con el tuyo, está bien montado. Si sale
sonando a ti, es que le falta contexto propio: vuelve al paso 2.

## 5. Cierra

```
/wrap-up
```

---

## Antes de irte

- [ ] Tengo al menos un cliente creado con su plantilla
- [ ] Tiene su contexto propio, separado del mío
- [ ] He dejado por escrito lo que no se toca
- [ ] He comprobado que produce con su voz y no con la mía

## El error típico del día 4

Montar el cliente y seguir escribiendo con tu voz de siempre porque "total, ya escribo
bien". Entonces todos tus clientes suenan igual, a ti, y el que se dé cuenta se lo
tomará justo como lo que es.

---

**Mañana:** la rutina que sostiene todo esto → [Día 5](dia-5-la-rutina.md)

## Práctica adicional para un nuevo cliente

Antes de la primera reunión, pide «Usa lead-research-brief para separar lo confirmado de las hipótesis y preparar tres preguntas. Utiliza solo las fuentes que te doy». Si la empresa ya figura en tu sistema, revisa su expediente. Usa `/add-client` para crear una carpeta nueva cuando corresponda.

Prueba con una panadería ficticia. Abre su espacio y pide «/interroga Queremos elegir la hora de recogida de una tarta. ¿Quién aprueba el presupuesto y cómo comprobaremos la recogida?». Cuando hayas revisado el resumen, pide «Usa nuevo-proyecto para preparar el ticket 42 en la carpeta de la panadería. Enséñame el documento antes de guardarlo». Debe separar la aprobación del diseño de la autorización para desarrollarlo.

[Consulta los procedimientos de la ampliación](../docs/habilidades-practicas.md).
