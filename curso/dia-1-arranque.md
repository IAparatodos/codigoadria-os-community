# Día 1 · Arranque y primer entregable

**Objetivo:** dejar el sistema funcionando y salir de aquí con algo hecho, no con un
tutorial leído.

**Rato:** 30 minutos.

---

## 1. Abre Claude Code en esta carpeta

Si tienes terminal:

```bash
cd <la carpeta donde instalaste Código AdrIA OS>
claude
```

Si no usas terminal, abre Claude Code y elige esta carpeta como proyecto. Y si la
instalación se quedó a medias, escribe `/instala` y se encarga él: detecta tu sistema,
ejecuta lo que falte y sigue solo.

**Cómo sabes que estás en el sitio correcto:** al arrancar, el sistema te saluda con
contexto: te dice qué hay pendiente o te propone empezar. Si te saluda como si no te
conociera de nada, no estás en la carpeta.

## 2. Termina de presentarte

Escribe:

```
/start-here
```

Si es la primera vez, te hará algunas preguntas: a qué te dedicas, cómo trabajas, qué
te quita tiempo. **Contesta como hablarías con un socio nuevo**, no como rellenando un
formulario. Cuanto más concreto seas, menos genérico será todo lo que venga después.

Un ejemplo de respuesta útil:

> "Doy formación presencial a directivos sobre adopción de IA. Facturo por sesión.
> Lo que me mata es el papeleo: vuelvo de casa del cliente con veinte correos sin
> contestar y tres propuestas por hacer."

Un ejemplo de respuesta que no sirve de nada:

> "Consultoría."

Esas respuestas se guardan en `context/` y se cargan solas en cada sesión. No tendrás
que volver a explicarlo.

## 3. Tu primer entregable

Ahora pídele esto, tal cual:

```
Dame mi primer entregable
```

Te pedirá una URL pública tuya (tu web o tu LinkedIn), la leerá, y te devolverá un
análisis de cómo te estás posicionando, unos cuantos ganchos para publicar y un plan
de tres acciones para la semana. Todo en un archivo que puedes abrir y compartir.

**Léelo con ojo crítico.** No es para que te guste: es para que veas de qué pasta está
hecho el sistema antes de confiarle nada importante. Si algo no te representa, dilo:
esa corrección se aprende.

## 4. Cierra el día

```
/wrap-up
```

Esto es el ritual de cierre: guarda lo que has hecho hoy para que mañana el sistema
arranque sabiendo dónde lo dejaste. **Es el hábito que hace que esto funcione**, y el
primero que se abandona.

---

## Antes de irte

- [ ] El sistema me saluda con contexto al abrir la carpeta
- [ ] He contestado el arranque con frases concretas de mi negocio
- [ ] Tengo mi primer entregable delante y lo he leído
- [ ] He cerrado con `/wrap-up`

## El error típico del día 1

Contestar el arranque deprisa y en genérico para "ya lo afinaré luego". Luego no se
afina, y todo lo que produzca el sistema sonará a folleto. Diez minutos aquí te ahorran
semanas de resultados tibios.

---

**Mañana:** que escriba como tú → [Día 2](dia-2-tu-voz.md)
