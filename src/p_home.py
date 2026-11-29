# -*- coding: utf-8 -*-
from layout import *
import geo
from portada import portada, T_ES

PROCESO=[('lista','Alta de muestras<br>y categorías'),('gente','Invitación<br>por QR o enlace'),
         ('movil','Evaluación<br>en tiempo real'),('calc','Cálculo<br>de puntuaciones'),
         ('medalla','Clasificación<br>y medallas'),('desc','Exportación<br>de resultados')]

FAQ=[('¿Qué es Cataris?',
  'Cataris es un software de cata — una aplicación de cata o app de cata — para concursos, escuelas de '
  'cata, catas privadas de bodegas y organismos, y paneles de aceite. El catador puntúa a ciegas desde '
  'tablet, móvil u ordenador con la ficha que corresponda; el sistema calcula las puntuaciones y al '
  'cerrar la sesión están la clasificación y las medallas. Funciona en el navegador, sin instalar nada.'),
 ('¿Es solo para concursos?',
  'No. El concurso es el caso más visible, pero la mayoría de las catas que se hacen cada año son clases '
  'de escuela, controles internos de bodegas y almazaras, y sesiones de panel de aceite. Cataris está '
  'pensado para los cuatro casos, con la misma herramienta configurada de otra manera.'),
 ('¿Cuántas versiones hay y en qué se diferencian?',
  'Tres. Cataris es la sencilla: la montas tú en dos minutos, con fichas ya preparadas, sin mesas ni '
  'tandas, y cuesta desde 149 € por concurso. Cataris Pro añade la ficha a medida de tu reglamento, las '
  'mesas con presidente y la marca blanca, y va a presupuesto. Cataris Suite 360 es el certamen '
  'completo: inscripciones, equipamiento, servidor local en sala y nosotros allí durante las jornadas.'),
 ('¿Cuánto cuesta?',
  'La versión sencilla se paga por muestras: hasta 25 muestras, 149 €; hasta 75, 349 €; hasta 200, 690 €. '
  'Hasta 10 muestras y 5 catadores es gratis. Los catadores nunca pagan y no hay límite de catadores. Para '
  'quien cata todo el año hay licencias anuales: 390 € la licencia Formador y 690 € la licencia Aula. '
  'Cataris Pro y Cataris Suite 360 se presupuestan según el alcance. Precios sin IVA.'),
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
  'puntúan desde tablet, móvil u ordenador. Ni cuenta, ni contraseña, ni app que descargar.'),
 ('¿Tengo que hablar con vosotros para empezar?',
  'Con la versión sencilla, no: creas la sesión tú mismo y la tienes funcionando en dos minutos. Hablamos '
  'contigo cuando necesitas una ficha a medida de tus bases, mesas y tandas, o un concurso presencial, '
  'que es cuando entran Cataris Pro y Cataris Suite 360.'),
 ('¿Y si en la sala no hay internet?',
  'Eso lo resuelve Cataris Suite 360, montando un servidor local en el recinto para que los dispositivos '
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
    usos = ''.join('<a class="sec" href="%s"><div class="top">%s</div>'
      '<div class="bd"><h3>%s</h3><p>%s</p><span class="go">Ver detalle &rarr;</span></div></a>'
      % (u, I[ic], n, d) for n, ic, u, d in USOS)

    P = portada(T_ES)
    body = (
    P['hero'] + P['ideal'] + P['tiers'] + P['gal'] + P['exp']

    # ══ USOS ══
    + ('<section id="usos" class="center fijo"><div class="wrap">'
       '<p class="eyebrow">Para qué se usa</p><h2>No solo concursos</h2>'
       '<p class="lead">El concurso es el caso más visible, pero no es el más frecuente. La mayoría de las '
       'catas son clases, controles internos y sesiones de panel — con vino, AOVE, cerveza, agua, queso '
       'u otro producto.</p>'
       '<div class="g4" style="margin-top:46px;text-align:left">%s</div></div></section>' % usos)

    + banda_foto('Tu cata, tus reglas.<br>Sin papel ni hoja de cálculo',
        'Catador con una copa de vino en una mano y el móvil en la otra, en una sala de cata luminosa. '
        'Plano medio, fondo desenfocado, tonos neutros.', eyebrow='Cataris')

    # ══ LO COMÚN ══
    + geo.bloque_comun()

    # ══ ACEITE ══
    + '<section class="wine aove-sec" id="aceite"><div class="wrap split">'
      '<div class="tx">'
      '<p class="eyebrow">Software de cata de aceite · AOVE</p>'
      '<h2>Software de cata para paneles de aceite de oliva virgen extra</h2>'
      '<p class="lead">Un concurso de vino ocurre una vez al año. Un <b>panel de cata de AOVE</b> evalúa '
      'semana tras semana durante toda la campaña, con el mismo protocolo y el mismo equipo. Cataris está '
      'pensado para ese ritmo: atributos positivos y defectos, mediana al cerrar y histórico de cada muestra.</p>'
      '<ul class="chk">'
      '<li>Ficha de panel: frutado, amargo, picante y defectos, en tu escala</li>'
      '<li>Mediana del defecto y del frutado calculadas al cerrar la sesión</li>'
      '<li>Grado de acuerdo entre catadores antes de validar la cata</li>'
      '<li>Histórico completo de las muestras del panel a lo largo de la campaña</li>'
      '<li>Licencia anual: más rentable que pagar sesión a sesión</li>'
      '</ul>'
      '<p class="aove-cta"><a class="btn btn-w" href="/cata-de-aceite/">'
      'Ver Cataris para cata de aceite &rarr;</a></p>'
      '</div>'
      '<figure class="aove-fig">'
      '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
      'alt="Software de cata de aceite: panel de seguimiento de sesión AOVE con el estado de cada catador">'
      '<figcaption>Seguimiento en directo de un panel de cata de AOVE</figcaption>'
      '</figure>'
      '</div></section>'

    # ══ LAS TRES SOLUCIONES ══
    + geo.bloque_soluciones('Qué lleva cada versión', 'Basic, Pro y Suite 360 comparten el mismo motor de cata. '
      'Lo que lleva cada una está escrito abajo, sin letra pequeña: si algo no aparece en tu columna, no lo tienes.')

    # ══ FICHA (común) ══
    + ('<section class="fijo dark ficha-sec"><div class="wrap split"><div class="tx">'
      '<p class="eyebrow">La ficha de cata</p>'
      '<h2>Una ficha pensada para catar, no para rellenar formularios</h2>'
      '<p class="lead">La <b>aplicación de cata</b> muestra criterios, escalas y ponderaciones en una sola '
      'pantalla. El catador puntúa a ciegas desde <b>tablet, móvil u ordenador</b>: abre un enlace o un QR, '
      'sin instalar nada. Al cerrar la sesión, el software de cata calcula medias, clasificación y medallas.</p>'
      '<ul class="chk">'
      '<li>Fichas listas: 100 puntos, 20 puntos o ficha de panel de AOVE</li>'
      '<li>Cada criterio con su escala; la puntuación total se actualiza al instante</li>'
      '<li>Aviso si falta algún criterio: no se cierra una ficha a medias</li>'
      '<li>Cata a ciegas real: solo el código de muestra, sin marca ni añada</li>'
      '<li>Misma ficha en tablet, móvil y ordenador; tipografía y botones pensados para sala</li>'
      '<li>En Pro y Suite 360, ficha a medida según tu reglamento</li>'
      '</ul>'
      '<p class="ficha-cta">'
      '<a class="btn btn-w" href="#contacto">Solicitar ficha personalizada a medida &rarr;</a>'
      '</p>'
      '</div>'
      '<img src="/img/ficha-detalle.webp" width="1000" height="1017" loading="lazy" '
      'alt="Ficha de cata de Cataris en detalle: bloques de puntuación, escalas y total en pantalla">'
      '</div></section>')

    # ══ CASO VIRTUS (Premium) · ancho completo, titular dentro del panel ══
    + ('<section id="virtus" class="fijo caso-sec">'
      '<div class="caso">'
      '<div class="ph" style="background-image:url(\'/img/hero.webp\')"><div class="tx">'
      '<p class="eyebrow">Caso de éxito</p>'
      '<p class="caso-badge">Cataris Suite 360</p>'
      '<h2 class="caso-title">Concurso internacional de cata digitalizado con Cataris Suite 360</h2>'
      '<p class="caso-name">International Awards Virtus</p>'
      '<p>Cuatro años digitalizando un <b>concurso internacional de vinos, espirituosos y AOVE</b>, '
      'con jurados de varios países. Tres ediciones se celebraron en Lisboa: mesas, tandas, servidor '
      'local en sala y resultados al cerrar la última jornada.</p>'
      '<div class="nums">'
      '<div><b>560+</b><span>Muestras</span></div>'
      '<div><b>35+</b><span>Catadores</span></div>'
      '<div><b>25</b><span>Tablets</span></div>'
      '<div><b>3</b><span>Jornadas</span></div>'
      '</div></div></div>'
      '<div class="rt">'
      '<h3>Qué resolvió Suite 360 en Virtus</h3>'
      '<p class="caso-lead">Un certamen de este tamaño necesita trazabilidad, control de mesa y '
      'funcionamiento aunque falle la wifi. Eso es Cataris Suite 360.</p>'
      '<ul class="chk">'
      '<li>Cientos de muestras en tres jornadas, sin fichas en papel</li>'
      '<li>Cada puntuación con catador, mesa y hora registrados</li>'
      '<li>Presidente de mesa: apertura, cierre, recatas y descalificaciones</li>'
      '<li>Servidor local en sala cuando la red exterior no aguantaba</li>'
      '<li>Informes y exportación al cerrar la última tanda</li>'
      '</ul>'
      '<p class="caso-note">Una cata de treinta muestras no necesita Suite 360: ahí encajan Basic o Pro. '
      'Para un concurso internacional de varias jornadas, sí.</p>'
      '<p class="caso-cta"><a class="btn btn-p" href="#contacto">Solicitar información Suite 360 &rarr;</a></p>'
      '</div></div></section>')

    + geo.datos(geo.DATOS_BASE)
    + bloque_faq()
    + P['cierre']
    + contacto('Cuéntanos qué cata quieres montar',
      'Dinos qué producto vas a catar (vino, AOVE, cerveza, agua, queso…), cuántas muestras y cuántos '
      'catadores, y te decimos cuál de las tres versiones te encaja. Si es la sencilla, probablemente '
      'puedas empezar hoy mismo sin hablar con nadie.')
    )

    ld = geo.grafo(
      geo.org(),
      {"@type":"WebSite","@id":D+"/#web","url":D+"/","name":"Cataris","inLanguage":"es-ES",
       "publisher":{"@id":D+"/#org"}},
      geo.sw(),
      geo.web('/', 'Software de cata para concursos, escuelas y catas privadas',
              'Software de cata para cualquier producto catable: vino, AOVE, cerveza, agua, queso y más.'),
      ld_faq())

    return page('/', 'Software de cata para concursos, escuelas y catas privadas | Cataris',
      'Software de cata para cualquier producto catable: vino, aceite, cerveza, agua, queso y más. '
      'Concursos, escuelas y catas privadas. Tres versiones, desde 149 €.',
      body, ld)
