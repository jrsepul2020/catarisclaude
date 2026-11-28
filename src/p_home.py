# -*- coding: utf-8 -*-
from layout import *
import geo

PROCESO=[('lista','Alta de muestras<br>y categorías'),('gente','Invitación<br>por QR o enlace'),
         ('movil','Evaluación<br>en tiempo real'),('calc','Cálculo<br>de puntuaciones'),
         ('medalla','Clasificación<br>y medallas'),('desc','Exportación<br>de resultados')]

FAQ=[('¿Qué es Cataris?',
  'Cataris es un software de cata. Se usa en concursos, en escuelas de cata, en catas privadas de bodegas '
  'y organismos y en paneles de cata de aceite. El catador puntúa a ciegas desde su móvil o una tablet con '
  'la ficha que corresponda, el sistema calcula las puntuaciones y al cerrar la sesión están la '
  'clasificación y las medallas. Funciona en el navegador, sin instalar nada.'),
 ('¿Es solo para concursos?',
  'No. El concurso es el caso más visible, pero la mayoría de las catas que se hacen cada año son clases '
  'de escuela, controles internos de bodegas y almazaras, y sesiones de panel de aceite. Cataris está '
  'pensado para los cuatro casos, con la misma herramienta configurada de otra manera.'),
 ('¿Cuántas versiones hay y en qué se diferencian?',
  'Tres. Cataris es la sencilla: la montas tú en dos minutos, con fichas ya preparadas, sin mesas ni '
  'tandas, y cuesta desde 149 € por concurso. Cataris Pro añade la ficha a medida de tu reglamento, las '
  'mesas con presidente y la marca blanca, y va a presupuesto. Cataris Pro Premium es el certamen '
  'completo: inscripciones, equipamiento, servidor local en sala y nosotros allí durante las jornadas.'),
 ('¿Cuánto cuesta?',
  'La versión sencilla se paga por muestras: hasta 25 muestras, 149 €; hasta 75, 349 €; hasta 200, 690 €. '
  'Hasta 10 muestras y 5 catadores es gratis. Los catadores nunca pagan y no hay límite de catadores. Para '
  'quien cata todo el año hay licencias anuales: 390 € la licencia Formador y 690 € la licencia Aula. '
  'Cataris Pro y Cataris Pro Premium se presupuestan según el alcance. Precios sin IVA.'),
 ('¿Sirve para una cata pequeña?',
  'Sí, y es el caso más habitual. Una cata de 20, 30 o 40 muestras no necesita infraestructura ninguna: '
  'creas la sesión, mandas el enlace y los catadores usan su propio móvil. No hay mínimo de muestras ni '
  'de catadores.'),
 ('¿Qué ficha de cata usa?',
  'La que necesites. Vienen preparadas las estructuras de 100 y de 20 puntos que emplean los certámenes '
  'internacionales, y las de panel de aceite con sus atributos positivos y sus defectos. Si tu '
  'organización tiene una ficha propia, se configura: eso es Cataris Pro.'),
 ('¿Los catadores tienen que instalar algo?',
  'No, en ninguna de las tres versiones. Escanean un código QR o abren un enlace, escriben su nombre y '
  'puntúan desde su propio móvil o tablet. Ni cuenta, ni contraseña, ni aplicación que descargar.'),
 ('¿Tengo que hablar con vosotros para empezar?',
  'Con la versión sencilla, no: creas la sesión tú mismo y la tienes funcionando en dos minutos. Hablamos '
  'contigo cuando necesitas una ficha a medida de tus bases, mesas y tandas, o un concurso presencial, '
  'que es cuando entran Cataris Pro y Cataris Pro Premium.'),
 ('¿Y si en la sala no hay internet?',
  'Eso lo resuelve Cataris Pro Premium, montando un servidor local en el recinto para que los dispositivos '
  'no dependan de la red exterior. Las otras dos versiones funcionan en la nube y necesitan conexión.'),
 ('¿Lo usan paneles de cata que evalúan todo el año?',
  'Sí, y es uno de los usos que mejor encaja. Un panel de aceite no cata una vez al año: evalúa de forma '
  'continua durante la campaña. Para esos casos la licencia anual sale mucho mejor que pagar sesión a '
  'sesión, y las fichas se configuran una sola vez.'),
 ('¿Emitís factura?',
  'Sí, factura con los datos fiscales de tu organización, válida para bodegas, consejos reguladores, '
  'asociaciones y administraciones públicas.')]


def bloque_sectores():
    c=''.join('<a class="sec" href="%s"><div class="top" style="background:var(--%s)">%s</div>'
      '<div class="bd"><h3>%s</h3><p>%s</p><span class="go">Ver detalle &rarr;</span></div></a>'
      %(u,col,I[ic],n,d) for n,col,ic,u,d in SECTORES)
    return ('<section id="solucion" class="center"><div class="wrap">'
      '<p class="eyebrow">Para qué productos</p>'
      '<h2>Una solución adaptable a cada producto</h2>'
      '<p class="lead">Cada producto se evalúa con criterios distintos. Cataris carga la ficha que corresponda '
      'y se adapta al reglamento, a las escalas y a los umbrales de medalla de cada organización.</p>'
      '<div class="g4" style="margin-top:46px;text-align:left">%s</div></div></section>') % c

def bloque_casos():
    c=''.join('<a class="esc" href="%s">%s<h3>%s</h3><p>%s</p><span class="go">&rarr;</span></a>'
              %(u,I[ic],n,d) for n,ic,u,d in CASOS)
    return ('<section class="wine"><div class="wrap"><div class="esc-grid">'
      '<div><p class="eyebrow">Versiones de uso</p><h2>Una herramienta,<br>múltiples escenarios</h2>'
      '<p class="lead">Cataris se adapta al tipo de cata, al tamaño del evento y a quién lo organiza. '
      'El mismo sistema, configurado según lo que necesites.</p></div>'
      '<div class="esc-cards">%s</div></div></div></section>') % c

def bloque_proceso(dark=False):
    p=''.join('<div>%s<b>%s</b></div>'%(I[ic],t) for ic,t in PROCESO)
    return ('<section class="center%s"><div class="wrap"><p class="eyebrow">De principio a fin</p>'
      '<h2>Todo el proceso de la cata,<br>en una sola plataforma</h2>'
      '<div class="proc">%s</div></div></section>') % (' dark' if dark else '', p)

def bloque_faq(items=None, titulo='Preguntas habituales'):
    items = items or FAQ
    d=''.join('<details%s><summary>%s</summary><p>%s</p></details>'
              %(' open' if i==0 else '',q,a) for i,(q,a) in enumerate(items))
    return ('<section class="alt"><div class="wrap narrow"><div class="center">'
      '<p class="eyebrow">Dudas frecuentes</p><h2>%s</h2></div>'
      '<div style="margin-top:34px">%s</div></div></section>') % (titulo, d)

def ld_faq(items=None):
    items = items or FAQ
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

def tabla_precios():
    rows=[('free','Demostración','Hasta 10','Hasta 5','Gratis'),
          ('','Pequeño','Hasta 25','Sin límite','149 €'),
          ('','Medio','Hasta 75','Sin límite','349 €'),
          ('','Grande','Hasta 200','Sin límite','690 €'),
          ('','Más de 200 muestras','Sin límite','Sin límite','A medida')]
    return ('<table class="tbl pr"><thead><tr><th>Concurso</th><th>Muestras</th><th>Catadores</th>'
      '<th>Precio</th></tr></thead><tbody>%s</tbody></table>'
      % ''.join('<tr%s><td data-l="Concurso">%s</td><td data-l="Muestras">%s</td>'
                '<td data-l="Catadores">%s</td><td data-l="Precio">%s</td></tr>'
                %(' class="free"' if f else '',a,b,c,d) for f,a,b,c,d in rows))

USOS = [
 ('Concursos de cata','trofeo','/concursos-de-cata/',
  'Consejos reguladores, denominaciones de origen, asociaciones y certámenes, desde veinte muestras hasta '
  'varias jornadas.'),
 ('Escuelas de cata','birrete','/escuelas-de-cata/',
  'Cursos, escuelas de sumillería y paneles en formación que catan durante todo el año.'),
 ('Catas privadas','privado','/catas-privadas/',
  'Bodegas, almazaras, distribuidores y organismos que evalúan sus muestras y dejan constancia.'),
 ('Paneles de aceite','oliva','/cata-de-aceite/',
  'Paneles de cata de AOVE que evalúan cada semana, no una vez al año.'),
]

def build():
    usos = ''.join('<a class="sec" href="%s"><div class="top" style="background:var(--%s)">%s</div>'
      '<div class="bd"><h3>%s</h3><p>%s</p><span class="go">Ver detalle &rarr;</span></div></a>'
      % (u, col, I[ic], n, d) for (n, ic, u, d), col in zip(USOS, ['vino','agua','esp','aove']))

    productos = ''.join('<a class="esc" href="%s">%s<h3>%s</h3><p>%s</p><span class="go">&rarr;</span></a>'
      % (u, I[ic], n, d) for n, col, ic, u, d in SECTORES[:3])

    body = (
    # ══ HERO ══
    '<div class="hero"><div class="wrap"><div class="hero-grid">'
    '<div>'
      '<p class="eyebrow" style="color:var(--brand-l)">Software de cata profesional</p>'
      '<h1>Software de cata para<br><em>concursos, escuelas y bodegas</em></h1>'
      '<p class="sub"><b>Tu cata, tus reglas.</b> Los catadores puntúan desde su móvil con la ficha que '
      'necesites, y al cerrar la sesión tienes las puntuaciones, la clasificación y las medallas calculadas. '
      'Sin papel y sin hoja de cálculo.</p>'
      '<p class="sub" style="font-size:.95rem">Concursos, escuelas de cata, catas privadas en bodegas y '
      'organismos, y paneles de aceite. Vino, AOVE y espirituosos.</p>'
      '<div class="hero-cta"><a class="btn btn-p" href="#contacto">Solicita una demo &rarr;</a>'
      '<a class="btn btn-gh" href="/demo/">Probar la demo &rarr;</a></div>'
      '<div class="hero-feats">'
      '<div>%s<b>En móvil, tablet<br>y ordenador</b><span>Sin instalar nada</span></div>'
      '<div>%s<b>La ficha que<br>necesites</b><span>Oficial o a medida</span></div>'
      '<div>%s<b>Resultados<br>al cerrar</b><span>Sin recuento a mano</span></div>'
      '</div>'
    '</div>'
    '<div><img class="hero-shot" src="/img/ficha.webp" width="1004" height="904" fetchpriority="high" '
      'alt="Ficha de cata de Cataris en una tablet, con los criterios de vista, olfato, sabor y valoración '
      'global y la puntuación total"></div>'
    '</div></div></div>' % (I['movil'], I['doc'], I['medalla'])

    + geo.definicion(
      '<b>Cataris es un software de cata.</b> Se usa en concursos, pero no solo: también en escuelas de '
      'cata, en catas privadas de bodegas y organismos y en paneles de aceite que evalúan todo el año. '
      'El catador puntúa a ciegas desde su móvil o una tablet con la ficha que corresponda, el sistema '
      'hace las cuentas y al cerrar la sesión están los resultados. Se vende en tres versiones de distinto '
      'alcance, desde una cata que montas tú en dos minutos hasta un certamen completo con nosotros en la '
      'sala.')

    # ══ USOS ══
    + ('<section id="usos" class="center fijo"><div class="wrap">'
       '<p class="eyebrow">Para qué se usa</p><h2>No solo concursos</h2>'
       '<p class="lead">El concurso es el caso más visible, pero no es el más frecuente. La mayoría de las '
       'catas que se hacen cada año son clases, controles internos y sesiones de panel.</p>'
       '<div class="g4" style="margin-top:46px;text-align:left">%s</div></div></section>' % usos)

    + banda_foto('Tu cata, tus reglas.<br>Sin papel ni hoja de cálculo',
        'Catador con una copa de vino en una mano y el móvil en la otra, en una sala de cata luminosa. '
        'Plano medio, fondo desenfocado, tonos neutros.', eyebrow='Cataris')

    # ══ LO COMÚN ══
    + geo.bloque_comun()

    # ══ ACEITE ══
    + '<section class="wine"><div class="wrap split"><div class="tx">'
      '<p class="eyebrow">Aceite de oliva</p><h2>El aceite no se cata<br>una vez al año</h2>'
      '<p class="lead">Un concurso de vino ocurre una vez y se acaba. Un panel de cata de aceite evalúa de '
      'forma continua durante toda la campaña, sesión tras sesión, con el mismo equipo y el mismo protocolo. '
      'Es el uso que mejor encaja con Cataris y el que más veces al año lo pone a trabajar.</p>'
      '<ul class="chk">'
      '<li>Atributos positivos y defectos, en la escala de tu panel</li>'
      '<li>Mediana del defecto y del frutado calculadas al cerrar</li>'
      '<li>Grado de acuerdo entre catadores antes de dar la sesión por buena</li>'
      '<li>Histórico de todas las muestras del panel</li>'
      '<li>Licencia anual: sale mejor que pagar sesión a sesión</li>'
      '</ul>'
      '<p style="margin-top:24px"><a class="btn btn-w" href="/cata-de-aceite/">'
      'Cataris para aceite &rarr;</a></p></div>'
      '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
      'alt="Pantalla de seguimiento de una sesión de panel con el estado de cada catador">'
      '</div></section>'

    # ══ LAS TRES SOLUCIONES ══
    + geo.bloque_soluciones()

    # ══ FICHA (común) ══
    + '<section><div class="wrap split"><div class="tx">'
      '<p class="eyebrow">Para los catadores</p><h2>Una ficha pensada para catar</h2>'
      '<p class="lead">No es un cuadro de texto con una nota al lado. Criterios, escalas y ponderaciones, '
      'en una sola pantalla. Vienen preparadas las estructuras que usan los certámenes internacionales y '
      'las de panel de aceite, y se pueden adaptar a las tuyas.</p>'
      '<ul class="chk">'
      '<li>Escalas de 100 o de 20 puntos, o la que uses</li>'
      '<li>Puntuación total a la vista mientras se puntúa</li>'
      '<li>Aviso si queda algún criterio sin puntuar</li>'
      '<li>Cata a ciegas real: código de muestra y nada más</li>'
      '</ul></div>'
      '<img src="/img/ficha-detalle.webp" width="1000" height="1017" loading="lazy" '
      'alt="Detalle de la rejilla de puntuación con sus bloques y escalas">'
      '</div></section>'

    # ══ PANEL DE DIRECCIÓN (Pro y Premium) ══
    + ('<section class="alt"><div class="wrap split rev"><div class="tx">'
      '%s'
      '<h2>Cada mesa, bajo control</h2>'
      '<p class="lead">Cuando el concurso se organiza en mesas y tandas, el panel de dirección muestra el '
      'avance real y deja resolver las incidencias sin levantarse. Esto no está en la versión sencilla: '
      'ahí no hay mesas, y por eso no hace falta.</p>'
      '<ul class="chk">'
      '<li>Estado y progreso de cada mesa en tiempo real</li>'
      '<li>Apertura y cierre de tandas, recatas y descalificaciones</li>'
      '<li>Registro de incidencias y auditoría de incongruencias</li>'
      '<li>Marca blanca: tu nombre, tu logotipo y tus colores</li>'
      '</ul></div>'
      '<img src="/img/whitelabel.webp" width="1400" height="1090" loading="lazy" '
      'alt="El mismo sistema con tres identidades distintas: un concurso de vinos, uno de aceite y uno de café">'
      '</div></section>' % geo.enqual('Cataris Pro', 'Cataris Pro Premium'))

    # ══ CASO VIRTUS (Premium) ══
    + ('<section id="virtus" class="alt" style="padding-top:0"><div class="wrap"><div class="caso">'
      '<div class="ph" style="background-image:url(\'/img/hero.webp\')"><div class="tx">'
      '%s'
      '<h2>International<br>Awards Virtus</h2>'
      '<p>Cuatro años digitalizando un concurso internacional de vinos, espirituosos y aceite de oliva '
      'virgen extra, con jurados de varios países. Tres de sus ediciones se celebraron en Lisboa.</p>'
      '<div class="nums"><div><b>560+</b><span>Muestras</span></div><div><b>35+</b><span>Catadores</span></div>'
      '<div><b>25</b><span>Tablets</span></div><div><b>3</b><span>Jornadas</span></div></div>'
      '</div></div>'
      '<div class="rt"><h3>Lo que tuvo que aguantar</h3><ul class="chk">'
      '<li>Cientos de muestras en tres jornadas, sin una ficha en papel</li>'
      '<li>Trazabilidad completa: cada puntuación con su catador, su mesa y su hora</li>'
      '<li>Control del proceso por el presidente de mesa</li>'
      '<li>Una sede con la wifi en contra, resuelta con servidor local en sala</li>'
      '<li>Informes y exportación al cerrar la última tanda</li>'
      '</ul>'
      '<p style="margin-top:20px;font-size:.84rem;color:var(--muted)">Un certamen de este tamaño es '
      'Cataris Pro Premium. Una cata de treinta muestras no necesita nada de esto.</p>'
      '</div></div></div></section>' % geo.enqual('Cataris Pro Premium'))

    # ══ PRODUCTOS ══
    + ('<section class="dark"><div class="wrap"><div class="esc-grid">'
       '<div><p class="eyebrow">Qué se puede catar</p><h2>El producto es<br>una configuración</h2>'
       '<p class="lead">Vino, aceite y espirituosos vienen preparados, cada uno con sus criterios y sus '
       'escalas. Cerveza, café, queso o agua se configuran igual: cualquier producto con ficha sensorial '
       'cabe, porque lo que cambia es la ficha, no el programa.</p></div>'
       '<div class="esc-cards">%s</div></div></div></section>' % productos)

    + geo.datos(geo.DATOS_BASE)
    + bloque_faq()
    + cta()
    + contacto('Cuéntanos qué cata quieres montar',
      'Dinos qué vas a catar, cuántas muestras y cuántos catadores, y te decimos cuál de las tres versiones '
      'te encaja. Si es la sencilla, probablemente puedas empezar hoy mismo sin hablar con nadie.')
    )

    ld = geo.grafo(
      geo.org(),
      {"@type":"WebSite","@id":D+"/#web","url":D+"/","name":"Cataris","inLanguage":"es-ES",
       "publisher":{"@id":D+"/#org"}},
      geo.sw(),
      geo.web('/', 'Software de cata para concursos, escuelas y catas privadas',
              'Software de cata en tres versiones, para concursos, escuelas, catas privadas y paneles.'),
      ld_faq())

    return page('/', 'Software de cata para concursos, escuelas y catas privadas | Cataris',
      'Software de cata para concursos, escuelas de cata, catas privadas en bodegas y paneles de aceite. '
      'Los catadores puntúan desde el móvil y los resultados salen al cerrar. Tres versiones, desde 149 €.',
      body, ld)
