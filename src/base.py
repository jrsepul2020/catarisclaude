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
# iconos del pie y del formulario: uno por tipo de enlace
I['mail']    = _ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>')
I['tel']     = _ic('<path d="M5 3.5h3.2l1.6 4.3-2.2 1.4a11 11 0 0 0 5.2 5.2l1.4-2.2 4.3 1.6V17a2 2 0 0 1-2.2 2A15.5 15.5 0 0 1 3 5.7 2 2 0 0 1 5 3.5Z"/>')
I['pin']     = _ic('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.4"/>')
I['play']    = _ic('<circle cx="12" cy="12" r="9"/><path d="m10 8.6 5.2 3.4-5.2 3.4V8.6Z"/>')
I['flecha']  = _ic('<path d="M5 12h14M13 6l6 6-6 6"/>')
I['cookie']  = _ic('<path d="M12 3a9 9 0 1 0 9 9 3 3 0 0 1-3.4-3.4A3 3 0 0 1 14.4 5 3 3 0 0 1 12 3Z"/><circle cx="8.5" cy="11" r=".9"/><circle cx="12" cy="15.5" r=".9"/><circle cx="15.5" cy="13" r=".9"/>')
I['camara']  = _ic('<path d="M4 8h3l1.6-2.4h6.8L17 8h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1Z"/><circle cx="12" cy="13.2" r="3.4"/>')

# ───────────────────────── estructura ─────────────────────────
SECTORES = [
 ('Cata de vinos','vino','uva','/cata-de-vinos/','Ficha de 100 o 20 puntos, por categorías y añadas. Tintos, blancos, rosados, espumosos y generosos.'),
 ('Cata de aceites','aove','oliva','/cata-de-aceite/','Frutado, amargo y picante, con sus defectos. Para concursos y para paneles que catan todo el año.'),
 ('Cata de espirituosos','esp','copa','/cata-de-espirituosos/','Destilados, licores y vinos generosos, con sus escalas y sus descriptores propios.'),
 ('Cata de otros productos','cerv','mas','/#solucion','Cerveza, café, queso, conservas o agua. Cualquier producto con ficha sensorial.')]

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


# ─────────────────────────── LAS TRES SOLUCIONES ───────────────────────────
# Fuente única. Ninguna característica debe aparecer en la web sin la solución
# a la que pertenece: lo que solo hace el Premium no puede leerse como si lo
# hiciera el producto simple.

SOLUCIONES = [
 {
  'id': 'cataris', 'nombre': 'Cataris', 'eslogan': 'Simple y rápido',
  'para': 'Escuelas de cata, catas privadas en bodegas y organismos, concursos pequeños y paneles.',
  'resumen': 'Creas la sesión tú mismo en dos minutos, los catadores puntúan con su móvil y al cerrar '
             'tienes los resultados. Nada más, y nada menos.',
  'precio': 'Desde 149 € por concurso', 'precio_nota': 'Gratis hasta 10 muestras',
  'incluye': [
    'Creas la sesión tú, sin hablar con nadie',
    'Fichas preparadas para vino, aceite y espirituosos',
    'Códigos ciegos automáticos y etiquetas en PDF',
    'Los catadores entran por enlace o QR, sin instalar ni registrarse',
    'Puntuación, clasificación y medallas según los umbrales que pongas',
    'Comparativa de cada catador con la media del grupo',
    'Exportación en PDF y en hoja de cálculo',
  ],
  'no_incluye': ['Mesas y tandas', 'Ficha a medida de un reglamento', 'Marca blanca',
                 'Funcionamiento sin internet'],
  'cta': ('Ver precios', '/precios/'),
  'foto': 'Aula de una escuela de cata: alumnos con copas de vino y el móvil en la mano. Luz natural lateral, plano medio.',
 },
 {
  'id': 'pro', 'nombre': 'Cataris Pro', 'eslogan': 'A medida de tu reglamento',
  'para': 'Concursos con bases propias, consejos reguladores y asociaciones que necesitan mesas y jurado.',
  'resumen': 'La ficha se construye según tu reglamento y el concurso se organiza en mesas y tandas, '
             'con presidente de mesa y panel de dirección en directo.',
  'precio': 'Presupuesto', 'precio_nota': 'Según el reglamento y el número de mesas',
  'incluye': [
    'Todo lo de Cataris',
    'Ficha a medida de las bases del concurso',
    'Mesas, tandas y presidente de mesa',
    'Incidencias: recatar, posponer o anular una muestra',
    'Panel de dirección con el avance de cada mesa en tiempo real',
    'Marca blanca: tu nombre, tu logotipo y tus colores',
    'Trazabilidad de cada puntuación con su catador, su mesa y su hora',
  ],
  'no_incluye': ['Equipamiento', 'Servidor local en sala', 'Nuestra presencia en el concurso'],
  'cta': ('Pedir presupuesto', '/#contacto'),
  'foto': 'Mesa de jurado de un concurso: presidente de mesa revisando una tablet, copas alineadas con su código ciego.',
 },
 {
  'id': 'premium', 'nombre': 'Cataris Pro Premium', 'eslogan': 'El concurso entero, con nosotros dentro',
  'para': 'Certámenes de varias jornadas, con inscripciones, equipamiento y sede sin cobertura.',
  'resumen': 'La solución completa para un certamen: desde las inscripciones hasta la entrega de premios, '
             'con equipamiento y con nosotros en la sala durante las jornadas.',
  'precio': 'Presupuesto', 'precio_nota': 'Según jornadas, sede y alcance',
  'incluye': [
    'Todo lo de Cataris Pro',
    'Web de inscripciones y gestión de muestras recibidas',
    'Servidor local en sala: funciona sin internet',
    'Tablets y equipamiento de red',
    'Nuestra presencia durante las jornadas',
    'Análisis sensorial, gráficos e informe por muestra para el productor',
  ],
  'no_incluye': [],
  'cta': ('Hablemos', '/#contacto'),
  'foto': 'Sala de un certamen con varias mesas, tablets y personal técnico. Plano general, luz cálida, gente trabajando.',
  'nota': 'Disponible en España y Portugal.',
 },
]

def sol(sid):
    return next(s for s in SOLUCIONES if s['id'] == sid)

# Lo único que es cierto en las tres. Si una frase no cabe aquí, lleva apellido.
COMUN = [
 ('doc',    'La ficha que necesites',
            'Fichas preparadas para vino, aceite y espirituosos, adaptables a las fichas oficiales '
            'internacionales o a la vuestra.'),
 ('escudo', 'Cata a ciegas',
            'Códigos de muestra generados automáticamente y etiquetas en PDF listas para pegar.'),
 ('movil',  'Sin instalar nada',
            'El catador abre un enlace o escanea un QR desde su móvil. Ni cuenta, ni contraseña, ni app.'),
 ('calc',   'Las cuentas, hechas',
            'Criterios ponderados, puntuación total y media por muestra, sin hojas de cálculo.'),
 ('medalla','Clasificación y medallas',
            'Con los umbrales que fije cada organización, y con límite de premiados si hace falta.'),
 ('desc',   'Resultados exportables',
            'Clasificaciones y fichas individuales en PDF y en hoja de cálculo.'),
]
