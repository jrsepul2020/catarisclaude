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
 ('Qué es', 'Software para organizar concursos y sesiones de cata a ciegas, en el navegador.'),
 ('Productos', 'Vino, aceite de oliva virgen extra (AOVE), espirituosos y cualquier producto con ficha sensorial.'),
 ('Para quién', 'Concursos de cata, escuelas de cata, paneles de cata oficiales, asociaciones, bodegas y almazaras.'),
 ('Tamaño mínimo', 'Desde 10 muestras y 5 catadores, gratis. Una cata de 20 o 30 muestras es un caso habitual.'),
 ('Precio', 'Desde 149 € por concurso, con catadores ilimitados. Licencias anuales desde 390 €.'),
 ('Dispositivos', 'Móvil, tablet y ordenador. El catador abre un enlace; no instala nada ni crea cuenta.'),
 ('Sin conexión', 'Sí. En concursos presenciales se monta un servidor local en la sala.'),
 ('Idioma y soporte', 'Español, el mismo día, por teléfono o WhatsApp.'),
 ('Dónde', 'España. Empresa en Sevilla. Datos alojados en la Unión Europea.'),
 ('Experiencia', 'Cuatro años en International Awards Virtus: más de 560 muestras, 35 catadores y 25 tablets por edición.'),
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
      "knowsAbout":["Concursos de cata","Cata a ciegas","Análisis sensorial","Ficha de cata OIV",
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
