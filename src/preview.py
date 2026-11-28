# -*- coding: utf-8 -*-
"""Convierte el sitio en una copia que se puede abrir con doble clic (file://).
   Reescribe las rutas absolutas a relativas y añade index.html a los enlaces
   de carpeta, porque file:// no sirve índices de directorio.
   Uso:  python3 src/preview.py        ->  ../cataris-web-local/
   La copia es SOLO para ver en local. Lo que se sube al hosting es site/."""
import os, re, shutil, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC  = os.path.join(BASE, 'site')
OUT  = os.path.join(BASE, 'preview')

def rel(url, depth):
    """'/css/x.css' visto desde una página a 'depth' niveles de la raíz."""
    frag = ''
    if '#' in url:
        url, frag = url.split('#', 1)
        frag = '#' + frag
    if not url:                       # era solo '#algo'
        return frag
    p = url.lstrip('/')
    if url.endswith('/'):             # enlace a carpeta -> fichero real
        p += 'index.html'
    if url == '/':
        p = 'index.html'
    prefix = '../' * depth if depth else './'
    return prefix + p + frag

def convertir():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)
    pat = re.compile(r'(href|src)="(/[^"]*)"')
    n = 0
    for root, _, files in os.walk(OUT):
        for f in files:
            if not f.endswith('.html'):
                continue
            path  = os.path.join(root, f)
            depth = len(os.path.relpath(root, OUT).split(os.sep)) if os.path.relpath(root, OUT) != '.' else 0
            s = open(path, encoding='utf-8').read()
            s2 = pat.sub(lambda m: '%s="%s"' % (m.group(1), rel(m.group(2), depth)), s)
            # el canonical y los hreflang deben seguir apuntando al dominio real
            s2 = re.sub(r'(<link rel="(?:canonical|alternate)"[^>]*href=")(\.{1,2}/[^"]*)"',
                        lambda m: m.group(0), s2)
            if s2 != s:
                open(path, 'w', encoding='utf-8').write(s2)
                n += 1
    aviso = ('AVISO\n=====\n\n'
             'Esta carpeta es SOLO para ver la web en el ordenador, abriendo index.html\n'
             'con doble clic. Las rutas se han pasado a relativas para que funcione\n'
             'con file://.\n\n'
             'NO subas esta carpeta al hosting. Lo que se sube es la carpeta "site".\n')
    open(os.path.join(OUT, 'LEEME-no-subir.txt'), 'w', encoding='utf-8').write(aviso)
    print('%d páginas convertidas en %s' % (n, OUT))

if __name__ == '__main__':
    convertir()
