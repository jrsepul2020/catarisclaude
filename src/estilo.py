# -*- coding: utf-8 -*-
"""Pasadas de estilo que se aplican al HTML ya montado de cada página.

alternar()  reparte las secciones en blanco y oscuro, alternando, para que
            nunca vayan dos del mismo tono seguidas. Respeta:
              · .def      (pegada al hero oscuro: siempre blanca)
              · .wine     (banda granate: cuenta como oscura)
              · .foto     (banda fotográfica: cuenta como oscura)
              · .fijo     (la sección decide su tono; oscura si lleva .dark)
              · #contacto / #contact (fijo claro: no se funde con el pie)
              · style="padding-top:0"  (continuación de la anterior: mismo tono)
form()      el formulario va sin etiquetas visibles (ref. 4): copia el texto de
            cada <label> al placeholder y añade una opción-título al <select>.
            Las etiquetas siguen en el HTML, ocultas, para lectores de pantalla.
"""
import re

_SEC = re.compile(r'<section\b([^>]*)>')

def alternar(html):
    if '<main' not in html:
        return html
    tono = ['dark']                     # el hero de todas las páginas es oscuro

    def rep(m):
        attrs = m.group(1)
        cm = re.search(r'class="([^"]*)"', attrs)
        cls = cm.group(1).split() if cm else []
        ide = re.search(r'id="([^"]*)"', attrs)
        ide = ide.group(1) if ide else ''
        if 'def' in cls:
            tono[0] = 'white'; return m.group(0)
        if 'wine' in cls or 'foto' in cls:
            tono[0] = 'dark'; return m.group(0)
        if ide in ('contacto', 'contact') or 'contact-sec' in cls:
            tono[0] = 'white'; return m.group(0)
        if 'fijo' in cls:
            tono[0] = 'dark' if 'dark' in cls else 'white'; return m.group(0)
        if 'padding-top:0' in attrs:
            quiero = tono[0]
        else:
            quiero = 'white' if tono[0] == 'dark' else 'dark'
        tono[0] = quiero
        cls = [c for c in cls if c not in ('alt', 'dark')]
        if quiero == 'dark':
            cls.append('dark')
        nuevo = ' class="%s"' % ' '.join(cls) if cls else ''
        attrs = re.sub(r'\s*class="[^"]*"', '', attrs)
        return '<section%s%s>' % (nuevo, attrs)

    a = html.index('<main')
    return html[:a] + _SEC.sub(rep, html[a:])


def form(html):
    m = re.search(r'<form id="f">.*?</form>', html, re.S)
    if not m:
        return html
    f = m.group(0)
    labels = dict(re.findall(r'<label for="([^"]+)">([^<]+)</label>', f))

    def inp(mm):
        tag = mm.group(0)
        i = re.search(r'id="([^"]+)"', tag).group(1)
        lab = labels.get(i)
        if not lab:
            return tag
        req = '*' if ' required' in tag else ''
        ph = re.search(r'placeholder="([^"]*)"', tag)
        if mm.group(1) == 'textarea':
            texto = '%s%s · %s' % (lab, req, ph.group(1)) if ph else lab + req
        else:
            texto = lab + req          # el ejemplo no cabe en el campo: manda la etiqueta
        tag = re.sub(r'\s*placeholder="[^"]*"', '', tag)
        return tag.replace(' id="%s"' % i, ' id="%s" placeholder="%s"' % (i, texto), 1)

    f2 = re.sub(r'<(input|textarea)\b[^>]*>', inp, f)
    f2 = re.sub(r'<select id="(\w+)"([^>]*)>',
                lambda s: '<select id="%s"%s><option value="" disabled selected>%s</option>'
                          % (s.group(1), s.group(2), labels.get(s.group(1), '')), f2)
    f2 = re.sub(r'<label for="', '<label class="sr" for="', f2)
    return html.replace(f, f2)


def aplicar(html):
    return form(alternar(html))
