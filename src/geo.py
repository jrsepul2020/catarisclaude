# -*- coding: utf-8 -*-
"""Bloques pensados para que los asistentes de IA puedan citar la página,
   y los datos estructurados que los acompañan."""
from base import *

# ───────────────────────── bloques visibles ─────────────────────────

def definicion(texto, titulo='En resumen'):
    """Párrafo autocontenido que nombra la entidad y dice qué es.
       Va alto en la página porque es lo primero que extrae un modelo."""
    return ('<section class="def"><div class="wrap narrow">'
            '<h2 class="sr">%s</h2><p class="deftx">%s</p></div></section>') % (titulo, texto)

def datos(pares, titulo='Cataris de un vistazo'):
    """Lista de definición con datos concretos. dl/dt/dd se extrae bien."""
    dl = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in pares)
    return ('<section class="alt"><div class="wrap narrow">'
            '<h2 class="center" style="margin-bottom:34px">%s</h2>'
            '<dl class="datos">%s</dl></div></section>') % (titulo, dl)

DATOS_BASE = [
 ('Qué es', 'Software de cata: concursos, escuelas de cata, catas privadas en bodegas y organismos, y '
            'paneles de cata de aceite.'),
 ('Versiones', 'Tres. Cataris (sencillo, lo montas tú), Cataris Pro (ficha a medida, mesas y tandas) y '
               'Cataris Pro Premium (el certamen completo, con equipamiento y presencia).'),
 ('Productos', 'Vino, aceite de oliva virgen extra (AOVE), espirituosos y cualquier producto con ficha '
               'sensorial.'),
 ('Fichas de cata', 'Preparadas las estructuras de 100 y de 20 puntos que usan los certámenes '
                    'internacionales y las de panel de aceite. Adaptables a las de cada organización.'),
 ('Tamaño', 'Desde 10 muestras y 5 catadores, gratis. Una cata de 20 o 30 muestras es un caso habitual.'),
 ('Precio', 'Cataris: desde 149 € por concurso, con catadores ilimitados, y licencias anuales desde 390 €. '
            'Cataris Pro y Pro Premium: presupuesto.'),
 ('Dispositivos', 'Móvil, tablet y ordenador. El catador abre un enlace; no instala nada ni crea cuenta.'),
 ('Sin conexión', 'Solo en Cataris Pro Premium, con servidor local en la sala. Las otras dos versiones '
                  'funcionan en la nube y necesitan internet.'),
 ('Presencial', 'Solo en Cataris Pro Premium, y en España y Portugal.'),
 ('Soporte', 'En español, por correo y WhatsApp. En directo, en horario peninsular.'),
 ('Dónde', 'Empresa en Sevilla, España. Datos alojados en la Unión Europea.'),
 ('Experiencia', 'Cuatro años en International Awards Virtus: más de 560 muestras, 35 catadores y 25 '
                 'tablets por edición, con tres ediciones celebradas en Lisboa.'),
]

# ───────────────────────── datos estructurados ─────────────────────────

def breadcrumb(items):
    """items: [(nombre, url), …] empezando por Inicio."""
    return {"@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":i+1,"name":n,
       "item":D+u} for i,(n,u) in enumerate(items)]}

def service(nombre, desc, url, tipo='Software de cata'):
    return {"@type":"Service","name":nombre,"serviceType":tipo,"description":desc,
            "url":D+url,"provider":{"@id":D+"/#org"},"areaServed":{"@type":"Country","name":"España"},
            "audience":{"@type":"Audience","audienceType":
              "Organizadores de concursos de cata, escuelas de cata, paneles de cata y productores"}}

def howto():
    pasos = [
     ('Dar de alta las muestras y las categorías',
      'Se cargan las muestras del concurso con su categoría y sus datos. Los códigos ciegos se generan solos.'),
     ('Invitar a los catadores',
      'Cada catador entra con un código QR o un enlace. No instala ninguna aplicación ni crea cuenta.'),
     ('Catar en tiempo real',
      'El jurado puntúa desde el móvil o la tablet con la ficha del reglamento, con la muestra a ciegas.'),
     ('Calcular las puntuaciones',
      'El sistema suma los criterios con sus ponderaciones y calcula la media de cada muestra.'),
     ('Clasificar y asignar medallas',
      'Se aplica el umbral de medalla de las bases del concurso y se obtiene la clasificación por categoría.'),
     ('Exportar los resultados',
      'Clasificaciones, actas y fichas individuales en PDF y en hoja de cálculo al cerrar la última tanda.'),
    ]
    return {"@type":"HowTo","name":"Cómo se organiza un concurso de cata con Cataris",
      "description":"Las seis etapas de un concurso de cata digitalizado, del alta de muestras a la exportación de resultados.",
      "totalTime":"PT2M","step":[
        {"@type":"HowToStep","position":i+1,"name":n,"text":t} for i,(n,t) in enumerate(pasos)]}

def org():
    return {"@type":"Organization","@id":D+"/#org","name":"Cataris","url":D+"/",
      "description":"Software español para concursos y paneles de cata de vino, aceite de oliva virgen extra y espirituosos.",
      "email":MAIL,"telephone":TELR,"areaServed":{"@type":"Country","name":"España"},
      "address":{"@type":"PostalAddress","addressLocality":"Sevilla","addressRegion":"Andalucía","addressCountry":"ES"},
      "knowsAbout":["Concursos de cata","Cata a ciegas","Análisis sensorial","Ficha de cata",
                    "Paneles de cata de aceite de oliva","Aceite de oliva virgen extra","Vino","Espirituosos"]}

def sw():
    return {"@type":"SoftwareApplication","@id":D+"/#software","name":"Cataris",
      "applicationCategory":"BusinessApplication","applicationSubCategory":"Software de análisis sensorial",
      "operatingSystem":"Navegador web (iOS, Android, Windows, macOS)","url":D+"/",
      "inLanguage":"es","publisher":{"@id":D+"/#org"},
      "description":"Cataris digitaliza la puntuación del jurado en concursos y paneles de cata: fichas "
                    "configurables, cata a ciegas por mesas y tandas, cálculo de puntuaciones, clasificación "
                    "con medallas y exportación de resultados. Funciona sin conexión con servidor local.",
      "featureList":["Ficha de cata configurable por reglamento","Cata a ciegas con códigos de muestra",
                     "Mesas, tandas y presidente de mesa","Cálculo automático de puntuaciones y medianas",
                     "Clasificación y medallas según las bases","Funcionamiento sin conexión a internet",
                     "Marca blanca","Exportación en PDF y hoja de cálculo"],
      "offers":{"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":"0","highPrice":"690",
                "offerCount":"5","url":D+"/precios/"}}

def web(url, titulo, desc, crumbs=None):
    w = {"@type":"WebPage","@id":D+url+"#page","url":D+url,"name":titulo,
         "description":desc,"inLanguage":"es-ES","isPartOf":{"@id":D+"/#web"},
         "about":{"@id":D+"/#software"},"publisher":{"@id":D+"/#org"}}
    if crumbs: w["breadcrumb"] = breadcrumb(crumbs)
    return w

def grafo(*bloques):
    return {"@context":"https://schema.org","@graph":[b for b in bloques if b]}

def interior(url, titulo, desc, crumb_nombre, crumb_padre, servicio_nombre, servicio_desc, faq):
    """Grafo completo de una página interior: migas, servicio, página y FAQ."""
    crumbs = [('Inicio', '/')]
    if crumb_padre: crumbs.append(crumb_padre)
    crumbs.append((crumb_nombre, url))
    return grafo(
      org(), sw(),
      web(url, titulo, desc, crumbs),
      service(servicio_nombre, servicio_desc, url),
      faq)


# ───────────────── bloques de solución ─────────────────

def tarjeta_solucion(s, destacada=False, n=1):
    """Una fila por solución: foto a un lado, panel oscuro al otro (alternando)."""
    import layout
    inc = ''.join('<li>%s</li>' % x for x in s['incluye'])
    no = ''
    if s.get('no_incluye'):
        no = '<p class="sr-no"><b>No incluye</b>%s</p>' % ' · '.join(s['no_incluye'])
    tag = '<span class="tag">Lo más vendido</span>' if destacada else ''
    nota = '<p class="sr-nota">%s</p>' % s['nota'] if s.get('nota') else ''
    cta_t, cta_u = s['cta']
    return ('<article class="solrow%s%s">'
            '<div class="sr-ph">%s<div class="sr-cap">%s<span class="sr-n">%02d</span>'
            '<div><p class="eyebrow">Para</p><p class="sr-para">%s</p></div></div></div>'
            '<div class="sr-pn"><p class="eyebrow">%s</p><h3>%s</h3>'
            '<p class="sr-res">%s</p>'
            '<p class="sr-pr">%s<small>%s</small></p>%s'
            '<hr class="sr-hr"><ul class="sr-li">%s</ul>%s'
            '<a class="btn btn-sq" href="%s">%s</a></div></article>'
            ) % (' feat' if destacada else '', ' rev' if n % 2 == 0 else '',
                 layout.foto(s['foto']), tag, n, s['para'],
                 s['eslogan'], s['nombre'], s['resumen'], s['precio'], s['precio_nota'], nota,
                 inc, no, cta_u, cta_t)

def bloque_soluciones(titulo='Tres soluciones, no una',
                      lead='El mismo motor de cata, con tres alcances distintos. Lo que lleva cada una está '
                           'escrito abajo, sin letra pequeña: si algo no aparece en tu columna, no lo tienes.',
                      destacar='cataris'):
    rows = ''.join(tarjeta_solucion(s, s['id'] == destacar, i + 1) for i, s in enumerate(SOLUCIONES))
    return ('<section id="soluciones" class="fijo sols-sec"><div class="wrap"><div class="center">'
      '<p class="eyebrow">Qué se compra</p><h2>%s</h2><p class="lead">%s</p></div></div>'
      '<div class="solrows">%s</div></section>') % (titulo, lead, rows)

def bloque_comun(dark=False):
    cards = ''.join('<div class="card">%s<h3>%s</h3><p>%s</p></div>' % (I[ic], t, d) for ic, t, d in COMUN)
    return ('<section class="center%s"><div class="wrap">'
      '<p class="eyebrow">La base</p><h2>Lo que hacen las tres</h2>'
      '<p class="lead">Esto está en cualquier versión de Cataris, incluida la más sencilla. '
      'Todo lo demás lleva apellido y verás de cuál es.</p>'
      '<div class="g3" style="margin-top:42px;text-align:left">%s</div></div></section>'
      ) % (' dark' if dark else '', cards)

def enqual(*nombres):
    """Etiqueta que dice a qué solución pertenece lo que viene debajo."""
    return '<span class="enqual">%s</span>' % ' · '.join(nombres)
