# -*- coding: utf-8 -*-
from layout import page, contacto, foto, banda_foto
from base import D, I
import geo


# ───────────── bloques con el estilo de servicios ─────────────

def _crumbs(items):
    out = ['<a href="/">Inicio</a>']
    for n, u in items:
        out.append('<a href="%s">%s</a>' % (u, n) if u else n)
    return '<p class="crumb">%s</p>' % ' &rsaquo; '.join(out)


def _cab(crumbs, eyebrow, h1, lead, cta=('/contacto/', 'Solicitar información'), ph=None, img=None):
    """Cabecera oscura. Con ph, foto a la derecha."""
    tx = ('%s<p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p>'
          '<div class="hero-cta"><a class="btn btn-p" href="%s">%s &rarr;</a></div>'
          % (_crumbs(crumbs) if crumbs is not None else '', eyebrow, h1, lead, cta[0], cta[1]))
    if ph:
        return ('<section class="fijo dark srv-hero"><div class="wrap wc-hero-g"><div>%s</div>'
                '<div class="wc-hero-ph">%s</div></div></section>' % (tx, foto(ph, img)))
    return '<section class="fijo dark srv-hero"><div class="wrap">%s</div></section>' % tx


def _intro(eyebrow, h2, parrafos):
    return ('<section class="fijo srv-intro"><div class="wrap srv-intro-g">'
            '<div><p class="eyebrow">%s</p><h2>%s</h2></div><div>%s</div></div></section>'
            % (eyebrow, h2, ''.join('<p class="lead">%s</p>' % p for p in parrafos)))


def _destacado(eyebrow, h2, items, link=None):
    """items: [(negrita, texto)]"""
    lis = ''.join('<li><b>%s</b> %s</li>' % it for it in items)
    a = '<a class="srv-go" href="%s">%s &rarr;</a>' % link if link else ''
    return ('<section class="fijo srv-indep-sec"><div class="wrap"><div class="srv-indep">'
            '<div class="srv-indep-h"><p class="eyebrow">%s</p><h2>%s</h2>%s</div>'
            '<ul>%s</ul></div></div></section>' % (eyebrow, h2, a, lis))


def _fcard(ic, titulo, texto, ph, link=('/contacto/', 'Solicitar información'), img=None, cid=None):
    return ('<article class="srv-card"%s><div class="srv-ph">%s<div class="srv-ic">%s</div></div>'
            '<div class="srv-bd"><h3>%s</h3><p>%s</p><a class="srv-go" href="%s">%s &rarr;</a></div></article>'
            % (' id="%s"' % cid if cid else '', foto(ph, img), I[ic], titulo, texto, link[0], link[1]))


def _lista(eyebrow, h2, lead, cards):
    return ('<section class="fijo srv-list"><div class="wrap">'
            '<div class="srv-list-h"><p class="eyebrow">%s</p><h2>%s</h2><p class="lead">%s</p></div>'
            '<div class="srv-grid">%s</div></div></section>' % (eyebrow, h2, lead, ''.join(cards)))


def _pasos(eyebrow, h2, pasos):
    return ('<section class="fijo dark srv-steps"><div class="wrap"><p class="eyebrow">%s</p><h2>%s</h2>'
            '<div class="pasos">%s</div></div></section>'
            % (eyebrow, h2, ''.join('<div class="paso"><div class="n">%d</div><h3>%s</h3><p>%s</p></div>'
                                    % (i + 1, t, p) for i, (t, p) in enumerate(pasos))))


PASOS_CASO = [
    ('Nos cuentas tu cata', 'Qué catáis, cuántas muestras, cuánta gente y con qué frecuencia.'),
    ('Vemos qué encaja', 'Revisamos tu caso con la base de software que ya existe.'),
    ('Te enviamos la propuesta', 'Más información y condiciones según lo que necesites.'),
]

YA_EXISTE = [
    ('En cualquier dispositivo.', 'La ficha funciona en móvil, tablet y ordenador, iPhone y Android.'),
    ('Ficha configurable.', 'Criterios, escalas y ponderaciones según tu forma de catar.'),
    ('Registro e histórico.', 'Notas de cata, histórico y perfil organoléptico de cada muestra.'),
]


def home():
    sectores = [
        _fcard('trofeo', 'Concursos de cata',
               'Cata a ciegas con códigos, jurado sin papel y resultados ordenados al terminar la jornada.',
               'Mesa de jurado catando en un concurso', ('/concursos-de-cata/', 'Ver concursos')),
        _fcard('birrete', 'Escuelas de cata',
               'Que cada alumno tenga registro de lo que cata y que la clase deje algo escrito.',
               'Alumnos catando en un aula de formación', ('/escuelas-de-cata/', 'Ver escuelas')),
        _fcard('bodega', 'Bodegas y productores',
               'Registro interno de lo catado, comparación de partidas y añadas y decisiones con rastro.',
               'Enólogo catando muestras de depósito en bodega', ('/bodegas/', 'Ver bodegas')),
        _fcard('oliva', 'Almazaras y paneles de aceite',
               'Atributos, defectos e histórico de campaña en un solo sitio.',
               'Panel de cata de aceite con copas azules', ('/aove/', 'Ver AOVE')),
        _fcard('privado', 'Catas privadas y dirigidas',
               'Que quien asiste a la cata se lleve una ficha real a casa.',
               'Cata dirigida con un grupo pequeño', ('/catas-privadas/', 'Ver catas privadas')),
        _fcard('llave', 'Servicios para concursos',
               'Inscripciones, gestión de muestras, fotografía, cartelería y web del certamen.',
               'Organización preparando las muestras del concurso', (SERVICIOS_URL, 'Ver servicios')),
    ]
    virtus = (
        '<section id="virtus" class="fijo caso-sec"><div class="caso">'
        '<div class="ph" style="background-image:url(\'/img/hero.webp\')"><div class="tx">'
        '<p class="eyebrow">De dónde sale esto</p><h2 class="caso-title">International Awards Virtus</h2>'
        '<p>Cataris nace del trabajo dentro de un concurso internacional. '
        'De ahí sale la parte presencial y la manera de plantear el software.</p>'
        '</div></div>'
        '<div class="rt"><h3>Lo que se resolvió allí</h3><ul class="chk">'
        '<li>Gestión de muestras y puntuaciones durante el certamen</li>'
        '<li>Registro de la cata dentro de la propia jornada</li>'
        '<li>Montaje técnico adaptado a la sede</li>'
        '<li>Acompañamiento presencial cuando hace falta estar allí</li></ul></div></div></section>'
    )
    body = (
        _cab(None, 'Software de cata · Sevilla', 'Software de cata y sistema presencial para certámenes',
             'Cataris nace del trabajo en catas y concursos. Hoy mostramos una base de software de cata '
             'y un servicio presencial que se estudia caso por caso.',
             ph='Jurado puntuando desde la tablet durante una cata')
        + _intro('Lo que enseñamos ahora', 'Una aplicación de cata que se adapta a tu forma de catar',
                 ['Mostramos una base de software de cata con criterios y escalas configurables, registro '
                  'de muestras, histórico de catas, notas y perfil organoléptico.',
                  'No todas las catas piden lo mismo. Cuéntanos la tuya y vemos juntos qué encaja y qué '
                  'habría que estudiar.'])
        + _destacado('Lo que ya existe', 'Una sola app de cata, en cualquier dispositivo', YA_EXISTE,
                     ('/contacto/', 'Solicitar información'))
        + _lista('Para quién puede servir', 'No todas las catas se parecen',
                 'Un concurso, una clase y el control interno de una bodega no tienen nada que ver. '
                 'Estas son las situaciones que conocemos.', sectores)
        + banda_foto('Cuando hay que estar allí, estamos',
                     'Sala de un certamen con las tablets del jurado preparadas', eyebrow='Cataris Suite 360')
        + _intro('El sistema presencial', 'Cataris Suite 360 para certámenes de varias jornadas',
                 ['Para un certamen de varias jornadas montamos el sistema completo en sala: equipamiento, '
                  'red propia y presencia técnica durante los días de cata.',
                  'No es un producto de catálogo. Se plantea según reglamento, sede y necesidades, y se '
                  'presupuesta a medida. <a class="srv-go" href="/cataris-suite-360/">Ver Suite 360 &rarr;</a>'])
        + virtus
        + _pasos('Cómo empezamos', 'De tu consulta a la propuesta', PASOS_CASO)
        + contacto('Cuéntanos qué catas',
                   'No hace falta que sepas lo que necesitas. Dinos qué vais a catar, cuánta gente sois y con '
                   'qué frecuencia, y te decimos si encaja.')
    )
    return page('/', 'Cataris | Software de cata', 'Software de cata y sistema presencial para certámenes.',
                body, geo.grafo(geo.org(), geo.sw()))


def _interior(url, nombre, eyebrow, h1, lead, ph_hero, intro_h2, intro, cards_h2, cards, banda,
              cierre, extra=''):
    """cards: [(icono, título, texto, foto[, enlace])] · banda: (titular, foto)"""
    tarjetas = [_fcard(*c) for c in cards]
    body = (
        _cab([(nombre, None)], eyebrow, h1, lead, ph=ph_hero)
        + _intro('Lo que suele pasar', intro_h2, intro)
        + _destacado('Lo que ya existe', 'La base de la aplicación de cata', YA_EXISTE)
        + _lista('Lo que se puede plantear', cards_h2,
                 'Cada caso se estudia por separado. Esto es lo que se puede plantear contigo.', tarjetas)
        + banda_foto(banda[0], banda[1], eyebrow=nombre)
        + extra
        + _pasos('Cómo empezamos', 'De tu consulta a la propuesta', PASOS_CASO)
        + contacto(cierre, 'Cuéntanos tu caso y te enviamos más información y condiciones.')
    )
    ld = geo.grafo(geo.org(), geo.sw(), geo.web(url, h1, lead, [('Inicio', '/'), (nombre, url)]))
    return page(url, h1 + ' | Cataris', lead, body, ld)


def concursos():
    extra = _destacado('Además del software', 'Servicios para concursos de cata', [
        ('Web e inscripciones.', 'La página del certamen y la recogida de muestras inscritas.'),
        ('Fotografía y cartelería.', 'Jornadas, jurado, diplomas y etiquetas de medalla.'),
        ('Por separado.', 'Cada servicio se solicita de forma independiente.'),
    ], (SERVICIOS_URL, 'Ver servicios para concursos'))
    return _interior(
        '/concursos-de-cata/', 'Concursos de cata', 'Concursos', 'Software para concursos de cata',
        'Un concurso no falla por la cata: falla en lo de después. Te ayudamos a plantear la parte '
        'digital de tu certamen.',
        'Jurado de un concurso puntuando muestras a ciegas',
        'Lo difícil empieza cuando termina la cata',
        ['Las fichas en papel se pasan a una hoja de cálculo que tarda días y deja huecos cuando '
         'llega una reclamación.',
         'Con un software para concursos de cata, la puntuación queda registrada en el momento y la '
         'organización trabaja sobre datos ordenados.'],
        'Un software de cata pensado para tu concurso',
        [('escudo', 'Cata a ciegas', 'Se puede plantear la cata a ciegas con códigos y etiquetas para las muestras.',
          'Copas numeradas con códigos de cata a ciegas'),
         ('tablet', 'Puntuación digital', 'Se puede plantear que el jurado puntúe desde tablet o móvil.',
          'Catador puntuando en tablet'),
         ('doc', 'Ficha según tus bases', 'Se puede estudiar una ficha adaptada a las bases del concurso.',
          'Ficha de cata en pantalla con los criterios del concurso'),
         ('medalla', 'Resultados', 'Se puede preparar la salida de resultados y documentos del certamen.',
          'Listado de medallas del concurso'),
         ('lista', 'Trazabilidad', 'Se puede definir el nivel de trazabilidad que necesite la organización.',
          'Registro de puntuaciones por muestra'),
         ('llave', 'Servicios aparte', 'Inscripciones, fotografía o web del concurso, por separado.',
          'Mesa de recepción de muestras del concurso', (SERVICIOS_URL, 'Ver servicios'))],
        ('No hay dos concursos iguales', 'Entrega de premios de un concurso de cata'),
        '¿Organizas un concurso de cata?', extra)


def escuelas():
    return _interior(
        '/escuelas-de-cata/', 'Escuelas de cata', 'Escuelas', 'Cataris para escuelas y cursos de cata',
        'En una clase se dice mucho y se queda escrito poco. Una app de cata para que cada alumno '
        'guarde lo que cata.',
        'Alumnos catando con el móvil en un curso',
        'El alumno aprende, pero no se lleva registro',
        ['En un curso de cata se prueban muchas muestras y se explica mucho. Al terminar, el alumno '
         'no tiene un registro claro de lo que ha catado.',
         'Con una aplicación de cata, cada sesión queda guardada y el alumno puede repasar su '
         'evolución durante el curso.'],
        'Una aplicación de cata para tus cursos',
        [('lista', 'Histórico del alumno', 'Se puede guardar el histórico de cada alumno durante el curso.',
          'Alumno revisando sus catas en el móvil'),
         ('doc', 'Tu propia ficha', 'Se puede trabajar con la ficha de tu escuela, no con una genérica.',
          'Ficha de cata de la escuela en pantalla'),
         ('nariz', 'Perfil organoléptico', 'Se puede registrar el perfil organoléptico de cada muestra.',
          'Gráfico de perfil organoléptico de una muestra'),
         ('grafico', 'Evolución', 'Se puede revisar la evolución del alumno a lo largo del tiempo.',
          'Profesor revisando el progreso de la clase'),
         ('birrete', 'Seguimiento', 'La forma de seguimiento se estudia según el curso.',
          'Aula de cata preparada para la clase'),
         ('movil', 'En su móvil', 'El alumno cata desde su propio móvil, tablet u ordenador.',
          'Alumna puntuando desde el móvil')],
        ('Que la clase deje algo escrito', 'Clase de cata con copas y fichas'),
        'Si das cursos, cuéntanos cómo trabajas ahora')


def bodegas():
    return _interior(
        '/bodegas/', 'Bodegas y productores', 'Bodegas', 'Cataris para bodegas y productores',
        'En muchas bodegas se cata más de lo que se escribe. Un software de cata para dejar rastro '
        'de cada decisión.',
        'Enólogo catando muestras de depósito',
        'Se decide, pero el motivo se pierde',
        ['Se cata para decidir sobre lotes, depósitos y añadas, pero a los pocos meses nadie recuerda '
         'por qué se tomó cada decisión.',
         'Con un registro de cata interno, cada valoración queda guardada con su fecha y su muestra.'],
        'Un software de cata para el control interno',
        [('uva', 'Añada y partida', 'Se puede registrar lo catado con añada, partida y fecha.',
          'Muestras de distintas partidas en la sala de cata'),
         ('doc', 'Tu ficha interna', 'Se puede trabajar con la ficha interna de la bodega.',
          'Ficha interna de cata en tablet'),
         ('tabla', 'Comparar', 'Se puede comparar lotes, depósitos o añadas.',
          'Comparativa de muestras en pantalla'),
         ('nariz', 'Perfil organoléptico', 'Se puede revisar el perfil organoléptico entre muestras.',
          'Copas de vino alineadas para comparar'),
         ('lista', 'Rastro', 'Se puede dejar rastro de todo el proceso de cata.',
          'Histórico de catas de la bodega'),
         ('bodega', 'En la bodega', 'Desde móvil, tablet u ordenador, donde se cate.',
          'Cata junto a los depósitos')],
        ('Cada decisión, con su porqué', 'Sala de barricas de una bodega'),
        'Cuéntanos cómo catáis ahora')


def aove():
    return _interior(
        '/aove/', 'Almazaras y paneles', 'AOVE', 'Cataris para almazaras y paneles de aceite',
        'El aceite se cata de otra manera y durante toda la campaña. Una aplicación de cata '
        'configurable para tu panel.',
        'Panel de cata de aceite con copas azules',
        'No es una cata al año: es toda la campaña',
        ['Un panel de aceite trabaja con atributos, defectos y medianas, y necesita un histórico '
         'continuo de la campaña.',
         'Con una ficha configurable, el panel trabaja con sus propios criterios y guarda cada '
         'sesión en un solo sitio.'],
        'Una aplicación de cata para paneles de AOVE',
        [('oliva', 'Atributos y defectos', 'Se puede configurar una ficha con los atributos y defectos de tu panel.',
          'Ficha de cata de aceite en pantalla'),
         ('calc', 'Cálculo y resultados', 'Se puede estudiar el cálculo y la salida de resultados según el panel.',
          'Resultados de una sesión de panel'),
         ('reloj', 'Histórico de campaña', 'Se puede guardar el histórico de campaña en un solo sitio.',
          'Muestras de aceite de la campaña'),
         ('doc', 'Hoja de perfil', 'Se puede preparar una hoja de perfil por sesión.',
          'Hoja de perfil de un aceite'),
         ('escudo', 'Sin certificar', 'No certificamos: la decisión y la firma son del jefe de panel.',
          'Jefe de panel revisando la sesión'),
         ('tablet', 'En cualquier dispositivo', 'Los catadores puntúan desde móvil, tablet u ordenador.',
          'Catador de aceite puntuando en tablet')],
        ('Toda la campaña, en un solo sitio', 'Almazara durante la campaña de aceite'),
        'Si tenéis panel, este caso nos interesa especialmente')


def privadas():
    return _interior(
        '/catas-privadas/', 'Catas privadas', 'Catas privadas', 'Cataris para catas privadas y dirigidas',
        'Una cata dirigida dura dos horas y luego casi todo se olvida. Una app de cata para que el '
        'asistente se lleve su ficha.',
        'Cata dirigida con un grupo pequeño',
        'El asistente se va con recuerdos, no con una ficha',
        ['En una cata privada se explica mucho en poco tiempo. Sin registro, quien asiste se lleva '
         'recuerdos pero nada útil para después.',
         'Con una aplicación de cata en el móvil, cada asistente puntúa mientras cata y conserva lo '
         'que ha vivido.'],
        'Una app de cata para tus catas dirigidas',
        [('movil', 'Desde el móvil', 'Se puede puntuar desde el móvil mientras se cata.',
          'Asistente puntuando desde el móvil'),
         ('doc', 'Ficha para llevar', 'Se puede preparar una salida final para el asistente.',
          'Ficha final de la cata en pantalla'),
         ('nariz', 'Perfil organoléptico', 'Se puede apoyar la explicación con el perfil organoléptico.',
          'Gráfico de perfil de un vino'),
         ('lista', 'Registro del formador', 'Se puede guardar registro de las catas dirigidas para el formador.',
          'Formador preparando la cata'),
         ('copa', 'Cualquier producto', 'Vino, aceite, espirituosos u otro producto catable.',
          'Mesa preparada para una cata privada'),
         ('gente', 'Grupos pequeños', 'Pensado para catas con grupos reducidos.',
          'Grupo de amigos en una cata')],
        ('Que la cata no se olvide', 'Copas servidas en una cata privada'),
        'Si haces catas privadas, hablamos')


def suite360():
    return _interior(
        '/cataris-suite-360/', 'Cataris Suite 360', 'Suite 360', 'Cataris Suite 360 · el certamen completo',
        'Para concursos de varias jornadas, el software es solo una parte. Montamos el sistema en '
        'sala y estamos allí.',
        'Sala de un certamen con las tablets del jurado preparadas',
        'Hay que montar sala, red y dispositivos',
        ['En un certamen de varias jornadas hay que preparar sala, red y dispositivos, y resolver '
         'incidencias en directo mientras el jurado cata.',
         'Cataris Suite 360 se usó durante 4 años en International Awards Virtus.'],
        'El certamen completo, en sala',
        [('doc', 'Ficha según reglamento', 'Se puede definir la ficha según el reglamento del certamen.',
          'Ficha del certamen en tablet'),
         ('wifi', 'Red propia', 'Se puede montar equipamiento y red propia en sala.',
          'Equipo de red montado en la sala'),
         ('tablet', 'Dispositivos', 'Se pueden preparar los dispositivos del jurado.',
          'Tablets del jurado cargando antes de la jornada'),
         ('gente', 'Presencia técnica', 'Se puede cubrir presencia técnica durante las jornadas.',
          'Técnico atendiendo una mesa del jurado'),
         ('euro', 'A medida', 'Cada certamen se presupuesta por sede, jornadas y muestras.',
          'Plano de la sala del certamen'),
         ('llave', 'Servicios aparte', 'Inscripciones, fotografía y web, si se necesitan.',
          'Organización del certamen preparando la jornada', (SERVICIOS_URL, 'Ver servicios'))],
        ('Cuatro años en Virtus', 'Jurado de International Awards Virtus en sala'),
        'Dinos fechas, sede y número de muestras')


SERVICIOS_URL = '/servicios-concursos-de-cata/'

# (fase, [(id, icono, nombre, texto)])
SERVICIOS = [
 ('Antes del concurso', [
  ('web-inscripciones', 'globo', 'Web de inscripciones',
   'Formulario de inscripción para bodegas y productores, cobro de las cuotas y un listado '
   'ordenado de lo inscrito, listo para preparar el día de la cata.'),
  ('gestion-muestras', 'lista', 'Gestión de muestras',
   'Recepción y registro de las muestras que llegan, para que lo que se cata se corresponda '
   'con lo que se inscribió y no haya que cuadrarlo a mano.'),
  ('crm', 'gente', 'CRM del concurso',
   'Bodegas, contactos y ediciones anteriores en un solo sitio, para saber a quién avisar '
   'cuando se abre la siguiente convocatoria.'),
 ]),
 ('Durante el concurso', [
  ('fotografia-evento', 'camara', 'Fotografía del evento',
   'Las jornadas de cata, el jurado trabajando y la entrega de premios, para la memoria del '
   'certamen y para su comunicación.'),
  ('carteleria', 'doc', 'Cartelería y materiales',
   'Carteles, programa, señalética de sala, diplomas y etiquetas de medalla con la imagen '
   'del concurso.'),
 ]),
 ('Después del concurso', [
  ('publicacion-resultados', 'medalla', 'Publicación de resultados',
   'Palmarés y medallas publicados de forma ordenada, para que las bodegas premiadas puedan '
   'difundirlos cuanto antes.'),
  ('fotografia-producto', 'botella', 'Fotografía de producto',
   'Botellas y envases fotografiados para la web del certamen y para que las bodegas los '
   'usen en su propia comunicación.'),
  ('web-concurso', 'monitor', 'Web del concurso',
   'La web que presenta el certamen, enseña el palmarés y recoge las inscripciones de la '
   'edición siguiente.'),
 ]),
]

WEB_URL = '/pagina-web-para-concursos-de-cata/'

# Para poner la foto real: (descripción, '/img/x.webp')
SERVICIOS_FOTO = {
 'web-inscripciones': ('Formulario de inscripción del concurso abierto en un portátil', None),
 'gestion-muestras': ('Muestras etiquetadas y ordenadas en la sala de recepción', None),
 'crm': ('Pantalla con el listado de bodegas y contactos del concurso', None),
 'fotografia-evento': ('Jurado catando en mesa durante el concurso', None),
 'carteleria': ('Diploma y etiqueta de medalla impresos con la imagen del concurso', None),
 'publicacion-resultados': ('Palmarés publicado en la web, visto en un móvil', None),
 'fotografia-producto': ('Botella premiada fotografiada en estudio, fondo neutro', None),
 'web-concurso': ('Portada de la web de un concurso de cata en ordenador y móvil', None),
}
SERVICIOS_MAS = {'web-inscripciones': WEB_URL, 'web-concurso': WEB_URL}


def _srv_link(sid):
    if sid in SERVICIOS_MAS:
        return '<a class="srv-go" href="%s">Ver la página web para concursos &rarr;</a>' % SERVICIOS_MAS[sid]
    return '<a class="srv-go" href="/contacto/">Solicitar este servicio &rarr;</a>'


SERVICIOS_FAQ = [
 ('¿Tengo que usar Cataris para contratar un servicio?',
  'No. Cada servicio es independiente del software de cata. Puedes pedir, por ejemplo, solo la '
  'web de inscripciones o solo la fotografía del evento, uses o no Cataris para puntuar.'),
 ('¿Puedo contratar un único servicio?',
  'Sí. Los servicios para concursos de cata se solicitan por separado. Nos dices cuál necesitas '
  'y lo presupuestamos de forma individual.'),
 ('¿Cómo se presupuesta cada servicio?',
  'Según su alcance: número de muestras, jornadas, sede y lo que ya tenga montado la '
  'organización. Cuéntanos tu caso y te enviamos más información y condiciones.'),
 ('¿Trabajáis con concursos fuera de Sevilla?',
  'Se estudia en cada caso. Los servicios que no requieren presencia se pueden prestar a '
  'distancia; en los presenciales, la distancia forma parte del presupuesto.'),
]


def servicios():
    from p_home import bloque_faq, ld_faq
    grupos = ''.join(
        '<div class="srv-group"><p class="srv-fase"><span>%02d</span>%s</p><div class="srv-grid">%s</div></div>'
        % (i + 1, fase, ''.join(
            '<article class="srv-card" id="%s"><div class="srv-ph">%s<div class="srv-ic">%s</div></div>'
            '<div class="srv-bd"><h3>%s</h3><p>%s</p>%s</div></article>'
            % (sid, foto(*SERVICIOS_FOTO[sid]), I[ic], n, t, _srv_link(sid))
            for sid, ic, n, t in items))
        for i, (fase, items) in enumerate(SERVICIOS))

    body = (
        '<section class="fijo dark srv-hero"><div class="wrap">'
        '<p class="crumb"><a href="/">Inicio</a> &rsaquo; Servicios</p>'
        '<p class="eyebrow">Servicios para concursos de cata</p>'
        '<h1>Servicios para concursos de cata</h1>'
        '<p class="lead">Inscripciones, gestión de muestras, fotografía, cartelería, publicación '
        'de resultados y web del certamen. Todo lo que rodea a la cata, para que la organización '
        'se ocupe del concurso y no de las tareas que lo acompañan.</p>'
        '<div class="hero-cta"><a class="btn btn-p" href="/contacto/">Solicitar información &rarr;</a></div>'
        '</div></section>'

        '<section class="fijo srv-intro"><div class="wrap srv-intro-g">'
        '<div><p class="eyebrow">Te ayudamos</p>'
        '<h2>¿En qué podemos ayudarte para organizar tu concurso de cata?</h2></div>'
        '<div><p class="lead">Contamos con gran experiencia en concursos de cata. Sabemos que antes de catar hay que recoger '
        'inscripciones, cobrar, recibir las muestras y ordenarlas, y que después hay que publicar '
        'resultados, hacer fotos, imprimir diplomas y comunicar el palmarés.</p>'
        '<p class="lead">Casi siempre lo hace a mano alguien que no debería estar haciéndolo. '
        'Nuestros servicios para concursos de cata cubren esas tareas, una a una o varias a la '
        'vez, según lo que necesite tu certamen.</p></div>'
        '</div></section>'

        '<section class="fijo srv-indep-sec"><div class="wrap"><div class="srv-indep">'
        '<div class="srv-indep-h"><p class="eyebrow">Cómo se contratan</p>'
        '<h2>Servicios individuales e independientes</h2></div>'
        '<ul>'
        '<li><b>Se solicitan por separado.</b> Pides solo el servicio que necesitas, sin paquetes '
        'cerrados.</li>'
        '<li><b>No dependen de Cataris.</b> No hace falta usar nuestro software de cata para '
        'contratarlos.</li>'
        '<li><b>Presupuesto por servicio.</b> Cada uno se estudia según el alcance de tu '
        'concurso. Consultar condiciones.</li>'
        '</ul></div></div></section>'
    ) + banda_foto('Lo que rodea a la cata, resuelto',
                   'Sala de un concurso de cata con las mesas del jurado preparadas',
                   eyebrow='Servicios para concursos de cata') + (
        '<section class="fijo srv-list"><div class="wrap">'
        '<div class="srv-list-h"><p class="eyebrow">Qué hacemos</p>'
        '<h2>Servicios para cada fase del concurso de cata</h2>'
        '<p class="lead">Ordenados por el momento en que se necesitan. Elige uno o combina '
        'varios.</p></div>'
        '%s</div></section>'

        '<section class="fijo dark srv-steps"><div class="wrap">'
        '<p class="eyebrow">Cómo trabajamos</p><h2>De tu consulta al servicio hecho</h2>'
        '<div class="pasos">'
        '<div class="paso"><div class="n">1</div><h3>Nos cuentas tu concurso</h3>'
        '<p>Qué servicio necesitas, fechas, sede y número aproximado de muestras.</p></div>'
        '<div class="paso"><div class="n">2</div><h3>Te proponemos el alcance</h3>'
        '<p>Te enviamos más información y condiciones del servicio que has pedido.</p></div>'
        '<div class="paso"><div class="n">3</div><h3>Lo preparamos contigo</h3>'
        '<p>Coordinamos plazos y materiales con la organización del certamen.</p></div>'
        '</div></div></section>'
    ) % grupos

    body += bloque_faq(SERVICIOS_FAQ, 'Preguntas sobre los servicios') + contacto(
        '¿Qué servicio necesita tu concurso?',
        'Dinos qué servicio te interesa y cuéntanos tu concurso de cata. Te respondemos con más '
        'información y condiciones.')

    ld = geo.grafo(
        geo.org(),
        geo.web(SERVICIOS_URL, 'Servicios para concursos de cata',
                'Servicios individuales para organizar un concurso de cata.',
                [('Inicio', '/'), ('Servicios', SERVICIOS_URL)]),
        *[geo.service(n, t, SERVICIOS_URL + '#' + sid, 'Servicios para concursos de cata')
          for _, items in SERVICIOS for sid, ic, n, t in items])
    ld['@graph'].append(ld_faq(SERVICIOS_FAQ))
    return page(SERVICIOS_URL, 'Servicios para concursos de cata | Cataris',
                'Servicios para concursos de cata: web de inscripciones, gestión de muestras, '
                'fotografía, cartelería y publicación de resultados. Se solicitan por separado.',
                body, ld)


WEB_PARTES = [
 ('lista', 'Inscripciones online',
  'Las bodegas y productores se inscriben desde la propia web, con los datos de cada muestra. '
  'Sin correos sueltos ni hojas que haya que pasar a limpio.'),
 ('trofeo', 'Explicar el concurso',
  'Qué es el certamen, quién lo organiza, categorías, fechas, sede y cómo participar, '
  'contado en una página clara para quien llega por primera vez.'),
 ('camara', 'Fotos y documentos',
  'Galerías de cada edición y documentos descargables: bases, formularios, carteles o notas '
  'de prensa, siempre en el mismo sitio.'),
 ('gente', 'Fichas de los catadores',
  'Una ficha por catador o miembro del jurado, con foto y presentación, para dar a conocer '
  'quién valora las muestras.'),
 ('doc', 'Normas del concurso',
  'Bases, reglamento y condiciones de participación publicados y fáciles de consultar antes '
  'de inscribirse.'),
]

WEB_FAQ = [
 ('¿Qué incluye una página web para concursos de cata?',
  'Inscripciones online, presentación del concurso, fotos y documentos, fichas de los catadores '
  'y normas del concurso. Se ajusta a lo que necesite cada certamen.'),
 ('¿Dónde quedan registradas las inscripciones?',
  'En la opción básica, cada inscripción se guarda en una hoja de Google Sheets online que la '
  'organización puede consultar y compartir. Si se necesita más, se puede crear un CRM a medida '
  'para gestionar todas las muestras.'),
 ('¿Necesito usar Cataris para tener la web del concurso?',
  'No. La web es un servicio independiente y se puede solicitar por separado, uses o no '
  'Cataris para puntuar las muestras.'),
 ('¿Cuánto cuesta?',
  'Depende de las secciones, del idioma y de cómo se gestionen las muestras. Solicita '
  'presupuesto y te enviamos más información y condiciones.'),
]


def web_concurso():
    from p_home import bloque_faq, ld_faq
    partes = ''.join(
        '<div class="wc-part"><div class="srv-ic">%s</div><h3>%s</h3><p>%s</p></div>' % (I[ic], n, t)
        for ic, n, t in WEB_PARTES)

    body = (
        '<section class="fijo dark srv-hero wc-hero"><div class="wrap wc-hero-g"><div>'
        '<p class="crumb"><a href="/">Inicio</a> &rsaquo; '
        '<a href="%s">Servicios</a> &rsaquo; Página web</p>'
        '<p class="eyebrow">Servicios para concursos de cata</p>'
        '<h1>Página web para concursos de cata</h1>'
        '<p class="lead">La web de tu certamen: inscripciones online, presentación del concurso, '
        'fotos y documentos, fichas de los catadores y normas, todo en un mismo sitio.</p>'
        '<div class="hero-cta"><a class="btn btn-p" href="/contacto/">Solicitar presupuesto &rarr;</a></div>'
        '</div><div class="wc-hero-ph">%s</div></div></section>'
    ) % (SERVICIOS_URL, foto('Web de un concurso de cata vista en ordenador y móvil', None, 'ph-foto'))

    body += (
        '<section class="fijo srv-intro"><div class="wrap srv-intro-g">'
        '<div><p class="eyebrow">Para qué sirve</p>'
        '<h2>Una web pensada para organizar el concurso</h2></div>'
        '<div><p class="lead">Una página web para concursos de cata tiene dos trabajos: recoger las '
        'inscripciones y explicar el concurso a bodegas, productores, catadores y prensa.</p>'
        '<p class="lead">Cuando eso está en una web propia, la organización deja de responder las '
        'mismas preguntas por correo y tiene las muestras inscritas ordenadas desde el primer día.</p>'
        '</div></div></section>'

        '<section class="fijo srv-list wc-parts-sec"><div class="wrap">'
        '<div class="srv-list-h"><p class="eyebrow">Qué incluye</p>'
        '<h2>Todo lo que tu concurso necesita publicar</h2>'
        '<p class="lead">Cada sección se adapta al certamen. Puedes empezar con lo básico y '
        'añadir el resto edición a edición.</p></div>'
        '<div class="wc-parts">%s</div></div></section>'
    ) % partes

    body += banda_foto('Inscripciones, fotos y normas en un solo sitio',
                       'Entrega de premios de un concurso de cata con las bodegas premiadas',
                       eyebrow='Página web para concursos de cata')

    body += (
        '<section class="fijo wc-opts-sec"><div class="wrap">'
        '<div class="srv-list-h"><p class="eyebrow">Gestión de las muestras</p>'
        '<h2>¿Dónde van las inscripciones?</h2>'
        '<p class="lead">Cada muestra inscrita en la web tiene que quedar registrada. Hay dos formas '
        'de hacerlo, según el tamaño y las necesidades del concurso.</p></div>'
        '<div class="wc-opts">'
        '<article class="wc-opt"><div class="wc-opt-ph">%s</div><div class="wc-opt-bd">'
        '<p class="wc-tag">Opción básica</p><h3>Registro en Google Sheets</h3>'
        '<p>Cada inscripción llega a una hoja de Google Sheets online. La organización la consulta '
        'desde cualquier dispositivo, la comparte con su equipo y la descarga cuando la necesita.</p>'
        '<ul class="chk"><li>Sin programas que instalar</li><li>Accesible para todo el equipo</li>'
        '<li>Exportable para preparar la cata</li></ul>'
        '<a class="btn btn-gh" href="/contacto/">Solicitar información &rarr;</a></div></article>'
        '<article class="wc-opt is-pro"><div class="wc-opt-ph">%s</div><div class="wc-opt-bd">'
        '<p class="wc-tag">Opcional · a medida</p><h3>CRM de gestión de muestras</h3>'
        '<p>Un CRM creado para tu concurso para gestionar todas las muestras: inscripción, '
        'recepción, estado de cada una, bodegas y contactos, con el historial de ediciones.</p>'
        '<ul class="chk"><li>Diseñado según tu forma de trabajar</li><li>Muestras, bodegas y '
        'contactos conectados</li><li>Pensado para crecer edición a edición</li></ul>'
        '<a class="btn btn-p" href="/contacto/">Solicitar presupuesto &rarr;</a></div></article>'
        '</div></div></section>'
    ) % (foto('Hoja de Google Sheets con las muestras inscritas', None, 'ph-foto'),
         foto('Panel de un CRM con el estado de cada muestra', None, 'ph-foto'))

    body += bloque_faq(WEB_FAQ, 'Preguntas sobre la web del concurso') + contacto(
        '¿Hacemos la web de tu concurso de cata?',
        'Cuéntanos tu certamen: qué quieres publicar y cómo gestionas hoy las inscripciones. '
        'Te enviamos presupuesto y condiciones.')

    ld = geo.grafo(
        geo.org(),
        geo.web(WEB_URL, 'Página web para concursos de cata',
                'Web para inscripciones y presentación de concursos de cata.',
                [('Inicio', '/'), ('Servicios', SERVICIOS_URL), ('Página web', WEB_URL)]),
        geo.service('Página web para concursos de cata',
                    'Web con inscripciones online, presentación del concurso, fotos y documentos, '
                    'fichas de catadores y normas. Registro de muestras en Google Sheets o CRM a medida.',
                    WEB_URL, 'Diseño web para concursos de cata'))
    ld['@graph'].append(ld_faq(WEB_FAQ))
    return page(WEB_URL, 'Página web para concursos de cata | Cataris',
                'Página web para concursos de cata: inscripciones online, fotos, documentos, fichas '
                'de catadores y normas. Registro en Google Sheets o CRM a medida.', body, ld)


def contacto_page():
    body = (
        '<section class="fijo dark srv-hero srv-hero-s"><div class="wrap">%s'
        '<p class="eyebrow">Contacto</p><h1>Hablemos de tu cata</h1>'
        '<p class="lead">Concurso, escuela, bodega, panel de aceite o cata privada. Cuéntanos qué '
        'catáis y te respondemos con más información.</p></div></section>' % _crumbs([('Contacto', None)])
        + contacto('Cuéntanos tu caso',
                   'Dinos qué catáis, cuántas muestras y con qué frecuencia. Si no encaja, te lo diremos igual.')
    )
    return page('/contacto/', 'Contacto | Cataris', 'Contacto directo con Cataris.', body, geo.grafo(geo.org()))


def condiciones():
    opciones = [
        _fcard('tablet', 'Software de cata',
               'La aplicación de cata con tu ficha, en móvil, tablet u ordenador.',
               'Ficha de cata abierta en tablet y móvil'),
        _fcard('trofeo', 'Cataris Suite 360',
               'El sistema presencial para certámenes de varias jornadas, montado en sala.',
               'Sala de certamen con el jurado catando', ('/cataris-suite-360/', 'Ver Suite 360')),
        _fcard('llave', 'Servicios para concursos',
               'Inscripciones, fotografía, cartelería y web, cada uno por separado.',
               'Recepción de muestras de un concurso', (SERVICIOS_URL, 'Ver servicios')),
    ]
    body = (
        _cab([('Lo que hacemos', None)], 'Condiciones', 'Más información y condiciones',
             'Cada caso se estudia por separado. Si buscas software, servicio presencial o apoyo técnico, '
             'te contamos cómo enfocarlo y en qué condiciones.')
        + _intro('Antes de hablar de precio', 'No publicamos tarifas cerradas',
                 ['No tiene sentido dar un precio sin conocer el caso. Una clase de diez alumnos y un '
                  'certamen de varias jornadas no se parecen en nada.',
                  'Por eso cada propuesta se prepara a partir de lo que nos cuentas.'])
        + _destacado('Qué necesitamos saber', 'Con esto te orientamos', [
            ('Producto.', 'Vino, aceite, espirituosos u otro producto catable.'),
            ('Volumen.', 'Número aproximado de muestras y de catadores.'),
            ('Frecuencia y sede.', 'Si es una cata puntual o continua, y dónde se hace.'),
        ])
        + _lista('Lo que hacemos', 'Tres formas de trabajar con Cataris',
                 'Puedes pedir una sola o combinarlas. Consultar condiciones.', opciones)
        + _pasos('Cómo empezamos', 'De tu consulta a la propuesta', PASOS_CASO)
        + contacto('Cuéntanos tu caso', 'Te respondemos con más información y condiciones según lo que necesites.')
    )
    return page('/precios/', 'Mas informacion y condiciones | Cataris',
                'Informacion general y condiciones segun el caso.', body, geo.grafo(geo.org()))
