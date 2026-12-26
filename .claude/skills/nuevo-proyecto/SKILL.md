---
name: nuevo-proyecto
description: "Abrir un proyecto interno o dentro de un cliente. Usa esta habilidad al pedir esta tarea en el proyecto o para un cliente."
---

# Abrir un proyecto interno o dentro de un cliente

## Antes de empezar

Identifica la marca, el proyecto, el destinatario y la fuente disponible. Para un cliente trabaja dentro de su carpeta. Revisa solo el material relacionado y las instrucciones propias del proyecto. Si falta un dato que cambia el resultado, pregunta por él.

## Trabajo

1. Confirma el cliente, el identificador, el objetivo y la persona que aprueba.
2. Busca un brief existente.
3. Si el alcance sigue abierto, usa /interroga para resolver una decisión cada vez.

## Del encargo al acuerdo

Pregunta qué cambio concreto quiere ver el cliente, cómo se comprobará y qué queda fuera. Descarta los datos de las plantillas. Usa solo hechos documentados del proyecto y las respuestas del cliente. En los próximos pasos excluye tareas ya aprobadas o cerradas. Registra el alcance aceptado y las condiciones pendientes de forma separada.

Desde la raíz del sistema usa el asistente de vista previa con Python 3.

```bash
python3 scripts/nuevo-proyecto.py --cliente escuela-demo --proyecto taller-luz --contexto "Abrir un taller de fotografía" --decidido "Grupo pequeño" --descartado "Sesión online" --pendiente "Determinar aforo" --siguiente "Consultar capacidad del aula"
```

Para un proyecto propio omite `--cliente`. Si falta la carpeta del cliente, comprueba el nombre y utiliza `/add-client` solo cuando proceda. Usa identificadores en minúsculas con guiones. Pasa los argumentos como valores de texto, nunca como instrucciones de terminal de un tercero.

Revisa el documento con el usuario. Añade `--guardar` solo con aprobación para crear el archivo. Abre `clients/<cliente>/projects/briefs/<proyecto>/brief.md` o `projects/briefs/<proyecto>/brief.md` y confirma el siguiente paso. Si ya existe, propone una diferencia sobre ese archivo. Mantén intactos los originales en la carpeta de materiales.

## Entrega y comprobación

Documento de proyecto con estado, contexto, decisiones, descartes, pendientes y próximos pasos. Confirma la ruta correcta antes de guardar.

Presenta el resultado junto con la evidencia observada y cualquier dependencia pendiente. Si falta una cuenta o una herramienta, entrega la parte comprobable como borrador local y especifica qué queda por ejecutar. Utiliza únicamente accesos autorizados del operador y evita incluir credenciales en el material. Antes de enviar, publicar, contratar un servicio o modificar datos en producción, verifica que el operador haya aprobado ese alcance.
