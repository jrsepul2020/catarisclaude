# -*- coding: utf-8 -*-
"""Páginas comerciales en español: portada, soluciones, productos, servicios y condiciones.
   Regla de contenido: solo se afirma lo que existe hoy (ficha configurable en móvil, tablet
   y ordenador; registro, notas, histórico y perfil organoléptico; Suite 360 en Virtus).
   El resto se presenta como algo que «se puede plantear» o «se estudia» con el cliente."""
from layout import page, contacto
from bloques import (cab, intro, destacado, fcard, lista, pasos, banda, faq, ld_faq,
                     relacionados, og, ph, ENL)
import geo

SERVICIOS_URL = '/servicios-concursos-de-cata/'
WEB_URL = '/pagina-web-para-concursos-de-cata/'

YA_EXISTE = [
    ('En cualquier dispositivo.', 'La ficha funciona en móvil, tablet y ordenador, en iPhone y Android.'),
    ('Ficha configurable.', 'Criterios, escalas y ponderaciones según tu forma de catar.'),
    ('Registro e histórico.', 'Notas de cata, histórico y perfil organoléptico de cada muestra.'),
]


# ───────────── plantilla de solución / producto ─────────────

_BFOTO_POOL = {
    'concursos': ['concursos', 'copas', 'ficha', 'app', 'muestras', 'sala'],
    'escuelas': ['escuelas', 'app', 'ficha', 'copas', 'privada', 'hero'],
    'bodegas': ['bodegas', 'copas', 'ficha', 'app', 'privada', 'hero'],
    'aove': ['aove', 'ficha', 'app', 'muestras', 'recursos', 'hero'],
    'party': ['party', 'privada', 'app', 'copas', 'hero', 'ficha'],
    'app': ['app', 'ficha', 'copas', 'hero', 'privada', 'recursos'],
    'espirituosos': ['espirituosos', 'copas', 'ficha', 'app', 'hero', 'privada'],
    'sala': ['sala', 'concursos', 'app', 'muestras', 'ficha', 'hero'],
}
_bfoto_i = {}


def _bfoto(b, fallback='hero'):
    """Tarjeta de beneficio: (icono, título, texto[, enlace][, foto]).
    Si no trae foto, rota un pool asociado a la imagen de la página."""
    pool = _BFOTO_POOL.get(fallback, [fallback, 'hero', 'copas', 'ficha', 'app', 'recursos'])
    i = _bfoto_i.get(fallback, 0)
    _bfoto_i[fallback] = i + 1
    auto = pool[i % len(pool)]
    if len(b) == 5:
        ic, t, tx, link, k = b
        return fcard(ic, t, tx, link, k)
    if len(b) == 4:
        ic, t, tx, fourth = b
        if isinstance(fourth, str):
            return fcard(ic, t, tx, k=fourth)
        return fcard(ic, t, tx, fourth, auto)
    ic, t, tx = b
    return fcard(ic, t, tx, k=auto)

def _solucion(d):
    """d: url, nombre, eyebrow, h1, title, desc, lead, img, intro (h2, [p]), benef (h2, lead, [(ic,t,tx)]),
       uso (h2, [(t,p)]), banda (titular, img) o None, faq [(q,a)], rel [claves], cierre (h2, lead),
       arriba/abajo: html extra antes de beneficios / después de la banda."""
    _bfoto_i.clear()
    body = (
        cab([(d['nombre'], None)], d['eyebrow'], d['h1'], d['lead'],
            ('#contacto', d.get('cta', 'Solicitar información')), d['img'])
        + intro(d.get('intro_eb', 'El punto de partida'), d['intro'][0], d['intro'][1])
        + d.get('arriba', '')
        + lista('Beneficios', d['benef'][0], d['benef'][1], [_bfoto(b, d.get('img')) for b in d['benef'][2]])
        + pasos('Cómo utilizar CATARIS', d['uso'][0], d['uso'][1])
        + (banda(d['banda'][0], d['banda'][1], d['nombre']) if d.get('banda') else '')
        + d.get('abajo', '')
        + faq(d['faq'], 'Preguntas sobre %s' % d['faq_tema'])
        + relacionados(d['rel'])
        + contacto(d['cierre'][0], d['cierre'][1])
    )
    migas = [('Inicio', '/'), (d['nombre'], d['url'])]
    ld = geo.grafo(geo.org(), geo.sw(), geo.web(d['url'], d['h1'], d['desc'], migas),
                   geo.service(d['h1'], d['desc'], d['url']), ld_faq(d['faq']))
    return page(d['url'], d['title'], d['desc'], body, ld, og(d['img']))


# ───────────── portada ─────────────

def home():
    soluciones = [
        fcard('trofeo', 'Concursos de cata',
              'Evaluación y puntuación digital del jurado, con la ficha que marquen vuestras bases.',
              ('/concursos-de-cata/', 'Software para concursos'), 'concursos'),
        fcard('birrete', 'Escuelas y cursos de cata',
              'Cada alumno registra sus notas de cata desde el móvil y conserva su histórico.',
              ('/escuelas-de-cata/', 'Ver escuelas'), 'escuelas'),
        fcard('bodega', 'Bodegas y productores',
              'Registro de catas internas, comparación de partidas y añadas, y el porqué de cada decisión.',
              ('/bodegas/', 'Ver bodegas'), 'bodegas'),
        fcard('oliva', 'Cata de AOVE',
              'Atributos, defectos e histórico de campaña para almazaras y paneles de aceite.',
              ('/software-cata-aove/', 'Software de cata de AOVE'), 'aove'),
        fcard('privado', 'Catas privadas · Cataris Party',
              'Catas dirigidas y eventos en los que cada invitado valora desde su móvil.',
              ('/catas-privadas/', 'Ver catas privadas'), 'party'),
        fcard('copa', 'App para cata de vinos',
              'Puntúa, anota y guarda cada vino que catas, con la ficha que elijas.',
              ('/app-para-cata-de-vinos/', 'Ver la app'), 'app'),
    ]
    mas = [
        fcard('botella', 'Cata de espirituosos', 'Fichas por categoría para destilados y licores.',
              ('/software-cata-espirituosos/', 'Ver espirituosos'), 'espirituosos'),
        fcard('diamante', 'Cataris Suite 360', 'El sistema presencial para certámenes de varias jornadas.',
              ('/cataris-suite-360/', 'Ver Suite 360'), 'sala'),
        fcard('llave', 'Servicios para concursos', 'Inscripciones, muestras, fotografía, cartelería y web.',
              (SERVICIOS_URL, 'Ver servicios'), 'muestras'),
    ]
    virtus = (
        '<section id="virtus" class="fijo caso-sec"><div class="caso">'
        '<div class="ph">%s<div class="tx">'
        '<p class="eyebrow">De dónde sale CATARIS</p><h2 class="caso-title">International Awards Virtus</h2>'
        '<p>CATARIS nace del trabajo dentro de un concurso internacional. Cataris Suite 360 se usó '
        'durante cuatro años en International Awards Virtus, y de ahí sale la manera de plantear el software.</p>'
        '</div></div>'
        '<div class="rt"><h3>Lo que se resolvió allí</h3><ul class="chk">'
        '<li>Gestión de muestras y puntuaciones durante el certamen</li>'
        '<li>Registro de la cata dentro de la propia jornada</li>'
        '<li>Montaje técnico adaptado a la sede</li>'
        '<li>Acompañamiento presencial cuando hace falta estar allí</li></ul></div></div></section>'
    ) % ph('copas')
    body = (
        cab(None, 'CATARIS · Software profesional de cata', 'Software profesional de cata',
            'La solución digital para catar, puntuar, evaluar y clasificar productos. Soluciones '
            'adaptadas a cada tipo de cata, desde una experiencia privada hasta un concurso profesional.',
            ('#contacto', 'Cuéntanos qué tipo de cata quieres organizar'), 'hero')
        + intro('Qué es CATARIS', 'Una aplicación de cata, muchas formas de catar',
                ['Vino, aceite de oliva virgen extra, espirituosos u otros productos. Un concurso con '
                 'jurado, una clase, la cata interna de una bodega o un evento con amigos. CATARIS se '
                 'adapta a cada modalidad con proyectos personalizados según lo que necesita quien organiza.',
                 'Por eso empezamos siempre por entender tu cata: qué se valora, quién participa y qué '
                 'tiene que quedar registrado al terminar.'])
        + destacado('Lo que ya existe', 'Aplicación de cata para móvil, tablet y ordenador', YA_EXISTE,
                    ('/app-para-cata-de-vinos/', 'Cómo funciona la app'))
        + lista('Soluciones', 'Soluciones adaptadas a cada tipo de cata',
                'Un concurso, una clase y el control interno de una bodega no se parecen. Cada solución '
                'parte de la misma aplicación y se configura para su caso.', soluciones, 'soluciones')
        + lista('Además', 'Más productos y servicios', '', mas)
        + pasos('Cómo trabajamos', 'De tu idea a la cata, en tres pasos', [
            ('Nos cuentas tu cata', 'Tipo de cata, producto, número aproximado de participantes y fechas.'),
            ('Diseñamos la solución', 'Ficha, formato y alcance adaptados a tu proyecto.'),
            ('Catáis con CATARIS', 'Evaluación y puntuación digital desde cualquier dispositivo, con registro de notas de cata.'),
        ], 'como-funciona')
        + banda('Cuando hay que estar en la sala, estamos', 'sala', 'Cataris Suite 360')
        + virtus
        + relacionados(['art-concurso', 'art-ficha', 'art-party'], 'Guías prácticas sobre cata', 'Recursos')
        + contacto('Cuéntanos qué tipo de cata quieres organizar',
                   'No hace falta que sepas lo que necesitas. Dinos qué vais a catar, cuánta gente participa '
                   'y con qué frecuencia, y te proponemos cómo plantearlo.')
    )
    desc = ('Software profesional de cata: la solución digital para catar, puntuar, evaluar y clasificar '
            'productos. Para concursos, escuelas, bodegas, AOVE y catas privadas.')
    return page('/', 'CATARIS | Software profesional de cata', desc, body,
                geo.grafo(geo.org(), geo.sw(), geo.web('/', 'Software profesional de cata', desc)), og('hero'))


# ───────────── soluciones ─────────────

def concursos():
    return _solucion(dict(
        url='/concursos-de-cata/', nombre='Concursos de cata', eyebrow='Concursos de cata',
        h1='Software para concursos de cata', img='concursos',
        title='Software para concursos de cata | CATARIS',
        desc='Software para concursos de cata: evaluación y puntuación digital del jurado, ficha adaptada '
             'a las bases y resultados ordenados. Para vino, aceite y espirituosos.',
        lead='Evaluación y puntuación digital para certámenes de vino, aceite, espirituosos y otros '
             'productos, con la ficha que marquen las bases de tu concurso.',
        cta='Cuéntanos tu concurso',
        intro=('Un concurso se gana o se pierde en la organización',
               ['Las fichas en papel hay que recogerlas, pasarlas a limpio y sumarlas. Cada paso a mano '
                'retrasa los resultados y abre la puerta a errores que luego cuesta explicar a un participante.',
                'CATARIS lleva la puntuación del jurado a una aplicación de cata para móvil, tablet y '
                'ordenador. Cómo se aplica en tu certamen se define con la organización.']),
        benef=('Qué gana la organización del concurso',
               'Beneficios habituales cuando la puntuación deja de ir en papel. El alcance exacto depende de cada certamen.',
               [('doc', 'Ficha según vuestras bases', 'Criterios, escalas y ponderaciones configurables para que la ficha sea la del reglamento.'),
                ('tablet', 'Jurado sin papel', 'Cada catador puntúa desde móvil, tablet u ordenador; nadie transcribe fichas.'),
                ('escudo', 'Cata a ciegas', 'Se puede plantear la evaluación con códigos de muestra para preservar el anonimato.'),
                ('calc', 'Menos errores de cálculo', 'Las puntuaciones se registran ya en digital y no hay que sumarlas a mano.'),
                ('lista', 'Trazabilidad', 'Cada valoración queda registrada, lo que ayuda a responder dudas o reclamaciones.'),
                ('medalla', 'Clasificación ordenada', 'Se puede preparar la salida de resultados con los umbrales que fije la organización.')]),
        uso=('Cómo puede utilizar CATARIS un concurso', [
            ('Definimos la ficha', 'Partimos de vuestras bases: criterios, escalas y cómo se calcula la puntuación.'),
            ('Preparamos la cata', 'Se organizan muestras y catadores según el funcionamiento del certamen.'),
            ('El jurado puntúa', 'Cada catador evalúa desde su dispositivo y sus notas quedan registradas.'),
            ('Cerramos resultados', 'La organización revisa las puntuaciones y prepara la clasificación.')]),
        banda=('Del papel a la pantalla, sin perder el rigor', 'sala'),
        abajo=destacado('Además del software', 'Servicios para concursos de cata', [
            ('Web e inscripciones.', 'La página del certamen y la recogida de muestras inscritas.'),
            ('Fotografía y cartelería.', 'Jornadas, jurado, diplomas y etiquetas de medalla.'),
            ('Por separado.', 'Cada servicio se solicita de forma independiente.'),
        ], (SERVICIOS_URL, 'Ver servicios para concursos')),
        faq_tema='concursos de cata',
        faq=[('¿Sirve para concursos de vino, aceite y espirituosos?',
              'Sí. El producto se define en la configuración de la ficha: criterios, escalas y ponderaciones. '
              'Entre un concurso de vino y uno de aceite cambia la ficha, no la aplicación.'),
             ('¿Podemos usar la ficha de nuestro reglamento?',
              'Es lo habitual. La ficha es configurable y se estudia con la organización para que refleje vuestras bases.'),
             ('¿Y si el certamen dura varias jornadas en una sede?',
              'Para ese caso existe Cataris Suite 360, el servicio presencial con equipamiento, red propia y '
              'presencia técnica en sala.')],
        rel=['art-concurso', 'art-ficha', 'suite', 'web'],
        cierre=('Cuéntanos qué concurso quieres organizar',
                'Fechas, número aproximado de muestras y de catadores, y cómo puntuáis hoy. Con eso te '
                'proponemos una solución para tu certamen.')))


def escuelas():
    return _solucion(dict(
        url='/escuelas-de-cata/', nombre='Escuelas de cata', eyebrow='Escuelas y formadores',
        h1='Aplicación de cata para escuelas y cursos', img='escuelas',
        title='Aplicación de cata para escuelas y cursos | CATARIS',
        desc='Aplicación de cata para escuelas y cursos: cada alumno registra sus notas de cata e histórico '
             'desde el móvil, con la ficha de tu escuela.',
        lead='Que cada alumno registre lo que cata con la ficha de tu escuela, desde su propio móvil, y '
             'que la clase deje algo escrito.',
        cta='Cuéntanos tus cursos',
        intro=('En clase se dice mucho y se queda escrito poco',
               ['Un curso de cata recorre muchas muestras en pocas sesiones. Las notas acaban en libretas, '
                'hojas sueltas o en ningún sitio, y al alumno le cuesta repasar lo que aprendió.',
                'Con una aplicación de cata, cada alumno guarda sus notas y su histórico, y el formador '
                'trabaja con una ficha que refleja su método.']),
        benef=('Beneficios para escuelas y formadores', 'Lo que aporta registrar la cata en lugar de dejarla en papel.',
               [('doc', 'La ficha de tu método', 'Configuras criterios y escalas para que la ficha sea la que enseñas.'),
                ('movil', 'Desde el móvil del alumno', 'Funciona en móvil, tablet y ordenador, en iPhone y Android.'),
                ('lista', 'Histórico por alumno', 'Cada cata queda registrada y se puede repasar después de clase.'),
                ('nariz', 'Perfil organoléptico', 'El perfil de cada muestra ayuda a explicar diferencias entre vinos.'),
                ('grafico', 'Evolución del curso', 'Se puede plantear el seguimiento del progreso del alumno a lo largo del curso.'),
                ('birrete', 'Cualquier producto', 'Vino, aceite, espirituosos u otros productos: cambia la ficha.')]),
        uso=('Cómo puede utilizar CATARIS una escuela', [
            ('Adaptamos tu ficha', 'Trasladamos tu ficha de cata a la aplicación: criterios, escalas y vocabulario.'),
            ('Los alumnos catan', 'En cada sesión, cada alumno puntúa y anota desde su dispositivo.'),
            ('Queda el histórico', 'Las notas de cata se guardan para repasarlas y compararlas después.')]),
        banda=('Que la clase deje algo escrito', 'ficha'),
        faq_tema='escuelas de cata',
        faq=[('¿Los alumnos necesitan un dispositivo especial?',
              'No. La ficha funciona en el móvil del alumno, en una tablet o en un ordenador, tanto en iPhone como en Android.'),
             ('¿Podemos usar nuestra propia ficha de cata?',
              'Sí, la ficha es configurable. Se estudia contigo para que refleje cómo enseñas a catar.'),
             ('¿Sirve también para cursos de aceite o de destilados?',
              'La ficha se configura para cada producto, así que el planteamiento es el mismo. Cuéntanos qué cursos impartes.')],
        rel=['art-ficha', 'art-party', 'app', 'privadas'],
        cierre=('¿Das cursos de cata? Diseñemos una solución para tu escuela',
                'Qué cursos impartes, cuántos alumnos sueles tener y qué ficha usas.')))


def bodegas():
    return _solucion(dict(
        url='/bodegas/', nombre='Bodegas y productores', eyebrow='Bodegas y productores',
        h1='Software de cata para bodegas y productores', img='bodegas',
        title='Software de cata para bodegas y productores | CATARIS',
        desc='Software de cata para bodegas: registro de catas internas, comparación de partidas y añadas '
             'y notas de cata con su fecha, desde móvil, tablet u ordenador.',
        lead='Registra las catas internas de la bodega, compara partidas y añadas y conserva el porqué de cada decisión.',
        cta='Cuéntanos cómo catáis',
        intro=('Se cata mucho, se anota poco',
               ['En una bodega se cata para decidir: qué depósito va a cada vino, cuándo embotellar, qué '
                'partida se descarta. Si la valoración no se registra, a los pocos meses nadie recuerda por qué se decidió.',
                'CATARIS permite registrar cada cata interna con la ficha de la bodega, desde el móvil, la '
                'tablet o el ordenador, y consultar después el histórico.']),
        benef=('Beneficios para la bodega', 'Qué cambia cuando cada cata interna queda registrada.',
               [('uva', 'Cada muestra con su contexto', 'Se puede registrar lo catado con su añada, partida y fecha.'),
                ('doc', 'Vuestra ficha interna', 'Criterios y escalas configurables según cómo cata el equipo técnico.'),
                ('tabla', 'Comparar partidas', 'Se pueden comparar depósitos, lotes o añadas a partir de las catas registradas.'),
                ('nariz', 'Perfil organoléptico', 'Ver el perfil de cada muestra ayuda a explicar diferencias.'),
                ('lista', 'Histórico de decisiones', 'Las notas de cata quedan guardadas para consultarlas más adelante.'),
                ('gente', 'Catas en equipo', 'Se puede plantear que varias personas del equipo valoren la misma muestra.')]),
        uso=('Cómo puede utilizar CATARIS una bodega', [
            ('Configuramos la ficha', 'Recogemos cómo catáis hoy y lo trasladamos a la aplicación.'),
            ('Catáis donde estéis', 'En la sala de catas, junto al depósito o en la viña, desde cualquier dispositivo.'),
            ('Consultáis el histórico', 'Cada cata queda registrada para revisarla cuando haga falta.')]),
        banda=('Cada decisión, con su porqué', 'copas'),
        faq_tema='la cata en bodega',
        faq=[('¿Sirve para la cata interna o solo para concursos?',
              'Para la cata interna: registro de lo catado, comparación de partidas y notas de cata con su fecha.'),
             ('¿Podemos catar también aceite o destilados?',
              'La ficha se configura según el producto. Si la bodega elabora varios, se estudia cada caso.'),
             ('¿Podemos organizar catas con clientes o visitantes?',
              'Sí, como experiencia participativa. Es lo que llamamos Cataris Party, dentro de catas privadas.')],
        rel=['art-ficha', 'art-party', 'privadas', 'app'],
        cierre=('Cuéntanos cómo catáis en la bodega',
                'Quién cata, con qué frecuencia y qué os gustaría registrar. Te decimos cómo puede ayudarte CATARIS.')))


def aove():
    return _solucion(dict(
        url='/software-cata-aove/', nombre='Cata de AOVE', eyebrow='Almazaras y paneles de aceite',
        h1='Software de cata de AOVE para almazaras y paneles', img='aove',
        title='Software de cata de AOVE para almazaras y paneles | CATARIS',
        desc='Software de cata de aceite de oliva virgen extra: ficha configurable con atributos y '
             'defectos, registro de sesiones e histórico de campaña para almazaras y paneles.',
        lead='Una aplicación de cata configurable para el aceite de oliva virgen extra: atributos, defectos '
             'y el histórico de toda la campaña en un solo sitio.',
        cta='Cuéntanos vuestro panel',
        intro=('El aceite se cata durante toda la campaña',
               ['En una almazara o un panel de cata no hay una sola sesión al año. Se valoran muestras de '
                'forma continua, con atributos positivos y defectos, y conviene poder consultar lo catado semanas después.',
                'CATARIS permite trabajar con una ficha configurada para el panel y guardar cada sesión con '
                'su fecha. La metodología y la decisión final siguen siendo del jefe de panel.']),
        benef=('Beneficios para almazaras y paneles', 'Una herramienta de registro y evaluación; no sustituye al método del panel.',
               [('oliva', 'Atributos y defectos', 'Se puede configurar una ficha con los atributos y defectos que valora vuestro panel.'),
                ('reloj', 'Histórico de campaña', 'Cada sesión queda registrada para consultar la evolución de la campaña.'),
                ('tablet', 'Sin hojas en papel', 'Los catadores valoran desde móvil, tablet u ordenador.'),
                ('nariz', 'Perfil de cada aceite', 'El perfil organoléptico ayuda a describir y comparar muestras.'),
                ('calc', 'Cálculo según el panel', 'Se puede estudiar cómo calcular y presentar resultados según vuestro método.'),
                ('escudo', 'La firma es del panel', 'CATARIS no certifica: la decisión y la firma son del jefe de panel.')]),
        uso=('Cómo puede utilizar CATARIS un panel de AOVE', [
            ('Configuramos la ficha', 'Atributos, defectos y escalas según la metodología del panel.'),
            ('El panel valora', 'Cada catador registra su valoración desde su dispositivo.'),
            ('Revisa el jefe de panel', 'Las valoraciones quedan guardadas para su revisión y para el histórico de campaña.')]),
        banda=('Toda la campaña, en un solo sitio', 'recursos'),
        faq_tema='la cata de AOVE',
        faq=[('¿Sustituye al método oficial de valoración organoléptica?',
              'No. El método del Consejo Oleícola Internacional (COI/T.20/Doc. n.º 15) fija cómo trabaja un '
              'panel de 8 a 12 catadores dirigido por un jefe de panel. CATARIS es una herramienta de registro '
              'y evaluación; el método, el cálculo oficial y la firma corresponden al panel.'),
             ('¿Sirve para concursos de aceite?',
              'Sí, el planteamiento de los concursos de cata se aplica también al AOVE, con la ficha adaptada a sus bases.'),
             ('¿Funciona en tablets?',
              'La ficha funciona en móvil, tablet y ordenador, en iPhone y Android.')],
        rel=['art-aove', 'concursos', 'escuelas', 'bodegas'],
        cierre=('¿Tenéis panel o almazara? Hablemos',
                'Cuántos catadores sois, con qué frecuencia catáis y qué ficha usáis.')))


def privadas():
    party = destacado('Cataris Party', 'Una cata en la que todos participan', [
        ('Cada invitado valora.', 'Desde su propio móvil, sin papel ni bolígrafo.'),
        ('Se pone en común.', 'Al final se pueden comentar y comparar las valoraciones del grupo.'),
        ('Para cualquier ocasión.', 'Bodegas, asociaciones, empresas, enoturismo o celebraciones.'),
    ], (ENL['art-party'][0], 'Guía: cómo organizar una cata participativa'))
    return _solucion(dict(
        url='/catas-privadas/', nombre='Catas privadas', eyebrow='Catas privadas · Cataris Party',
        h1='Catas privadas y eventos participativos con Cataris Party', img='party',
        title='Catas privadas y eventos participativos: Cataris Party | CATARIS',
        desc='Catas privadas, catas dirigidas y eventos participativos con Cataris Party: cada invitado '
             'valora desde su móvil y la cata deja un registro.',
        lead='Para sumilleres, formadores, bodegas y asociaciones que organizan catas dirigidas o eventos. '
             'Con Cataris Party, cada invitado valora desde su móvil.',
        cta='Cuéntanos tu evento',
        intro=('Una cata dirigida dura dos horas; el recuerdo, poco más',
               ['En una cata privada se explica mucho en poco tiempo. Sin registro, los asistentes se van con '
                'buenas sensaciones y nada que consultar después.',
                'Con CATARIS, cada participante puntúa y anota desde su móvil mientras cata, y la experiencia '
                'deja un registro para quien asiste y para quien la organiza.']),
        arriba=party,
        benef=('Beneficios para quien organiza la cata', 'Una cata con participación real, no solo una charla con copas.',
               [('movil', 'Participación real', 'Los invitados no solo escuchan: valoran cada vino desde su móvil.'),
                ('doc', 'Ficha sencilla o técnica', 'La ficha se adapta al público: más sencilla para aficionados, más completa para profesionales.'),
                ('nariz', 'Apoyo para explicar', 'El perfil organoléptico ayuda a comentar cada muestra.'),
                ('lista', 'Registro de la cata', 'Queda constancia de lo catado para el asistente y para el formador.'),
                ('copa', 'Cualquier producto', 'Vino, aceite, espirituosos u otros productos catables.'),
                ('gente', 'Grupos de distinto tamaño', 'El formato se estudia según el número de participantes.')]),
        uso=('Cómo funciona una Cataris Party', [
            ('Eliges vinos y formato', 'Nos cuentas cuántos invitados, qué productos y qué experiencia buscas.'),
            ('Preparamos la ficha', 'Adaptamos la ficha al público: más lúdica o más técnica.'),
            ('Los invitados valoran', 'Cada uno puntúa desde su móvil durante la cata.'),
            ('Ponéis en común', 'Al final se comentan y comparan las valoraciones.')]),
        banda=('Que la cata no se olvide', 'privada'),
        faq_tema='catas privadas y Cataris Party',
        faq=[('¿Qué es Cataris Party?',
              'Es la forma de usar CATARIS en catas participativas y eventos: cada invitado valora los '
              'productos desde su móvil y la cata deja un registro.'),
             ('¿Qué necesitan los invitados?',
              'Su propio móvil. La ficha funciona en iPhone y Android, y también en tablet u ordenador.'),
             ('¿Sirve para eventos de empresa o celebraciones?',
              'Sí, el formato se adapta: catas dirigidas, eventos de empresa, enoturismo o celebraciones privadas.')],
        rel=['art-party', 'art-ficha', 'bodegas', 'escuelas'],
        cierre=('Cuéntanos qué cata o evento quieres organizar',
                'Número aproximado de invitados, qué productos y la ocasión. Diseñemos la experiencia contigo.')))


# ───────────── productos ─────────────

def app_vinos():
    return _solucion(dict(
        url='/app-para-cata-de-vinos/', nombre='App para cata de vinos', eyebrow='Aplicación y funcionamiento',
        h1='App para cata de vinos', img='app',
        title='App para cata de vinos: puntúa y registra tus notas | CATARIS',
        desc='App para cata de vinos en móvil, tablet y ordenador: ficha configurable, puntuación digital, '
             'notas de cata, histórico y perfil organoléptico de cada vino.',
        lead='Puntúa, anota y guarda cada vino que catas desde el móvil, la tablet o el ordenador, con la '
             'ficha que tú decidas.',
        cta='Descubre cómo puede ayudarte',
        intro_eb='Cómo funciona',
        intro=('Así funciona la aplicación de cata',
               ['CATARIS es una aplicación de cata para móvil, tablet y ordenador, en iPhone y Android. Cada '
                'vino se valora con una ficha configurable: fases, criterios, escalas y ponderaciones.',
                'Lo que se cata queda registrado: puntuación, notas de cata, histórico y perfil organoléptico '
                'de cada muestra. Sobre esa base se construye cada proyecto, desde una cata entre amigos hasta un concurso.']),
        arriba=destacado('Lo que ya existe', 'La base de la aplicación', YA_EXISTE),
        benef=('Qué puedes hacer con la app', 'Funciones de la base actual de la aplicación.',
               [('doc', 'Ficha configurable', 'Elige fases, criterios, escalas y ponderaciones para tu forma de catar.'),
                ('movil', 'En cualquier dispositivo', 'Móvil, tablet y ordenador; iPhone y Android.'),
                ('estrella', 'Puntuación digital', 'Cada valoración se registra al momento, sin pasar nada a limpio.'),
                ('lista', 'Notas de cata', 'Guarda tus impresiones de cada vino junto a su puntuación.'),
                ('reloj', 'Histórico', 'Consulta lo que has catado y vuelve a cualquier vino.'),
                ('nariz', 'Perfil organoléptico', 'Visualiza el perfil de cada muestra para comparar vinos.')]),
        uso=('De la copa al registro, en tres pasos', [
            ('Eliges la ficha', 'Sencilla para aficionados o técnica para profesionales.'),
            ('Catas y puntúas', 'Fase visual, olfativa y gustativa, con tus notas.'),
            ('Consultas y comparas', 'Tu histórico y el perfil de cada vino, cuando lo necesites.')]),
        banda=('Tu ficha de cata, siempre a mano', 'ficha'),
        faq_tema='la app de cata',
        faq=[('¿Sirve para aficionados o solo para profesionales?',
              'Para ambos. La ficha se configura: más sencilla para aficionados, más completa para catadores profesionales.'),
             ('¿Puedo catar otros productos además de vino?',
              'Sí. Vino, aceite, espirituosos u otros productos: lo que cambia es la ficha.'),
             ('¿Cómo empiezo?',
              'Cuéntanos en el formulario qué catas y con quién, y te explicamos cómo encaja CATARIS en tu caso.')],
        rel=['art-ficha', 'escuelas', 'privadas', 'concursos'],
        cierre=('Descubre cómo puede ayudarte CATARIS',
                'Cuéntanos qué catas y con quién. Te explicamos cómo encaja la aplicación en tu caso.')))


def espirituosos():
    return _solucion(dict(
        url='/software-cata-espirituosos/', nombre='Cata de espirituosos', eyebrow='Destilados y licores',
        h1='Software de cata de espirituosos', img='espirituosos',
        title='Software de cata de espirituosos y destilados | CATARIS',
        desc='Software de cata de espirituosos: ficha configurable para destilados y licores, puntuación '
             'digital y notas de cata para concursos, destilerías y formación.',
        lead='Evaluación y puntuación digital para brandy, whisky, ron, ginebra, licores y otros destilados, '
             'con una ficha adaptada a cada categoría.',
        cta='Cuéntanos qué catáis',
        intro=('Cada destilado pide su propia ficha',
               ['Un brandy envejecido y una ginebra no se valoran con los mismos criterios. La graduación, la '
                'madera o los botánicos piden fichas distintas y catadores que puedan anotar con detalle.',
                'CATARIS permite configurar la ficha para cada categoría de espirituoso y registrar puntuaciones '
                'y notas de cata desde móvil, tablet u ordenador.']),
        benef=('Para quién y para qué', 'Tres situaciones habituales y lo que aporta la aplicación.',
               [('trofeo', 'Concursos de espirituosos', 'Fichas por categoría y puntuación digital del jurado.'),
                ('bodega', 'Destilerías y productores', 'Registro de catas internas de lotes, barricas o ensamblajes.'),
                ('birrete', 'Formación', 'Cursos de cata de destilados con la ficha del formador.'),
                ('doc', 'Ficha por categoría', 'Criterios y escalas configurables para cada tipo de destilado.'),
                ('lista', 'Notas detalladas', 'Las notas de cata quedan guardadas junto a cada puntuación.'),
                ('nariz', 'Perfil organoléptico', 'Comparar perfiles ayuda a describir cada muestra.')]),
        uso=('Cómo se plantea una cata de espirituosos', [
            ('Definimos las categorías', 'Qué destilados vais a catar y con qué criterios.'),
            ('Configuramos las fichas', 'Una ficha por categoría, con sus escalas y ponderaciones.'),
            ('Catáis y registráis', 'Cada catador puntúa y anota desde su dispositivo.')]),
        faq_tema='la cata de espirituosos',
        faq=[('¿Se puede usar una ficha distinta para cada destilado?',
              'Sí, la ficha es configurable. Se define con vosotros para cada categoría.'),
             ('¿Sirve para licores, vermuts u otras bebidas?',
              'El planteamiento es el mismo: lo que cambia es la ficha. Cuéntanos qué productos catáis.')],
        rel=['concursos', 'bodegas', 'escuelas', 'art-ficha'],
        cierre=('Cuéntanos qué destilados catáis',
                'Concurso, destilería o formación: dinos qué productos y cuántos catadores, y lo planteamos.')))


def suite360():
    return _solucion(dict(
        url='/cataris-suite-360/', nombre='Cataris Suite 360', eyebrow='Sistema presencial',
        h1='Cataris Suite 360, el certamen completo', img='sala',
        title='Cataris Suite 360: sistema presencial para certámenes | CATARIS',
        desc='Cataris Suite 360: sistema presencial para certámenes de cata de varias jornadas, con '
             'equipamiento, red propia y presencia técnica en sala. Usado cuatro años en Virtus.',
        lead='Para concursos de varias jornadas, el software es solo una parte. Montamos el sistema en sala y estamos allí.',
        cta='Cuéntanos tu certamen',
        intro=('Hay que montar sala, red y dispositivos',
               ['En un certamen de varias jornadas hay que preparar sala, red y dispositivos, y resolver '
                'incidencias en directo mientras el jurado cata.',
                'Cataris Suite 360 se usó durante cuatro años en International Awards Virtus. No es un producto '
                'de catálogo: se plantea según reglamento, sede y necesidades.']),
        benef=('Qué incluye el servicio presencial', 'Cada certamen se estudia y se presupuesta a medida.',
               [('doc', 'Ficha según reglamento', 'Se define la ficha según el reglamento del certamen.'),
                ('wifi', 'Red propia', 'Se puede montar equipamiento y red propia en sala.'),
                ('tablet', 'Dispositivos', 'Se pueden preparar los dispositivos del jurado.'),
                ('gente', 'Presencia técnica', 'Se puede cubrir presencia técnica durante las jornadas.'),
                ('euro', 'A medida', 'Se presupuesta por sede, jornadas y número de muestras.'),
                ('llave', 'Servicios aparte', 'Inscripciones, fotografía y web, si se necesitan.', (SERVICIOS_URL, 'Ver servicios'))]),
        uso=('Cómo se prepara un certamen con Suite 360', [
            ('Reglamento y sede', 'Revisamos bases, fechas, sede y volumen de muestras.'),
            ('Montaje', 'Preparamos equipamiento, red y dispositivos antes de la primera jornada.'),
            ('Durante la cata', 'Presencia técnica en sala mientras el jurado evalúa.')]),
        banda=('Cuatro años en Virtus', 'concursos'),
        faq_tema='Cataris Suite 360',
        faq=[('¿En qué se diferencia del software de cata?',
              'El software es la aplicación con la que el jurado puntúa. Suite 360 añade el montaje en sala: '
              'equipamiento, red propia y presencia técnica durante las jornadas.'),
             ('¿Dónde se presta?',
              'El servicio presencial se estudia para certámenes en España y Portugal.')],
        rel=['concursos', 'servicios', 'web', 'art-concurso'],
        cierre=('Dinos fechas, sede y número de muestras',
                'Con eso te enviamos más información y condiciones para tu certamen.')))


# ───────────── servicios para concursos ─────────────

# (fase, [(id, icono, nombre, texto)])
# (fase, [(id, icono, nombre, texto, clave_foto)])
SERVICIOS = [
 ('Antes del concurso', [
  ('web-inscripciones', 'globo', 'Web de inscripciones',
   'Formulario de inscripción para bodegas y productores, cobro de las cuotas y un listado '
   'ordenado de lo inscrito, listo para preparar el día de la cata.', 'srv-web'),
  ('gestion-muestras', 'lista', 'Gestión de muestras',
   'Recepción y registro de las muestras que llegan, para que lo que se cata se corresponda '
   'con lo que se inscribió y no haya que cuadrarlo a mano.', 'srv-muestras'),
  ('crm', 'gente', 'CRM del concurso',
   'Bodegas, contactos y ediciones anteriores en un solo sitio, para saber a quién avisar '
   'cuando se abre la siguiente convocatoria.', 'srv-crm'),
 ]),
 ('Durante el concurso', [
  ('fotografia-evento', 'camara', 'Fotografía del evento',
   'Las jornadas de cata, el jurado trabajando y la entrega de premios, para la memoria del '
   'certamen y para su comunicación.', 'srv-evento'),
  ('carteleria', 'doc', 'Cartelería y materiales',
   'Carteles, programa, señalética de sala, diplomas y etiquetas de medalla con la imagen '
   'del concurso.', 'srv-cartel'),
 ]),
 ('Después del concurso', [
  ('publicacion-resultados', 'medalla', 'Publicación de resultados',
   'Palmarés y medallas publicados de forma ordenada, para que las bodegas premiadas puedan '
   'difundirlos cuanto antes.', 'srv-result'),
  ('fotografia-producto', 'botella', 'Fotografía de producto',
   'Botellas y envases fotografiados para la web del certamen y para que las bodegas los '
   'usen en su propia comunicación.', 'srv-producto'),
  ('web-concurso', 'monitor', 'Web del concurso',
   'La web que presenta el certamen, enseña el palmarés y recoge las inscripciones de la '
   'edición siguiente.', 'srv-site'),
 ]),
]
SERVICIOS_MAS = {'web-inscripciones': WEB_URL, 'web-concurso': WEB_URL}

SERVICIOS_FAQ = [
 ('¿Tengo que usar CATARIS para contratar un servicio?',
  'No. Cada servicio es independiente del software de cata. Puedes pedir, por ejemplo, solo la '
  'web de inscripciones o solo la fotografía del evento, uses o no CATARIS para puntuar.'),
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
    def link(sid):
        if sid in SERVICIOS_MAS:
            return (SERVICIOS_MAS[sid], 'Ver la página web para concursos')
        return ('#contacto', 'Solicitar este servicio')
    grupos = ''.join(
        '<div class="srv-group"><p class="srv-fase"><span>%02d</span>%s</p><div class="srv-grid">%s</div></div>'
        % (i + 1, fase, ''.join(fcard(ic, n, t, link(sid), k, cid=sid)
                                 for sid, ic, n, t, k in items))
        for i, (fase, items) in enumerate(SERVICIOS))
    desc = ('Servicios para concursos de cata: web de inscripciones, gestión de muestras, fotografía, '
            'cartelería y publicación de resultados. Se solicitan por separado.')
    body = (
        cab([('Servicios', None)], 'Servicios para concursos de cata', 'Servicios para concursos de cata',
            'Inscripciones, gestión de muestras, fotografía, cartelería, publicación de resultados y web del '
            'certamen. Todo lo que rodea a la cata, para que la organización se ocupe del concurso.',
            ('#contacto', 'Solicitar información'), 'muestras')
        + intro('Te ayudamos', '¿En qué podemos ayudarte para organizar tu concurso de cata?',
                ['Contamos con gran experiencia en concursos de cata. Sabemos que antes de catar hay que recoger '
                 'inscripciones, cobrar, recibir las muestras y ordenarlas, y que después hay que publicar '
                 'resultados, hacer fotos, imprimir diplomas y comunicar el palmarés.',
                 'Casi siempre lo hace a mano alguien que no debería estar haciéndolo. Nuestros servicios para '
                 'concursos de cata cubren esas tareas, una a una o varias a la vez.'])
        + destacado('Cómo se contratan', 'Servicios individuales e independientes', [
            ('Se solicitan por separado.', 'Pides solo el servicio que necesitas, sin paquetes cerrados.'),
            ('No dependen de CATARIS.', 'No hace falta usar nuestro software de cata para contratarlos.'),
            ('Presupuesto por servicio.', 'Cada uno se estudia según el alcance de tu concurso.'),
        ])
        + banda('Lo que rodea a la cata, resuelto', 'sala', 'Servicios para concursos de cata')
        + ('<section class="fijo srv-list"><div class="wrap"><div class="srv-list-h"><p class="eyebrow">Qué hacemos</p>'
           '<h2>Servicios para cada fase del concurso de cata</h2><p class="lead">Ordenados por el momento en '
           'que se necesitan. Elige uno o combina varios.</p></div>%s</div></section>' % grupos)
        + pasos('Cómo trabajamos', 'De tu consulta al servicio hecho', [
            ('Nos cuentas tu concurso', 'Qué servicio necesitas, fechas, sede y número aproximado de muestras.'),
            ('Te proponemos el alcance', 'Te enviamos más información y condiciones del servicio.'),
            ('Lo preparamos contigo', 'Coordinamos plazos y materiales con la organización del certamen.')])
        + faq(SERVICIOS_FAQ, 'Preguntas sobre los servicios')
        + relacionados(['art-concurso', 'concursos', 'suite', 'web'])
        + contacto('¿Qué servicio necesita tu concurso?',
                   'Dinos qué servicio te interesa y cuéntanos tu concurso de cata. Te respondemos con más '
                   'información y condiciones.')
    )
    ld = geo.grafo(
        geo.org(),
        geo.web(SERVICIOS_URL, 'Servicios para concursos de cata', desc,
                [('Inicio', '/'), ('Servicios', SERVICIOS_URL)]),
        *[geo.service(n, t, SERVICIOS_URL + '#' + sid, 'Servicios para concursos de cata')
          for _, items in SERVICIOS for sid, ic, n, t, k in items],
        ld_faq(SERVICIOS_FAQ))
    return page(SERVICIOS_URL, 'Servicios para concursos de cata | CATARIS', desc, body, ld, og('muestras'))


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
 ('¿Necesito usar CATARIS para tener la web del concurso?',
  'No. La web es un servicio independiente y se puede solicitar por separado, uses o no '
  'CATARIS para puntuar las muestras.'),
 ('¿Cuánto cuesta?',
  'Depende de las secciones, del idioma y de cómo se gestionen las muestras. Solicita '
  'presupuesto y te enviamos más información y condiciones.'),
]


def web_concurso():
    from bloques import I
    partes = ''.join('<div class="wc-part"><div class="srv-ic">%s</div><h3>%s</h3><p>%s</p></div>'
                     % (I[ic], n, t) for ic, n, t in WEB_PARTES)
    from bloques import ph as _ph
    opcion = ('<article class="wc-opt%s"><div class="wc-opt-ph">%s</div><div class="wc-opt-bd">'
              '<p class="wc-tag">%s</p><h3>%s</h3><p>%s</p><ul class="chk">%s</ul>'
              '<a class="btn %s" href="#contacto">%s &rarr;</a></div></article>')
    desc = ('Página web para concursos de cata: inscripciones online, fotos, documentos, fichas '
            'de catadores y normas. Registro en Google Sheets o CRM a medida.')
    body = (
        cab([('Servicios', SERVICIOS_URL), ('Página web', None)], 'Servicios para concursos de cata',
            'Página web para concursos de cata',
            'La web de tu certamen: inscripciones online, presentación del concurso, fotos y documentos, '
            'fichas de los catadores y normas, todo en un mismo sitio.',
            ('#contacto', 'Solicitar presupuesto'), 'web')
        + intro('Para qué sirve', 'Una web pensada para organizar el concurso',
                ['Una página web para concursos de cata tiene dos trabajos: recoger las inscripciones y explicar '
                 'el concurso a bodegas, productores, catadores y prensa.',
                 'Cuando eso está en una web propia, la organización deja de responder las mismas preguntas por '
                 'correo y tiene las muestras inscritas ordenadas desde el primer día.'])
        + ('<section class="fijo srv-list wc-parts-sec"><div class="wrap"><div class="srv-list-h">'
           '<p class="eyebrow">Qué incluye</p><h2>Todo lo que tu concurso necesita publicar</h2>'
           '<p class="lead">Cada sección se adapta al certamen. Puedes empezar con lo básico y añadir el '
           'resto edición a edición.</p></div><div class="wc-parts">%s</div></div></section>' % partes)
        + banda('Inscripciones, fotos y normas en un solo sitio', 'sala', 'Página web para concursos de cata')
        + ('<section class="fijo wc-opts-sec"><div class="wrap"><div class="srv-list-h">'
           '<p class="eyebrow">Gestión de las muestras</p><h2>¿Dónde van las inscripciones?</h2>'
           '<p class="lead">Cada muestra inscrita en la web tiene que quedar registrada. Hay dos formas de '
           'hacerlo, según el tamaño y las necesidades del concurso.</p></div><div class="wc-opts">%s%s</div>'
           '</div></section>' % (
               opcion % ('', _ph('srv-sheets'), 'Opción básica', 'Registro en Google Sheets',
                         'Cada inscripción llega a una hoja de Google Sheets online. La organización la consulta '
                         'desde cualquier dispositivo, la comparte con su equipo y la descarga cuando la necesita.',
                         '<li>Sin programas que instalar</li><li>Accesible para todo el equipo</li>'
                         '<li>Exportable para preparar la cata</li>', 'btn-gh', 'Solicitar información'),
               opcion % (' is-pro', _ph('srv-crm'), 'Opcional · a medida', 'CRM de gestión de muestras',
                         'Un CRM creado para tu concurso para gestionar todas las muestras: inscripción, '
                         'recepción, estado de cada una, bodegas y contactos, con el historial de ediciones.',
                         '<li>Diseñado según tu forma de trabajar</li><li>Muestras, bodegas y contactos '
                         'conectados</li><li>Pensado para crecer edición a edición</li>', 'btn-p',
                         'Solicitar presupuesto')))
        + faq(WEB_FAQ, 'Preguntas sobre la web del concurso')
        + relacionados(['art-concurso', 'servicios', 'concursos', 'suite'])
        + contacto('¿Hacemos la web de tu concurso de cata?',
                   'Cuéntanos tu certamen: qué quieres publicar y cómo gestionas hoy las inscripciones. '
                   'Te enviamos presupuesto y condiciones.')
    )
    ld = geo.grafo(
        geo.org(),
        geo.web(WEB_URL, 'Página web para concursos de cata', desc,
                [('Inicio', '/'), ('Servicios', SERVICIOS_URL), ('Página web', WEB_URL)]),
        geo.service('Página web para concursos de cata',
                    'Web con inscripciones online, presentación del concurso, fotos y documentos, '
                    'fichas de catadores y normas. Registro de muestras en Google Sheets o CRM a medida.',
                    WEB_URL, 'Diseño web para concursos de cata'),
        ld_faq(WEB_FAQ))
    return page(WEB_URL, 'Página web para concursos de cata | CATARIS', desc, body, ld, og('web'))


# ───────────── contacto y condiciones ─────────────

def contacto_page():
    desc = ('Solicita información sobre CATARIS: concursos, escuelas, bodegas, paneles de AOVE o catas '
            'privadas. Teléfono, WhatsApp, correo y formulario.')
    body = (
        cab([('Contacto', None)], 'Contacto', 'Solicita información',
            'Concurso, escuela, bodega, panel de aceite o cata privada. Cuéntanos qué catáis y te respondemos '
            'con más información.', ('#contacto', 'Ir al formulario'), 'hero')
        + contacto('Diseñemos una solución para tu proyecto',
                   'Dinos qué catáis, cuántas personas participan y con qué frecuencia. Si no encaja, te lo diremos igual.')
    )
    return page('/contacto/', 'Contacto: solicita información | CATARIS', desc, body,
                geo.grafo(geo.org(), geo.web('/contacto/', 'Solicita información', desc,
                                             [('Inicio', '/'), ('Contacto', '/contacto/')])), og('hero'))


def condiciones():
    opciones = [
        fcard('tablet', 'Software de cata', 'La aplicación de cata con tu ficha, en móvil, tablet u ordenador.',
              ('/app-para-cata-de-vinos/', 'Cómo funciona'), 'app'),
        fcard('diamante', 'Cataris Suite 360', 'El sistema presencial para certámenes de varias jornadas, montado en sala.',
              ('/cataris-suite-360/', 'Ver Suite 360'), 'sala'),
        fcard('llave', 'Servicios para concursos', 'Inscripciones, fotografía, cartelería y web, cada uno por separado.',
              (SERVICIOS_URL, 'Ver servicios'), 'muestras'),
    ]
    desc = ('Información y condiciones de CATARIS: cada propuesta se prepara según el tipo de cata, el '
            'volumen de muestras y participantes y la frecuencia. Sin tarifas cerradas.')
    body = (
        cab([('Información y condiciones', None)], 'Condiciones', 'Información y condiciones',
            'Cada caso se estudia por separado. Si buscas software, servicio presencial o apoyo técnico, te '
            'contamos cómo enfocarlo y en qué condiciones.', ('#contacto', 'Solicitar información'))
        + intro('Antes de hablar de precio', 'No publicamos tarifas cerradas',
                ['No tiene sentido dar un precio sin conocer el caso. Una clase de diez alumnos y un certamen de '
                 'varias jornadas no se parecen en nada.',
                 'Por eso cada propuesta se prepara a partir de lo que nos cuentas.'])
        + destacado('Qué necesitamos saber', 'Con esto te orientamos', [
            ('Producto.', 'Vino, aceite, espirituosos u otro producto catable.'),
            ('Volumen.', 'Número aproximado de muestras y de participantes.'),
            ('Frecuencia y sede.', 'Si es una cata puntual o continua, y dónde se hace.'),
        ])
        + lista('Lo que hacemos', 'Tres formas de trabajar con CATARIS',
                'Puedes pedir una sola o combinarlas.', opciones)
        + contacto('Cuéntanos tu caso', 'Te respondemos con más información y condiciones según lo que necesites.')
    )
    return page('/precios/', 'Información y condiciones | CATARIS', desc, body,
                geo.grafo(geo.org(), geo.web('/precios/', 'Información y condiciones', desc,
                                             [('Inicio', '/'), ('Información y condiciones', '/precios/')])),
                og('copas'))
