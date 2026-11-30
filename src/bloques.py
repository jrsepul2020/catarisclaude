# -*- coding: utf-8 -*-
"""Bloques de página con el estilo de servicios, compartidos por todas las páginas.
   Las fotos se piden por clave (IMG): así la ruta, el alt y la imagen OG van juntos."""
from layout import foto
from base import I

# clave: (fichero sin extensión, alt en español). Fotos de ambiente, decorativas:
# no muestran pantallas de la aplicación.
IMG = {
 'hero':         ('hero-home', 'Tres catadores valoran vinos blancos y tintos en una mesa; una de ellas anota en una tablet'),
 'concursos':    ('concursos', 'Jurado de un concurso de cata a ciegas con las botellas tapadas y las copas numeradas'),
 'escuelas':     ('escuelas', 'Alumnos de un curso de cata huelen sus copas mientras el profesor explica'),
 'bodegas':      ('bodegas', 'Enólogo cata un vino tinto junto a las barricas de la bodega'),
 'aove':         ('aove', 'Panel de cata de aceite de oliva virgen extra con copas azules en cabinas individuales'),
 'party':        ('party', 'Grupo de amigos en una cata participativa en una bodega, con copas y móviles en la mano'),
 'privada':      ('privada', 'Un sumiller sirve vino tinto en una cata privada para un grupo de invitados'),
 'espirituosos': ('espirituosos', 'Catador huele un destilado en copa de tulipa junto a una fila de espirituosos'),
 'app':          ('app-vinos', 'Mano con un móvil junto a una copa de vino tinto durante una cata'),
 'sala':         ('sala-certamen', 'Sala de un certamen de cata con jurados en mesas redondas, copas y tablets'),
 'muestras':     ('muestras', 'Recepción de muestras de un concurso: botellas numeradas sobre las mesas'),
 'ficha':        ('ficha-papel', 'Ficha de cata en papel con un bolígrafo junto a una copa de tinto y otra de blanco'),
 'copas':        ('copas', 'Filas de copas de vino blanco y tinto preparadas sobre un mantel blanco'),
 'web':          ('web-concurso', 'Portátil abierto en una sala de catas junto a dos copas de vino y una caja de botellas'),
 'recursos':     ('recursos', 'Copas de vino tinto, blanco, aceite y destilado junto a un cuaderno de notas de cata'),
 # Servicios para concursos
 'srv-web':      ('srv-inscripciones', 'Portátil con el formulario de inscripción de un concurso junto a muestras numeradas'),
 'srv-muestras': ('srv-muestras', 'Botellas de un concurso etiquetadas y ordenadas en la recepción de muestras'),
 'srv-crm':      ('srv-crm', 'Organizador revisando el listado de bodegas y contactos del concurso'),
 'srv-evento':   ('srv-foto-evento', 'Fotógrafo documentando al jurado durante una jornada de cata'),
 'srv-cartel':   ('srv-carteleria', 'Diplomas, etiquetas de medalla y carteles del concurso sobre una mesa'),
 'srv-result':   ('srv-resultados', 'Medallas de un concurso junto a un móvil con el palmarés publicado'),
 'srv-producto': ('srv-foto-producto', 'Botella de vino fotografiada en estudio para la web del certamen'),
 'srv-site':     ('srv-web', 'Portátil y móvil mostrando la web de un concurso de cata junto a dos copas'),
 'srv-sheets':   ('srv-sheets', 'Portátil con la hoja de registro de las muestras inscritas'),
 'web-catadores':('web-catadores', 'Catador del jurado con una copa durante un concurso'),
 'web-normas':   ('web-normas', 'Bases y reglamento impresos del concurso junto a una copa'),
 'web-explicar': ('web-explicar', 'Mostrador de un concurso con el programa y la información del certamen'),
}


def src(k):
    return '/img/%s.avif' % IMG[k][0]


def og(k):
    return '/img/og/%s.jpg' % IMG[k][0]


def ph(k, cls='ph-foto', eager=False, alt=None):
    return foto(alt or IMG[k][1], src(k), cls, eager)


def crumbs(items, home=('Inicio', '/')):
    out = ['<a href="%s">%s</a>' % (home[1], home[0])]
    for n, u in items:
        out.append('<a href="%s">%s</a>' % (u, n) if u else n)
    return '<p class="crumb">%s</p>' % ' &rsaquo; '.join(out)


def cab(migas, eyebrow, h1, lead, cta=('/contacto/', 'Solicitar información'), k=None, alt=None, home=('Inicio', '/')):
    """Cabecera oscura. Con k, foto a la derecha (se carga con prioridad)."""
    tx = ('%s<p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p>'
          '<div class="hero-cta"><a class="btn btn-p" href="%s">%s &rarr;</a></div>'
          % (crumbs(migas, home) if migas is not None else '', eyebrow, h1, lead, cta[0], cta[1]))
    if k:
        return ('<section class="fijo dark srv-hero"><div class="wrap wc-hero-g"><div>%s</div>'
                '<div class="wc-hero-ph">%s</div></div></section>' % (tx, ph(k, eager=True, alt=alt)))
    return '<section class="fijo dark srv-hero srv-hero-s"><div class="wrap">%s</div></section>' % tx


def intro(eyebrow, h2, parrafos, sid=''):
    return ('<section class="fijo srv-intro"%s><div class="wrap srv-intro-g">'
            '<div><p class="eyebrow">%s</p><h2>%s</h2></div><div>%s</div></div></section>'
            % (' id="%s"' % sid if sid else '', eyebrow, h2, ''.join('<p class="lead">%s</p>' % p for p in parrafos)))


def destacado(eyebrow, h2, items, link=None):
    """items: [(negrita, texto)]"""
    lis = ''.join('<li><b>%s</b> %s</li>' % it for it in items)
    a = '<a class="srv-go" href="%s">%s &rarr;</a>' % link if link else ''
    return ('<section class="fijo srv-indep-sec"><div class="wrap"><div class="srv-indep">'
            '<div class="srv-indep-h"><p class="eyebrow">%s</p><h2>%s</h2>%s</div>'
            '<ul>%s</ul></div></div></section>' % (eyebrow, h2, a, lis))


def fcard(ic, titulo, texto, link=None, k=None, cid=None, alt=None):
    """Tarjeta. Con k lleva foto arriba; sin k, solo icono."""
    a = '<a class="srv-go" href="%s">%s &rarr;</a>' % link if link else ''
    idx = ' id="%s"' % cid if cid else ''
    if k:
        return ('<article class="srv-card"%s><div class="srv-ph">%s<div class="srv-ic">%s</div></div>'
                '<div class="srv-bd"><h3>%s</h3><p>%s</p>%s</div></article>'
                % (idx, ph(k, alt=alt), I[ic], titulo, texto, a))
    return ('<article class="srv-card sin-foto"%s><div class="srv-bd"><div class="srv-ic">%s</div>'
            '<h3>%s</h3><p>%s</p>%s</div></article>' % (idx, I[ic], titulo, texto, a))


def lista(eyebrow, h2, lead, cards, sid=''):
    return ('<section class="fijo srv-list"%s><div class="wrap">'
            '<div class="srv-list-h"><p class="eyebrow">%s</p><h2>%s</h2>%s</div>'
            '<div class="srv-grid">%s</div></div></section>'
            % (' id="%s"' % sid if sid else '', eyebrow, h2,
               '<p class="lead">%s</p>' % lead if lead else '', ''.join(cards)))


def pasos(eyebrow, h2, items, sid=''):
    return ('<section class="fijo dark srv-steps"%s><div class="wrap"><p class="eyebrow">%s</p><h2>%s</h2>'
            '<div class="pasos">%s</div></div></section>'
            % (' id="%s"' % sid if sid else '', eyebrow, h2,
               ''.join('<div class="paso"><div class="n">%d</div><h3>%s</h3><p>%s</p></div>'
                       % (i + 1, t, p) for i, (t, p) in enumerate(items))))


def banda(titulo, k, eyebrow='', alt=None):
    eb = '<p class="eyebrow">%s</p>' % eyebrow if eyebrow else ''
    return ('<section class="foto">%s<div class="wrap"><div class="foto-tx">%s<p class="foto-h">%s</p>'
            '</div></div></section>') % (ph(k, 'foto-bg', alt=alt), eb, titulo)


def faq(items, titulo, eyebrow='Preguntas frecuentes'):
    qs = ''.join('<details><summary>%s</summary><p>%s</p></details>' % qa for qa in items)
    return ('<section class="fijo faq-sec"><div class="wrap narrow"><p class="eyebrow">%s</p>'
            '<h2>%s</h2>%s</div></section>' % (eyebrow, titulo, qs))


def ld_faq(items):
    import re
    limpio = lambda s: re.sub(r'<[^>]+>', '', s)
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": limpio(a)}}
        for q, a in items]}


# Enlaces internos reutilizables: clave -> (url, etiqueta, título, texto)
ENL = {
 'art-concurso': ('/recursos/como-organizar-concurso-cata-vinos/', 'Guía',
                  'Cómo organizar un concurso de cata de vinos', 'Muestras, jurado, fichas, puntuaciones y resultados.'),
 'art-ficha':    ('/recursos/ficha-cata-vinos-criterios-puntuaciones/', 'Guía',
                  'Ficha de cata de vinos: criterios y puntuaciones', 'Fases, criterios, escalas y cómo digitalizarla.'),
 'art-party':    ('/recursos/como-organizar-cata-vinos-participativa/', 'Guía',
                  'Cómo organizar una cata de vinos participativa', 'Vinos, invitados, valoraciones y resultados.'),
 'art-aove':     ('/recursos/como-organizar-cata-aove/', 'Guía',
                  'Cómo organizar una cata de AOVE', 'Panel, atributos, defectos, muestras y registro.'),
 'recursos':     ('/recursos/', 'Recursos', 'Recursos sobre cata', 'Guías prácticas para organizar y evaluar catas.'),
 'concursos':    ('/concursos-de-cata/', 'Solución', 'Software para concursos de cata', 'Evaluación y puntuación digital del jurado.'),
 'escuelas':     ('/escuelas-de-cata/', 'Solución', 'Escuelas y cursos de cata', 'Notas de cata e histórico por alumno.'),
 'bodegas':      ('/bodegas/', 'Solución', 'Bodegas y productores', 'Registro de catas internas y partidas.'),
 'aove':         ('/software-cata-aove/', 'Solución', 'Software de cata de AOVE', 'Almazaras, paneles y concursos de aceite.'),
 'privadas':     ('/catas-privadas/', 'Solución', 'Catas privadas y Cataris Party', 'Catas dirigidas y eventos participativos.'),
 'app':          ('/app-para-cata-de-vinos/', 'Producto', 'App para cata de vinos', 'Puntúa y registra cada vino desde el móvil.'),
 'espirituosos': ('/software-cata-espirituosos/', 'Producto', 'Software de cata de espirituosos', 'Fichas por categoría de destilado.'),
 'suite':        ('/cataris-suite-360/', 'Producto', 'Cataris Suite 360', 'Sistema presencial para certámenes.'),
 'servicios':    ('/servicios-concursos-de-cata/', 'Servicios', 'Servicios para concursos de cata', 'Inscripciones, muestras, fotografía y web.'),
 'web':          ('/pagina-web-para-concursos-de-cata/', 'Servicios', 'Página web para concursos de cata', 'Inscripciones online y normas del certamen.'),
}


def relacionados(claves, titulo='Te puede interesar', eyebrow='Sigue leyendo'):
    """claves de ENL o tuplas (url, etiqueta, título, texto)"""
    items = [ENL[c] if isinstance(c, str) else c for c in claves]
    cs = ''.join('<a class="rel" href="%s"><span class="rel-tag">%s</span><b>%s</b><span>%s</span>'
                 '<i aria-hidden="true">&rarr;</i></a>' % it for it in items)
    return ('<section class="fijo rel-sec"><div class="wrap"><p class="eyebrow">%s</p><h2>%s</h2>'
            '<div class="rel-grid">%s</div></div></section>' % (eyebrow, titulo, cs))
