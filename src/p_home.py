# -*- coding: utf-8 -*-
from layout import *
import geo

PROCESO=[('lista','Alta de muestras<br>y categorías'),('gente','Invitación<br>por QR o enlace'),
         ('movil','Evaluación<br>en tiempo real'),('calc','Cálculo<br>de puntuaciones'),
         ('medalla','Clasificación<br>y medallas'),('desc','Exportación<br>de resultados')]

FAQ=[('¿Qué es Cataris?',
  'Cataris es un software español para organizar concursos y sesiones de cata a ciegas de vino, aceite de '
  'oliva virgen extra y espirituosos. El jurado puntúa desde el móvil o la tablet con la ficha del '
  'reglamento, la organización sigue cada mesa en tiempo real y la clasificación con sus medallas sale al '
  'cerrar la última tanda. Funciona en el navegador, sin instalar nada, y también sin conexión a internet.'),
 ('¿Cuánto cuesta Cataris?',
  'Un concurso de hasta 25 muestras cuesta 149 €; hasta 75 muestras, 349 €; hasta 200 muestras, 690 €. Por '
  'encima de 200 muestras es presupuesto. Las catas de hasta 10 muestras y 5 catadores son gratuitas. Los '
  'catadores nunca pagan y no hay límite de catadores en ningún plan. Para quien cata todo el año hay '
  'licencias anuales: 390 € la licencia Formador y 690 € la licencia Aula. Precios sin IVA.'),
 ('¿Sirve para un concurso pequeño?',
  'Sí, y es el caso más habitual. Una cata de 20, 30 o 40 muestras no necesita infraestructura: los catadores '
  'usan su propio móvil y el organizador crea la sesión en dos minutos. No hay un mínimo de muestras ni de '
  'catadores para usarlo.'),
 ('¿Para qué productos sirve?',
  'Para vino, aceite de oliva virgen extra y espirituosos, que son las tres configuraciones que vienen '
  'preparadas. También para cerveza, café, queso, conservas o agua: cualquier producto que se evalúe con una '
  'ficha sensorial. El producto es una configuración de la ficha, no un programa distinto.'),
 ('¿Los catadores tienen que instalar algo?',
  'No. Escanean un código QR o abren un enlace, escriben su nombre y empiezan a puntuar desde su propio móvil '
  'o tablet. Si el concurso prefiere equipos propios, trabajamos con tablets del evento.'),
 ('¿Tengo que hablar con vosotros para poder empezar?',
  'No. Creas la sesión tú mismo y la tienes funcionando en dos minutos. Solo hablamos contigo si quieres una '
  'ficha a medida de tus bases, si organizas un concurso presencial o si prefieres que lo montemos nosotros.'),
 ('¿Sirve para un concurso oficialmente reconocido?',
  'Sí. La metodología es la habitual en certámenes oficiales: cata a ciegas, mesas con presidente, fichas por '
  'criterios ponderados y umbrales de medalla definidos en las bases. Cada puntuación queda registrada con su '
  'catador, su mesa y su hora, de forma que el resultado es auditable si se solicita.'),
 ('¿Y si en la sala no hay internet?',
  'Es el caso más habitual y está previsto. Para concursos presenciales montamos un servidor local en el recinto '
  'y los dispositivos trabajan contra él. Las puntuaciones se guardan en el dispositivo antes de enviarse, así '
  'que una caída de red no hace perder ninguna ficha.'),
 ('¿Lo usan paneles de cata que evalúan todo el año?',
  'Sí, y es uno de los usos que mejor encaja. Un panel oficial de aceite no cata una vez al año: evalúa de forma '
  'continua. Para esos casos la licencia anual sale mucho mejor que pagar sesión a sesión, y las fichas se '
  'configuran una sola vez.'),
 ('¿Puedo usar la ficha de cata de mis bases?',
  'Sí. Los criterios, las escalas, las ponderaciones y los umbrales de medalla se configuran según el reglamento '
  'de cada concurso. Si tu ficha es distinta de las habituales, la preparamos nosotros antes del evento.'),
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

def build():
    body = (
    # ── HERO ──
    '<div class="hero"><div class="wrap"><div class="hero-grid">'
    '<div>'
      '<p class="eyebrow" style="color:var(--brand-l)">Software de cata profesional</p>'
      '<h1>Software para<br><em>concursos de cata</em></h1>'
      '<p class="sub"><b>Tu concurso, tus reglas.</b> Digitaliza la puntuación del jurado, controla cada mesa '
      'en tiempo real y pasa de las notas a las medallas sin una sola hoja de cálculo.</p>'
      '<p class="sub" style="font-size:.95rem">Vino, AOVE y espirituosos, en concursos, escuelas de cata o '
      'catas privadas. Desde una cata de veinte muestras hasta un certamen de varias jornadas.</p>'
      '<div class="hero-cta"><a class="btn btn-p" href="#contacto">Solicita una demo &rarr;</a>'
      '<a class="btn btn-gh" href="/demo/">Probar la demo &rarr;</a></div>'
      '<div class="hero-feats">'
      '<div>%s<b>En móvil, tablet<br>y ordenador</b><span>Sin instalar nada</span></div>'
      '<div>%s<b>Funciona online<br>y sin conexión</b><span>Aunque falle la wifi</span></div>'
      '<div>%s<b>Resultados fiables<br>y auditables</b><span>Cada nota, trazada</span></div>'
      '</div>'
    '</div>'
    '<div><img class="hero-shot" src="/img/ficha.webp" width="1004" height="904" fetchpriority="high" '
      'alt="Ficha de cata de Cataris en una tablet, con los criterios de vista, olfato, sabor y valoración '
      'global y la puntuación total del vino"></div>'
    '</div></div></div>' % (I['movil'], I['wifi'], I['escudo'])

    + geo.definicion(
      '<b>Cataris es un software para concursos y paneles de cata</b> de vino, aceite de oliva virgen extra '
      'y espirituosos. El jurado puntúa a ciegas desde el móvil o la tablet con la ficha del reglamento, la '
      'organización sigue cada mesa en tiempo real y la clasificación con sus medallas sale al cerrar la '
      'última tanda, sin pasar por una hoja de cálculo. Lo usan concursos de cata, escuelas de cata, paneles '
      'de cata oficiales, bodegas y almazaras, desde catas de veinte muestras hasta certámenes '
      'internacionales de más de quinientas.')
    + bloque_sectores()
    + bloque_casos()
    + bloque_proceso()

    # ── AUTOSERVICIO ──
    + '<section class="dark"><div class="wrap center">'
      '<p class="eyebrow">Sin esperar a nadie</p><h2>Lo creas tú, en dos minutos</h2>'
      '<p class="lead">Sin reuniones previas, sin que nadie tenga que configurarte la cuenta y sin esperar la '
      'respuesta a un correo. Entras, creas la sesión y mandas el enlace. Hoy mismo.</p>'
      '<div class="pasos" style="text-align:left">'
      '<div class="paso"><div class="n">1</div><h3>Creas la sesión</h3><p>Nombre, qué vais a catar y cuántas '
      'muestras. Tres campos. Los códigos ciegos se generan solos.</p></div>'
      '<div class="paso"><div class="n">2</div><h3>Imprimes y repartes</h3><p>Las etiquetas de las botellas salen '
      'en PDF listas para pegar, y el enlace se manda por WhatsApp o se proyecta como QR.</p></div>'
      '<div class="paso"><div class="n">3</div><h3>Catan</h3><p>Entran, escriben su nombre y puntúan. Sin instalar '
      'nada, sin crear cuenta y sin contraseñas que recordar.</p></div>'
      '</div>'
      '<a class="btn btn-p" href="/demo/" style="margin-top:38px">Probar la demostración &rarr;</a>'
      '<p style="margin-top:14px;font-size:.86rem;color:rgba(255,255,255,.6)">Se abre en el móvil y '
      'recorres una cata completa en dos minutos.</p>'
      '</div></section>'

    # ── FICHA ──
    + '<section><div class="wrap split"><div class="tx">'
      '<p class="eyebrow">Para los catadores</p><h2>Una ficha pensada para catar</h2>'
      '<p class="lead">No es un cuadro de texto con una nota al lado. Es tu ficha, con tus criterios, tus escalas '
      'y tus ponderaciones, y toda ella cabe en una sola pantalla.</p>'
      '<ul class="chk">'
      '<li>Criterios, escalas y ponderaciones configurables</li>'
      '<li>Puntuación total y medalla provisional, si tu reglamento lo permite</li>'
      '<li>Indicador de criterios completados: nadie envía una ficha a medias</li>'
      '<li>Cata a ciegas real: código de muestra y nada más</li>'
      '</ul></div>'
      '<img src="/img/ficha-detalle.webp" width="1000" height="1017" loading="lazy" '
      'alt="Detalle de la rejilla de puntuación: vista, olfato, sabor y valoración global con sus escalas">'
      '</div></section>'

    # ── PANEL ──
    + '<section class="alt"><div class="wrap split rev"><div class="tx">'
      '<p class="eyebrow">Para la organización</p><h2>Cada mesa, bajo control</h2>'
      '<p class="lead">El panel muestra el avance real del concurso y te deja resolver cualquier incidencia sin '
      'levantarte de la mesa de dirección. Y lo mismo desde el móvil, mientras recorres la sala.</p>'
      '<ul class="chk">'
      '<li>Estado y progreso de cada mesa en tiempo real</li>'
      '<li>Apertura y cierre de tandas, recatas y descalificaciones</li>'
      '<li>Registro de incidencias y auditoría de incongruencias</li>'
      '<li>Servidor local en sala si el recinto no tiene cobertura</li>'
      '</ul></div>'
      '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
      'alt="Panel de gestión de Cataris con el estado en directo de las mesas y el progreso de cada una">'
      '</div></section>'

    # ── CASO ──
    + '<section id="virtus" class="alt" style="padding-top:0"><div class="wrap"><div class="caso">'
      '<div class="ph" style="background-image:url(\'/img/hero.webp\')"><div class="tx">'
      '<p class="eyebrow" style="color:rgba(255,255,255,.62)">Caso de éxito</p>'
      '<h2>International<br>Awards Virtus</h2>'
      '<p>Cuatro años digitalizando un concurso internacional de vinos, espirituosos y aceite de oliva virgen '
      'extra, con jurados de varios países y cientos de muestras.</p>'
      '<div class="nums"><div><b>560+</b><span>Muestras</span></div><div><b>35+</b><span>Catadores</span></div>'
      '<div><b>25</b><span>Tablets</span></div><div><b>3</b><span>Jornadas</span></div></div>'
      '</div></div>'
      '<div class="rt"><h3>Resultados que generan confianza</h3><ul class="chk">'
      '<li>Trazabilidad completa: cada puntuación con su catador, su mesa y su hora</li>'
      '<li>Control total del proceso por el presidente de mesa</li>'
      '<li>Gestión de incidencias: recatar, posponer o anular una muestra</li>'
      '<li>Informes y exportación inmediata al cerrar la sesión</li>'
      '<li>Probado en condiciones reales de sala, con la wifi en contra</li>'
      '</ul></div></div></div></section>'

    # ── MARCA BLANCA ──
    + '<section><div class="wrap"><div class="center">'
      '<p class="eyebrow">Marca blanca</p><h2>Con la marca de tu concurso</h2>'
      '<p class="lead">Los catadores entran y ven tu nombre, tu logotipo y tus colores. Cataris queda detrás, '
      'haciendo el trabajo. Disponible en las licencias anuales y en los concursos a medida.</p></div>'
      '<img src="/img/whitelabel.webp" width="1400" height="1090" loading="lazy" '
      'style="margin-top:40px;border-radius:15px;box-shadow:var(--sh)" '
      'alt="El mismo sistema con tres identidades distintas: un concurso de vinos, uno de aceite de oliva virgen '
      'extra y uno de café">'
      '</div></section>'

    # ── PRECIOS ──
    + ('<section class="alt"><div class="wrap"><div class="center">'
      '<p class="eyebrow">Precios</p><h2>Pagas por muestras,<br>no por catadores</h2>'
      '<p class="lead">Un concurso de 30 muestras no cuesta lo mismo que uno de 300. Los catadores nunca pagan: '
      'el cliente es quien organiza.</p></div>'
      '<div style="margin-top:42px">%s</div>'
      '<p class="center" style="margin-top:22px;font-size:.86rem;color:var(--muted)">Precios por concurso, sin '
      'cuotas mensuales. IVA no incluido.</p>'
      '<p class="center" style="margin-top:22px"><a class="btn btn-o" href="/precios/">'
      'Licencias anuales y servicio 360 &rarr;</a></p>'
      '</div></section>' % tabla_precios())

    + geo.datos(geo.DATOS_BASE)
    + bloque_faq()
    + cta()
    + contacto('Tu próximo concurso puede ser mucho más sencillo',
      'Cuéntanos cuántas muestras y catadores esperas y te proponemos la configuración que encaja. Si lo '
      'prefieres, te enseñamos el sistema funcionando en una demostración de quince minutos.')
    )

    ld = geo.grafo(
      geo.org(),
      {"@type":"WebSite","@id":D+"/#web","url":D+"/","name":"Cataris","inLanguage":"es-ES",
       "publisher":{"@id":D+"/#org"}},
      geo.sw(),
      geo.web('/', 'Software para concursos de cata',
              'Software para concursos y paneles de cata de vino, AOVE y espirituosos.'),
      geo.howto(),
      ld_faq())

    return page('/', 'Software para concursos de cata | Cataris',
      'Software profesional para concursos de cata de vino, AOVE y espirituosos. Digitaliza la puntuación del '
      'jurado, controla las mesas en tiempo real y obtén clasificaciones y medallas. Desde 149 € por concurso.',
      body, ld)
