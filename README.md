# Código AdrIA OS

> El sistema operativo agéntico de Código AdrIA, en su edición abierta para la comunidad.

Código AdrIA OS convierte una carpeta de tu ordenador en un sitio de trabajo para Claude Code. Ahí quedan escritos quién eres, cómo escribes, qué clientes llevas y qué has decidido, y Claude lo lee al empezar cada sesión. También trae habilidades (skills), que son guías para que repita una tarea con tus criterios.

Es una distribución de [iAmasters OS](https://github.com/iamasters-academy/iamasters-os), creado por **Ángel Aparicio**, con la memoria de [Sinapsis](https://github.com/Luispitik/sinapsis), de **Luis Salgado**. Código AdrIA añade la marca, un curso de cinco días, un manual y la skill `meta-interrogatorio`.

---

## Qué necesitas

| | |
|---|---|
| **Claude Code** | Con un plan de pago de Claude. Es lo único que cuesta dinero para empezar: este repositorio es gratis |
| **Git** | En Windows, instala Git para Windows, que incluye Git Bash |
| **Node.js 18 o superior** | Lo usan el instalador y la memoria |
| **Python 3.9 o superior** | Lo usa la memoria |

Algunas habilidades opcionales se conectan a servicios externos con su propia cuenta y su propio precio, como Firecrawl o Groq. No hacen falta para instalar ni para empezar.

## Instalación

### Hablando con Claude

Abre Claude Code y escribe:

> Instala Código AdrIA OS desde https://github.com/IAparatodos/codigoadria-os-community y guíame en el setup

### Desde la terminal

```bash
git clone https://github.com/IAparatodos/codigoadria-os-community
cd codigoadria-os-community
bash scripts/install.sh
```

Después abre Claude Code **dentro de esa carpeta** y escribe `/install`. Te hará una entrevista corta y preparará tu primer entregable.

El instalador escribe la memoria en `~/.claude/`, la carpeta de Claude Code de tu usuario. Si ya la usabas, haz antes una copia. Si algo falla, `/doctor` revisa la instalación y dice qué arreglar.

### Si ya tenías una versión anterior

Las versiones publicadas hasta agosto de 2026 guardaban las habilidades en carpetas de categoría y Claude Code no las veía. Di **"actualiza"** dentro de Claude Code y reinícialo al terminar.

## Por dónde empezar

- **[Curso de cinco días](curso/README.md)**: sesiones de 20 a 30 minutos, cada una con un resultado tuyo al terminar. También tienes una [chuleta de comandos](curso/chuleta.md).
- **Manual de usuario**: en [PDF](docs/Manual-de-usuario-Codigo-AdrIA-OS.pdf) o en [HTML con buscador](docs/manual-usuario-codigo-adria-os.html) para abrirlo en tu ordenador. El PDF describe la edición anterior. El HTML y el [catálogo ampliado](docs/habilidades-practicas.md) incluyen las nuevas adaptaciones.
- **`/aprende`**: el recorrido guiado, dentro de Claude Code.

## Qué incluye

### 20 habilidades instaladas

| Habilidad | Para qué sirve |
|---|---|
| `welcome-quick-win` | Tu primer entregable, a partir de tu web o tu LinkedIn |
| `meta-onboarding-wizard` | La entrevista de arranque |
| `meta-deep-dive` | Una entrevista más larga para afinar tu contexto |
| `meta-start-here` | Empezar el día sabiendo qué quedó pendiente |
| `meta-wrap-up` | Cerrar el día y guardar lo hecho |
| `meta-interrogatorio` | Afinar un plan a preguntas antes de construirlo |
| `meta-skill-creator` | Crear tus propias habilidades |
| `find-skills` | Encontrar una habilidad para lo que necesitas |
| `decisions-log` | Guardar decisiones con su porqué |
| `recuerda` | Buscar en tu memoria, con la fuente citada |
| `health-check` | Revisar que todo funciona |
| `marketing-brand-voice` | Definir cómo escribes |
| `marketing-positioning` | Definir tu posicionamiento |
| `marketing-icp` | Definir tu cliente ideal |
| `automation-loop-engine` | Convertir un trabajo repetitivo en un circuito con verificación |
| `tool-humanizer` | Quitar de un texto lo que suena a IA |
| `tool-output-verifier` | Comprobar un resultado antes de darlo por bueno |
| `tool-firecrawl-scraper` | Leer páginas web con Firecrawl |
| `lead-research-brief` | Conocer a un cliente nuevo y preparar una reunión comercial con fuentes |
| `nuevo-proyecto` | Abrir un proyecto interno o dentro de un cliente |

### 74 más en la biblioteca

Están en [`skills-library/`](skills-library/) y no consumen contexto hasta que las instalas.

| Categoría | Habilidades |
|---|---|
| Marketing (4) | `marketing-copywriting`, `marketing-content-repurposing`, `marketing-email-sequence`, `marketing-meta-ads-analyzer` |
| Estrategia (6) | `metodo-ias`, `seis-sombreros`, `cognito`, `strategy-web-research`, `strategy-investigacion-profunda`, `strategy-stack-recommender` |
| Herramientas (7) | `arnes`, `tool-zoom-summary`, `tool-seguridad-ia`, `tool-quality-gate`, `tool-transcribe-social`, `tool-web-legal-audit`, `tool-web-security-audit` |
| Automatización (2) | `automation-n8n-to-claude`, `automation-n8n-builder` |
| Práctica (54) | [Comercio, operaciones, ventas y contenidos](docs/habilidades-practicas.md) |
| Visualización (1) | `tool-visual-explainer` |

```bash
bash scripts/skills.sh list            # qué hay y qué tienes
bash scripts/skills.sh add <nombre>    # instalar
bash scripts/skills.sh remove <nombre> # quitar
```

### Comandos que más vas a usar

| Comando | Qué hace |
|---|---|
| `/start-here` y `/wrap-up` | Empezar y cerrar el día |
| `/interroga` | Preguntas de una en una para afinar un plan |
| `/recuerda` | Buscar algo que ya hablaste o decidiste |
| `/add-client` | Crear la carpeta de un cliente, con su voz y su contexto |
| `/skills` | Ver, instalar y quitar habilidades |
| `/doctor` | Revisar la instalación |
| `/actualiza` y `/restaura` | Traer la última versión y volver a la anterior si algo se rompe |

## Dónde está cada cosa

```
.claude/skills/<nombre>/   habilidades instaladas (siempre a un solo nivel)
.claude/commands/          comandos con barra
skills-library/            biblioteca de habilidades opcionales
brand-context/             tu voz, tu posicionamiento y tu cliente ideal
context/                   quién eres, prioridades y decisiones
clients/                   una carpeta por cliente
projects/                  lo que vas produciendo
curso/  docs/              curso, manual y guías
vendor/                    Sinapsis, Cognito y Arnés, con sus licencias
```

Lo que escribes tú se queda en tu ordenador y `/actualiza` no lo toca. Lo que Claude lee para trabajar sí se envía a Anthropic, como en cualquier sesión de Claude Code.

## Ayuda

- Fallos y dudas de instalación: [abre una incidencia](https://github.com/IAparatodos/codigoadria-os-community/issues). Son públicas, así que no pegues claves ni datos de clientes.
- Instalación acompañada: [codigoadria.com/codigo-adria-os](https://www.codigoadria.com/codigo-adria-os/)

## Licencia y autoría

Licencia MIT. Puedes usarlo, modificarlo y redistribuirlo si conservas los avisos de copyright.

| Componente | Autoría |
|---|---|
| iAmasters OS, el sistema base | Ángel Aparicio · IA Masters Academy |
| Sinapsis, la memoria | Luis Salgado · SalgadoIA |
| Cognito, modos de pensamiento | Cognito Contributors |
| Arnés, arranque de proyectos | Ángel Aparicio, sobre el concepto fs-scaffold de Fernando Montero |
| `meta-interrogatorio` | Código AdrIA, adaptada de `grill-me`, de Matt Pocock |

El detalle está en [`LICENSE`](LICENSE), [`NOTICE`](NOTICE) y [`CITATION.cff`](CITATION.cff). "IA Masters Academy" e "iAmasters OS" son marcas de AASC Associates · Angel Aparicio y aquí solo se citan para reconocer la autoría.

---

**Código AdrIA** · [codigoadria.com](https://www.codigoadria.com)
