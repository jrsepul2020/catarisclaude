# -*- coding: utf-8 -*-
from base import *

CAR=('<svg class="car" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2" '
     'aria-hidden="true"><path d="m2.5 4.5 3.5 3.5 3.5-3.5"/></svg>')
WGL=('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15'
 '-.2.3-.77.96-.94 1.16-.17.2-.35.22-.65.08-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61'
 '.14-.14.3-.35.45-.53.15-.18.2-.3.3-.5.1-.2.05-.38-.02-.53-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51l-.57-.01'
 'c-.2 0-.52.07-.8.38-.27.3-1.04 1.02-1.04 2.49s1.07 2.89 1.22 3.08c.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.69.63.71.22'
 ' 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/><path d="M12.04 2C6.58 2 2.13'
 ' 6.45 2.13 11.91c0 1.75.46 3.46 1.32 4.96L2 22l5.25-1.38c1.45.79 3.08 1.21 4.79 1.21h.01c5.46 0 9.91-4.45 9.91-9.91C21.96'
 ' 6.45 17.5 2 12.04 2zm0 18.15c-1.53 0-3.03-.41-4.34-1.19l-.31-.18-3.22.84.86-3.14-.2-.32a8.2 8.2 0 0 1-1.26-4.37c0-4.54'
 ' 3.7-8.23 8.24-8.23 2.2 0 4.27.86 5.82 2.42a8.17 8.17 0 0 1 2.41 5.82c0 4.54-3.69 8.23-8.2 8.23z"/></svg>')

def brand(h='/'):
    return ('<a class="brand" href="%s"><svg class="mk" viewBox="0 0 100 100" aria-hidden="true">%s</svg>'
            '<span><b>CATARIS</b><small>SOFTWARE DE CATA</small></span></a>') % (h, MARK)

def nav(cur):
    def mark(u): return ' aria-current="page"' if u==cur else ''
    ddsec=''.join('<a href="%s"><span class="dot" style="background:var(--%s)"></span>%s<span>%s</span></a>'
                  %(u,c,n,d) for n,c,ic,u,d in SECTORES)
    ddcas=''.join('<a href="%s">%s<span>%s</span></a>'%(u,n,d) for n,ic,u,d in CASOS)
    return ('<header><div class="wrap"><nav class="nav" id="nav" aria-label="Principal">%s'
      '<ul class="menu">'
      '<li><a href="/"%s>Inicio</a></li>'
      '<li><a href="/#soluciones">Soluciones</a></li>'
      '<li><button type="button" data-dd aria-expanded="false">Sectores%s</button><div class="dd">%s</div></li>'
      '<li><button type="button" data-dd aria-expanded="false">Casos de uso%s</button><div class="dd">%s</div></li>'
      '<li><a href="/demo/"%s>Probar la demo</a></li>'
      '<li><a href="/precios/"%s>Precios</a></li>'
      '<li><a href="/#virtus">Caso de éxito</a></li>'
      '<li><a href="/#contacto">Contacto</a></li>'
      '<li><a href="/en/" class="lang" lang="en">EN</a></li>'
      '<li><a href="/pt/" class="lang" lang="pt">PT</a></li>'
      '</ul>'
      '<a class="btn btn-p btn-sm" href="/#contacto">Solicita una demo &rarr;</a>'
      '<button class="burger" id="burger" type="button" aria-label="Abrir menú" aria-expanded="false">'
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
      '<path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
      '</nav></div></header>') % (brand(), mark('/'), CAR, ddsec, CAR, ddcas, mark('/demo/'), mark('/precios/'))

def contacto(titulo, lead, sel=None):
    sel = sel or ['Concurso puntual','Licencia anual para escuela o panel',
                  'Catas privadas en mi empresa','Servicio 360 con equipamiento','Todavía no lo sé']
    ops=''.join('<option>%s</option>'%o for o in sel)
    return ('<section id="contacto" class="dark"><div class="wrap cform">'
     '<div><p class="eyebrow">Hablemos de tu cata</p><h2>%s</h2><p class="lead">%s</p>'
     '<div class="cdir" style="margin-top:30px">'
     '<p><b>Correo</b><a href="mailto:%s">%s</a></p>'
     '<p><b>Teléfono</b><a href="tel:%s">%s</a></p>'
     '<p><b>WhatsApp</b><a href="https://wa.me/%s?text=%s" target="_blank" rel="noopener">Escríbenos por WhatsApp</a></p>'
     '</div></div>'
     '<form id="f"><p class="fhead">Llama al <a href="tel:%s">%s</a> y te informamos sin compromiso.</p>'
     '<p class="fsub">O rellena el formulario y te respondemos en 24 horas laborables.</p><div class="f2">'
     '<div><label for="n">Nombre</label><input id="n" name="nombre" autocomplete="name" required></div>'
     '<div><label for="o">Organización</label><input id="o" name="organizacion" autocomplete="organization"></div></div>'
     '<div class="f2">'
     '<div><label for="m">Muestras aproximadas</label><input id="m" name="muestras" type="number" min="1" placeholder="Ej. 150"></div>'
     '<div><label for="c">Catadores</label><input id="c" name="catadores" type="number" min="1" placeholder="Ej. 20"></div></div>'
     '<div class="f2">'
     '<div><label for="e">Correo</label><input id="e" name="correo" type="email" autocomplete="email" required></div>'
     '<div><label for="t">Teléfono</label><input id="t" name="telefono" type="tel" autocomplete="tel"></div></div>'
     '<label for="mo">Qué te interesa</label><select id="mo" name="interes">%s</select>'
     '<label for="d">Cuéntanos tu caso</label>'
     '<textarea id="d" name="mensaje" placeholder="Tipo de producto, fechas, sede, número de jornadas…"></textarea>'
     '<label class="consent"><input type="checkbox" id="ok" required> He leído y acepto la '
     '<a href="/privacidad.html" target="_blank">política de privacidad</a>.</label>'
     '<button class="btn btn-p" type="submit" style="width:100%%">Enviar solicitud &rarr;</button>'
     '<p id="fmsg" class="form-msg" hidden></p></form>'
     '</div></section>') % (titulo, lead, MAIL, MAIL, TELR, TEL, WA, WAM, TELR, TEL, ops)

def cta(t='¿Quieres ver Cataris en acción?', s='Te enseñamos cómo se adapta a tu cata, a tu escuela o a tu concurso.'):
    return ('<section class="wine center" style="padding:62px 0"><div class="wrap">'
      '<h2 style="margin-bottom:.3em">%s</h2><p class="lead center" style="margin-bottom:26px">%s</p>'
      '<a class="btn btn-w" href="/#contacto">Solicita una demo &rarr;</a></div></section>') % (t, s)

# ───────────────────────── fotos ─────────────────────────
# Mientras no haya fotografía real, cada hueco dice qué foto va ahí.
# Para poner la foto: pasar img='/img/loquesea.webp' y desaparece el aviso.

def foto(desc, img=None, cls='ph-foto'):
    if img:
        return '<div class="%s" style="background-image:url(\'%s\')" role="img" aria-label="%s"></div>' % (cls, img, desc)
    return ('<div class="%s is-ph" aria-hidden="true"><span class="ph-tag">%s<b>Foto</b>%s</span></div>'
            % (cls, I['camara'], desc))

def banda_foto(titulo, desc, img=None, eyebrow=''):
    """Banda a sangre con fotografía y titular encima, abajo a la izquierda."""
    eb = '<p class="eyebrow">%s</p>' % eyebrow if eyebrow else ''
    return ('<section class="foto">%s<div class="wrap"><div class="foto-tx">%s<p class="foto-h">%s</p>'
            '</div></div></section>') % (foto(desc, img, 'foto-bg'), eb, titulo)


# ───────────────────────── pie ─────────────────────────
# Un pie para los tres idiomas: cada enlace lleva el icono de lo que es.

def fl(href, ic, texto, ext=False):
    ico = WGL.replace('<svg ', '<svg class="wa-ic" ') if ic == 'wa' else I[ic]
    x = ' target="_blank" rel="noopener"' if ext else ''
    return '<li><a href="%s"%s>%s<span>%s</span></a></li>' % (href, x, ico, texto)

def footer_gen(marca, desc, frase, eyebrow, botones, cols, contacto_t, contactos, legal, wa_msg, wa_lbl):
    redes = ''.join('<a class="fcirc" href="%s"%s aria-label="%s">%s</a>' % (
        h, ' target="_blank" rel="noopener"' if h.startswith('http') else '', l,
        WGL if ic == 'wa' else I[ic]) for h, ic, l in [
        ('mailto:'+MAIL, 'mail', MAIL), ('tel:'+TELR, 'tel', TEL), ('https://wa.me/'+WA, 'wa', 'WhatsApp')])
    bt = ''.join('<a class="btn %s" href="%s">%s</a>' % b for b in botones)
    cs = ''.join('<div><p class="fh">%s</p><ul>%s</ul></div>' % (t, ''.join(fl(*x) for x in items))
                 for t, items in cols)
    ct = ''.join(fl(*x) for x in contactos)
    lg = ''.join('<a href="%s">%s</a>' % x for x in legal)
    return ('<footer><div class="wrap">'
     '<div class="ftop"><p class="fbig">%s</p><div class="fact"><p class="eyebrow">%s</p>'
     '<div class="fbtns">%s</div></div></div>'
     '<div class="fcols"><div class="fbrand">%s<p>%s</p><div class="fsoc">%s</div></div>'
     '%s<div><p class="fh">%s</p><ul class="fcont">%s</ul></div></div>'
     '<div class="fbot"><span>&copy; <span id="y">2026</span> Cataris</span><span class="flegal">%s</span></div>'
     '</div></footer>'
     '<a class="wa" href="https://wa.me/%s?text=%s" target="_blank" rel="noopener" aria-label="%s">%s</a>'
     ) % (frase, eyebrow, bt, marca, desc, redes, cs, contacto_t, ct, lg, WA, wa_msg, wa_lbl, WGL)

def footer():
    return footer_gen(
      brand(), 'Software profesional de cata para vino, AOVE y espirituosos. Probado en concursos internacionales.',
      '¿Montamos tu<br>próxima cata?', 'Empieza hoy',
      [('btn-p', '/#contacto', 'Solicita una demo &rarr;'), ('btn-gh', '/demo/', 'Probar la demo')],
      [('Sectores', [(u, ic, n) for n, c, ic, u, d in SECTORES]),
       ('Casos de uso', [(u, ic, n) for n, ic, u, d in CASOS]
                       + [('/demo/', 'play', 'Probar la demo'), ('/precios/', 'euro', 'Precios')])],
      'Contacto',
      [('mailto:'+MAIL, 'mail', MAIL), ('tel:'+TELR, 'tel', TEL),
       ('https://wa.me/'+WA, 'wa', 'WhatsApp', True), ('/#contacto', 'pin', 'Sevilla, España')],
      [('/aviso-legal.html', 'Aviso legal'), ('/privacidad.html', 'Privacidad'), ('/cookies.html', 'Cookies')],
      WAM, 'Escríbenos por WhatsApp')

def page(url, title, desc, body, jsonld=None, img='/img/og.jpg'):
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)) if jsonld else ''
    alt = hreflang(url)
    return ('<!DOCTYPE html>\n<html lang="es"><head>\n'
     '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
     '<title>%s</title>\n<meta name="description" content="%s">\n'
     '<link rel="canonical" href="%s%s">\n'
     '%s'
     '<link rel="icon" href="data:image/svg+xml;base64,%s">\n'
     '<meta name="theme-color" content="#14141A">\n'
     '<meta property="og:type" content="website"><meta property="og:url" content="%s%s">\n'
     '<meta property="og:site_name" content="Cataris"><meta property="og:locale" content="es_ES">\n'
     '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'
     '<meta property="og:image" content="%s%s">\n'
     '<meta name="twitter:card" content="summary_large_image">\n'
     '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
     '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
     '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">\n'
     '<link rel="stylesheet" href="/css/cataris.css">\n'
     '%s\n'
     '<!-- Analítica · pon tu ID de GA4 y quita los comentarios\n'
     '<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>\n'
     '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}\n'
     'gtag("js",new Date());gtag("config","G-XXXXXXXXXX");</script>\n-->\n'
     '</head><body>\n'
     '<a class="skip" href="#main">Saltar al contenido</a>\n'
     '%s\n<main id="main">\n%s\n</main>\n%s\n'
     '<script src="/js/cataris.js" defer></script>\n</body></html>\n'
     ) % (title, desc, D, url, alt, FAV, D, url, title, desc, D, img, ld, nav(url), body, footer())
