# -*- coding: utf-8 -*-
import json, os
A = json.load(open(os.path.join(os.path.dirname(__file__), '_a.json')))
MARK, FAV, I = A['MARK'], A['FAV'], A['I']
D   = 'https://cataris.pro'
TEL = '644 96 42 57'
TELR= '+34644964257'
WA  = '34644964257'
WAM = 'Hola%2C%20me%20interesa%20Cataris.'
MAIL= 'info@cataris.pro'

# ───────────────────────── iconos extra ─────────────────────────
def _ic(p):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>')
I['botella'] = _ic('<path d="M10 2h4v4.2c0 .9.3 1.7.9 2.4l.9 1.1c.8.9 1.2 2 1.2 3.2V20a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2v-7.1c0-1.2.4-2.3 1.2-3.2l.9-1.1c.6-.7.9-1.5.9-2.4V2Z"/><path d="M7 14h10"/>')
I['nariz']   = _ic('<path d="M13 3c-1.6 2-2 4.3-2 6.4 0 1.6-.6 2.4-1.6 3.4-.9.9-1.4 1.6-1.4 2.6 0 1 .8 1.6 1.7 1.6H11"/><path d="M9.5 20.5c1.3.9 3.2 1 4.8.4 2-.8 3.2-2.6 3.2-4.7"/>')
I['grafico'] = _ic('<path d="M3 20h18"/><rect x="5" y="11" width="3.4" height="6" rx="1"/><rect x="10.3" y="7" width="3.4" height="10" rx="1"/><rect x="15.6" y="13" width="3.4" height="4" rx="1"/>')
I['euro']    = _ic('<circle cx="12" cy="12" r="9"/><path d="M15.5 9a4.3 4.3 0 0 0-6.6 1.6c-.6 1.4-.6 3.4 0 4.8A4.3 4.3 0 0 0 15.5 17"/><path d="M7.5 11h5M7.5 13.6h5"/>')
I['rayo']    = _ic('<path d="M13 2 4.5 13.2h6.2L10 22l8.8-11.4h-6.2L13 2Z"/>')
I['globo']   = _ic('<circle cx="12" cy="12" r="9"/><path d="M3.2 9.6h17.6M3.2 14.4h17.6"/><path d="M12 3c2.4 2.4 3.6 5.4 3.6 9s-1.2 6.6-3.6 9c-2.4-2.4-3.6-5.4-3.6-9s1.2-6.6 3.6-9Z"/>')
I['tabla']   = _ic('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9.5h18M3 15h18M9 4v16"/>')
I['llave']   = _ic('<circle cx="8" cy="8.4" r="4.4"/><path d="m11.2 11.6 8.3 8.3"/><path d="m16.3 16.7 2-2"/><path d="m18.6 19 1.8-1.8"/>')
I['privado'] = _ic('<rect x="4.5" y="10.5" width="15" height="10.5" rx="2.4"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/><path d="M12 14.6v2.4"/>')
I['uva']     = _ic('<circle cx="9.1" cy="12" r="2.1"/><circle cx="14.9" cy="12" r="2.1"/><circle cx="12" cy="16" r="2.1"/><circle cx="7.4" cy="16" r="2.1"/><circle cx="16.6" cy="16" r="2.1"/><circle cx="12" cy="20" r="2.1"/><path d="M12 9.6V4M12 4c1.7 0 3.2-.9 3.2-.9"/>')

# ───────────────────────── estructura ─────────────────────────
SECTORES = [
 ('Vinos','vino','uva','/cata-de-vinos/','Ficha OIV de 100 o 20 puntos, por categorías y añadas. Tintos, blancos, rosados, espumosos y generosos.'),
 ('Aceite · AOVE','aove','oliva','/cata-de-aceite/','Frutado, amargo y picante según el método del COI. Para concursos y para paneles que catan todo el año.'),
 ('Espirituosos','esp','copa','/cata-de-espirituosos/','Destilados, licores y vinos generosos, con sus escalas y sus descriptores propios.'),
 ('Otros productos','cerv','mas','/#solucion','Cerveza, café, queso, conservas o agua. Cualquier producto con ficha sensorial.')]

CASOS = [
 ('Concursos de cata','trofeo','/concursos-de-cata/','Consejos reguladores, denominaciones de origen, asociaciones de catadores y certámenes internacionales.'),
 ('Escuelas de cata','birrete','/escuelas-de-cata/','Escuelas de sumillería, cursos, paneles en formación y asociaciones que catan durante todo el año.'),
 ('Catas privadas','privado','/catas-privadas/','Bodegas, almazaras, distribuidores y vinotecas que evalúan sus muestras o seleccionan referencias.')]

PAGS = ['/', '/cata-de-vinos/', '/cata-de-aceite/', '/cata-de-espirituosos/', '/concursos-de-cata/',
        '/escuelas-de-cata/', '/catas-privadas/', '/precios/', '/demo/', '/en/',
        '/pt/', '/pt/concursos-de-vinhos/', '/pt/escolas-de-prova/', '/pt/precos/']

# Equivalencias reales entre idiomas. Solo se declara hreflang donde la página
# existe de verdad en el otro idioma: anunciar equivalencias falsas no sirve de nada.
_HOME = {'es-ES': '/', 'en': '/en/', 'pt-PT': '/pt/'}
ALT = {
 '/': _HOME, '/en/': _HOME, '/pt/': _HOME,
 '/precios/':                {'es-ES': '/precios/',           'pt-PT': '/pt/precos/'},
 '/pt/precos/':              {'es-ES': '/precios/',           'pt-PT': '/pt/precos/'},
 '/concursos-de-cata/':      {'es-ES': '/concursos-de-cata/', 'pt-PT': '/pt/concursos-de-vinhos/'},
 '/pt/concursos-de-vinhos/': {'es-ES': '/concursos-de-cata/', 'pt-PT': '/pt/concursos-de-vinhos/'},
 '/escuelas-de-cata/':       {'es-ES': '/escuelas-de-cata/',  'pt-PT': '/pt/escolas-de-prova/'},
 '/pt/escolas-de-prova/':    {'es-ES': '/escuelas-de-cata/',  'pt-PT': '/pt/escolas-de-prova/'},
}

def hreflang(url):
    m = ALT.get(url)
    if not m:
        return ''
    out = ''.join('<link rel="alternate" hreflang="%s" href="%s%s">\n' % (k, D, v)
                  for k, v in m.items())
    return out + '<link rel="alternate" hreflang="x-default" href="%s%s">\n' % (D, m['es-ES'])
