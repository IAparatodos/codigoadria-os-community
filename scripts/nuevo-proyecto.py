#!/usr/bin/env python3
"""Muestra el acuerdo y su ruta. Solo crea un brief nuevo con --guardar."""
import argparse
import datetime
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
def slug(value):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', value) or len(value) > 80:
        raise argparse.ArgumentTypeError('Usa minúsculas, números y guiones entre palabras.')
    if re.fullmatch(r'con|prn|aux|nul|com[0-9]|lpt[0-9]', value):
        raise argparse.ArgumentTypeError('Nombre reservado en Windows.')
    return value

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--proyecto', type=slug, required=True)
    parser.add_argument('--cliente', type=slug, help='Sin cliente, el proyecto es interno.')
    parser.add_argument('--guardar', action='store_true', help='Crear el acuerdo revisado sin reemplazar archivos.')
    fields = {'contexto':'Contexto', 'decidido':'Decidido', 'descartado':'Descartado',
              'pendiente':'Pendiente', 'siguiente':'Próximos pasos'}
    for key, title in fields.items():
        parser.add_argument('--'+key, help=title)
    args = parser.parse_args()
    base = ROOT
    if args.cliente:
        base = ROOT/'clients'/args.cliente
        if not (base/'context').is_dir() or not (base/'projects').is_dir():
            parser.error('Cliente desconocido. Revisa la carpeta o completa /add-client primero.')
    project = base/'projects'/'briefs'/args.proyecto
    path = project/'brief.md'
    for parent in (project, *project.parents):
        if parent == ROOT:
            break
        if parent.is_symlink() or parent.resolve() != parent:
            parser.error('Revisa la ruta. Un directorio apunta a otra ubicación.')
    if path.exists() or path.is_symlink():
        parser.error('Ya existe '+str(path.relative_to(ROOT))+'. Revisa el documento antes de proponer cambios.')
    lines = ['---', 'status: active', 'date: '+datetime.date.today().isoformat(),
             '---', '', '# '+args.proyecto, '','Cliente ' + args.cliente if args.cliente else 'Proyecto interno', '']
    for key, title in fields.items():
        detail = (getattr(args,key) or '').strip()
        if args.guardar and key in ('contexto','siguiente') and not detail:
            parser.error('Para guardar, concreta el contexto y el siguiente paso.')
        lines.extend(['## '+title, '', detail or 'Por concretar.', ''])
    text = '\n'.join(lines)
    print(path.relative_to(ROOT))
    if not args.guardar:
        print('Vista previa. No se ha escrito ningún archivo.\n')
        print(text)
        return
    project.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('Acuerdo guardado. Revisa los pendientes antes de iniciar el trabajo.')

if __name__ == '__main__':
    main()
