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
I['institucion'] = _ic('<path d="M12 3 3.5 8h17L12 3Z"/><path d="M5 10v8M9.6 10v8M14.4 10v8M19 10v8M3 21h18M4 18.5h16"/>')
I['bodega']  = _ic('<path d="M3 21V9.2L12 4l9 5.2V21"/><path d="M2 21h20"/><ellipse cx="12" cy="15.5" rx="4.2" ry="3.6"/><path d="M7.8 15.5h8.4M12 11.9v7.2"/>')
I['cerveza'] = _ic('<path d="M6 8h10v11a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V8Z"/><path d="M16 11h2a2 2 0 0 1 2 2v2.5a2 2 0 0 1-2 2h-2"/><path d="M6 8a2.6 2.6 0 0 1 2.4-3.6c.9-1.3 3-1.7 4.2-.6 1.6-.5 3.9.5 3.4 3.1V8"/><path d="M9.5 12v5.5M12.5 12v5.5"/>')
I['gota']    = _ic('<path d="M12 3s6.5 7 6.5 11.5a6.5 6.5 0 0 1-13 0C5.5 10 12 3 12 3Z"/>')
I['queso']   = _ic('<path d="M3 11.5 15.5 5l5.5 6.5V18a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-6.5Z"/><path d="M3 11.5h18"/><circle cx="8" cy="15" r="1.3"/><circle cx="15" cy="14.6" r="1.7"/>')
I['estrella']= _ic('<path d="m12 3 2.7 5.6 6.1.8-4.4 4.3 1 6.1L12 17l-5.4 2.8 1-6.1-4.4-4.3 6.1-.8L12 3Z"/>')
I['diamante']= _ic('<path d="M6.5 4h11L21 9.2 12 20.5 3 9.2 6.5 4Z"/><path d="M3 9.2h18M9.5 4 8 9.2l4 11.3 4-11.3L14.5 4"/>')
I['tablet']  = _ic('<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M11 18.5h2"/>')
I['monitor'] = _ic('<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/>')
I['camara']  = _ic('<path d="M4 8h3l1.6-2.4h6.8L17 8h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1Z"/><circle cx="12" cy="13.2" r="3.4"/>')

# ───────────────────────── estructura ─────────────────────────
SECTORES = [
 ('Concursos de cata','vino','trofeo','/concursos-de-cata/','Organizacion de certamenes de cata.'),
 ('Escuelas de cata','aove','birrete','/escuelas-de-cata/','Escuelas, formadores y cursos.'),
 ('Bodegas y productores','esp','bodega','/bodegas/','Registro interno y seleccion de muestras.'),
 ('Almazaras y paneles','cerv','oliva','/aove/','Paneles y concursos de aceite de oliva virgen extra.')]

CASOS = [
 ('Catas privadas','privado','/catas-privadas/','Catadores y formadores que hacen catas dirigidas.'),
 ('Suite 360','diamante','/cataris-suite-360/','Sistema presencial a medida para certamenes.'),
 ('Servicios','llave','/servicios-concursos-de-cata/','Inscripciones, muestras, fotografía, cartelería y resultados.')]

PAGS = ['/', '/concursos-de-cata/', '/escuelas-de-cata/', '/bodegas/', '/aove/',
        '/catas-privadas/', '/cataris-suite-360/', '/servicios-concursos-de-cata/', '/pagina-web-para-concursos-de-cata/', '/contacto/',
        '/cata-de-vinos/', '/cata-de-aceite/', '/cata-de-espirituosos/',
        '/precios/', '/demo/', '/en/', '/pt/', '/pt/concursos-de-vinhos/',
        '/pt/escolas-de-prova/', '/pt/precos/']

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
  'id': 'cataris', 'nombre': 'Cataris Basic', 'eslogan': 'Simple y rápido',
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
    'Todo lo de Cataris Basic',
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
  'id': 'premium', 'nombre': 'Cataris Suite 360', 'eslogan': 'El concurso entero, con nosotros dentro',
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
    'Difusión en redes sociales y fotografía del certamen',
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

# ───────────────────────── logotipo horizontal ─────────────────────────
# Copa con racimo + CATARIS en Cinzel + descriptor justificado al mismo ancho.
# Los colores salen del CSS (.lg y .fbrand .lg), así sirve en la cabecera
# blanca y en el pie oscuro con el mismo marcado.
def logo(desc):
    return ('<svg class="lg" viewBox="0 0 560 170" role="img" aria-label="Cataris">'
      '<g transform="translate(-154 -70)">'
      '<path class="w" d="M169 136C182 129 196 143 231 133C230 160 222 172 200 178C178 172 170 160 169 136Z"/>'
      '<path class="l" d="M168 92C164 130 170 170 200 178C230 170 236 130 232 92M200 178V222M180 223H220"/>'
      '<path class="fs" d="M229 184Q231 174 242 171"/>'
      '<path class="f" d="M242 171C250 158 266 158 272 164C264 176 252 178 242 171Z"/>'
      '<g class="f"><circle cx="216" cy="190" r="5.6"/><circle cx="229" cy="190" r="5.6"/>'
      '<circle cx="242" cy="190" r="5.6"/><circle cx="222.5" cy="201.5" r="5.6"/>'
      '<circle cx="235.5" cy="201.5" r="5.6"/><circle cx="229" cy="213" r="5.6"/></g></g>'
      '<text class="n" x="150" y="92" textLength="384" lengthAdjust="spacing" font-size="72">CATARIS</text>'
      '<text class="d" x="152" y="140" textLength="380" lengthAdjust="spacing" font-size="26">%s</text>'
      '</svg>') % desc

# ───────────────────────── favicon ─────────────────────────
# Copa sola (sin racimo: a 16 px es ruido) en blanco sobre disco granate.
# Sustituye al FAV de _a.json; lo usan layout, p_en, p_pt y p_demo.
import base64 as _b64
FAV = _b64.b64encode((
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
  '<circle cx="200" cy="200" r="200" fill="#8B173A"/>'
  '<g transform="translate(200 200) scale(2) translate(-200 -159)">'
  '<path fill="#fff" d="M169 136C182 129 196 143 231 133C230 160 222 172 200 178C178 172 170 160 169 136Z"/>'
  '<path fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" '
  'd="M168 92C164 130 170 170 200 178C230 170 236 130 232 92M200 178V222M180 223H220"/>'
  '</g></svg>').encode()).decode()
