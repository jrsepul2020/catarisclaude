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

# ───────────────────────── textos por idioma ─────────────────────────
L = {
 'es': {
  'logo': 'CATA PROFESIONAL', 'home': '/', 'cta': ('/contacto/', 'Solicitar información'),
  'burger': 'Abrir menú', 'skip': 'Saltar al contenido', 'locale': 'es_ES',
  'langs': [('/en/', 'en', 'English', '🇬🇧'), ('/pt/', 'pt', 'Português', '🇵🇹')],
  'f_eyebrow': 'Hablemos de tu cata', 'f_head': 'Llama al %s y te informamos sin compromiso.',
  'f_sub': 'O rellena el formulario y te respondemos lo antes posible.',
  'f_mail': 'Correo', 'f_tel': 'Teléfono', 'f_wa': 'Escríbenos por WhatsApp',
  'f_nombre': 'Nombre', 'f_email': 'Email', 'f_org': 'Organización o empresa (opcional)',
  'f_tipo': 'Tipo de cata', 'f_part': 'Participantes aproximados', 'f_desc': 'Descripción del proyecto',
  'f_desc_ph': 'Qué quieres catar, cuándo y qué necesitas',
  'f_tipos': ['Concurso de cata', 'Escuela o curso de cata', 'Bodega o productor', 'Cata de AOVE o panel',
              'Cata privada o evento (Cataris Party)', 'Espirituosos', 'Otro'],
  'f_ok': 'He leído y acepto la <a href="/privacidad.html" target="_blank">política de privacidad</a>.',
  'f_send': 'Enviar solicitud',
  'ft_desc': 'Software profesional de cata. Soluciones adaptadas a cada tipo de cata, en móvil, tablet y ordenador.',
  'ft_big': '¿Qué tipo de cata<br>quieres organizar?', 'ft_eb': 'Cuéntanoslo',
  'ft_contact': 'Contacto', 'ft_city': 'Sevilla, España',
  'legal': [('/aviso-legal.html', 'Aviso legal'), ('/privacidad.html', 'Privacidad'), ('/cookies.html', 'Cookies')],
  'wa_msg': WAM,
 },
 'en': {
  'logo': 'PROFESSIONAL TASTING', 'home': '/en/', 'cta': ('#contacto', 'Get in touch'),
  'burger': 'Open menu', 'skip': 'Skip to content', 'locale': 'en_GB',
  'langs': [('/', 'es', 'Español', '🇪🇸'), ('/pt/', 'pt', 'Português', '🇵🇹')],
  'f_eyebrow': 'Tell us about your tasting', 'f_head': 'Call %s (Spain, CET) or write to us.',
  'f_sub': 'Fill in the form and we will get back to you as soon as possible.',
  'f_mail': 'Email', 'f_tel': 'Phone', 'f_wa': 'Message us on WhatsApp',
  'f_nombre': 'Name', 'f_email': 'Email', 'f_org': 'Organisation or company (optional)',
  'f_tipo': 'Type of tasting', 'f_part': 'Approximate participants', 'f_desc': 'Project description',
  'f_desc_ph': 'What you want to taste, when and what you need',
  'f_tipos': ['Tasting competition', 'Tasting school or course', 'Winery or producer', 'Olive oil tasting or panel',
              'Private tasting or event', 'Spirits', 'Other'],
  'f_ok': 'I have read and accept the <a href="/privacidad.html" target="_blank">privacy policy</a> (in Spanish).',
  'f_send': 'Send request',
  'ft_desc': 'Professional tasting software, from Seville, Spain. Works on phone, tablet and computer.',
  'ft_big': 'What kind of tasting<br>are you planning?', 'ft_eb': 'Tell us',
  'ft_contact': 'Contact', 'ft_city': 'Seville, Spain',
  'legal': [('/aviso-legal.html', 'Legal notice'), ('/privacidad.html', 'Privacy'), ('/cookies.html', 'Cookies')],
  'wa_msg': 'Hello%2C%20I%27m%20interested%20in%20Cataris.',
 },
 'pt': {
  'logo': 'PROVA PROFISSIONAL', 'home': '/pt/', 'cta': ('#contacto', 'Pedir informação'),
  'burger': 'Abrir menu', 'skip': 'Saltar para o conteúdo', 'locale': 'pt_PT',
  'langs': [('/', 'es', 'Español', '🇪🇸'), ('/en/', 'en', 'English', '🇬🇧')],
  'f_eyebrow': 'Fale-nos da sua prova', 'f_head': 'Ligue para o %s (Espanha) ou escreva-nos.',
  'f_sub': 'Preencha o formulário e respondemos o mais depressa possível.',
  'f_mail': 'Email', 'f_tel': 'Telefone', 'f_wa': 'Escreva-nos pelo WhatsApp',
  'f_nombre': 'Nome', 'f_email': 'Email', 'f_org': 'Organização ou empresa (opcional)',
  'f_tipo': 'Tipo de prova', 'f_part': 'Participantes aproximados', 'f_desc': 'Descrição do projeto',
  'f_desc_ph': 'O que quer provar, quando e o que precisa',
  'f_tipos': ['Concurso de vinhos ou de prova', 'Escola ou curso de prova', 'Adega ou produtor',
              'Prova de azeite ou painel', 'Prova privada ou evento', 'Bebidas espirituosas', 'Outro'],
  'f_ok': 'Li e aceito a <a href="/privacidad.html" target="_blank">política de privacidade</a> (em espanhol).',
  'f_send': 'Enviar pedido',
  'ft_desc': 'Software profissional de prova. Funciona no telemóvel, no tablet e no computador.',
  'ft_big': 'Que prova<br>quer organizar?', 'ft_eb': 'Fale connosco',
  'ft_contact': 'Contacto', 'ft_city': 'Sevilha, Espanha',
  'legal': [('/aviso-legal.html', 'Aviso legal'), ('/privacidad.html', 'Privacidade'), ('/cookies.html', 'Cookies')],
  'wa_msg': 'Ol%C3%A1%2C%20tenho%20interesse%20no%20Cataris.',
 },
}

# Menú de cada idioma: (texto, url) o (texto, [(nombre, url, desc)]) para desplegable.
MENU = {
 'es': [('Concursos de cata', '/concursos-de-cata/'),
        ('Soluciones', [(n, u, d) for n, ic, u, d in SOLUC + PRODUCTOS]),
        ('Servicios', '/servicios-concursos-de-cata/'),
        ('Recursos', '/recursos/'),
        ('Contacto', '/contacto/')],
 'en': [('Solutions', '#soluciones'), ('How it works', '#como-funciona'), ('Contact', '#contacto')],
 'pt': [('Início', '/pt/'), ('Concursos de vinhos', '/pt/concursos-de-vinhos/'),
        ('Escolas de prova', '/pt/escolas-de-prova/'), ('Condições', '/pt/precos/'), ('Contacto', '#contacto')],
}

FOOT = {
 'es': [('Soluciones', [(u, ic, n) for n, ic, u, d in SOLUC]),
        ('Más', [(u, ic, n) for n, ic, u, d in PRODUCTOS]
                + [('/servicios-concursos-de-cata/', 'llave', 'Servicios para concursos'),
                   ('/recursos/', 'doc', 'Recursos'), ('/precios/', 'euro', 'Información y condiciones')])],
 'en': [('Cataris', [('#soluciones', 'copa', 'Solutions'), ('#como-funciona', 'movil', 'How it works'),
                     ('/', 'globo', 'Spanish website')])],
 'pt': [('Cataris', [('/pt/concursos-de-vinhos/', 'trofeo', 'Concursos de vinhos'),
                     ('/pt/escolas-de-prova/', 'birrete', 'Escolas de prova'),
                     ('/pt/precos/', 'euro', 'Condições'), ('/', 'globo', 'Site em espanhol')])],
}


def brand(lang='es'):
    return '<a class="brand" href="%s">%s</a>' % (L[lang]['home'], logo(L[lang]['logo']))


def nav(cur, lang='es'):
    t = L[lang]
    items = ''
    for txt, dest in MENU[lang]:
        if isinstance(dest, list):
            dd = ''.join('<a href="%s"%s>%s<span>%s</span></a>'
                         % (u, ' aria-current="page"' if u == cur else '', n, d) for n, u, d in dest)
            items += ('<li><button type="button" data-dd aria-expanded="false">%s%s</button>'
                      '<div class="dd">%s</div></li>' % (txt, CAR, dd))
        else:
            act = cur == dest or (dest == '/recursos/' and cur.startswith('/recursos/'))
            items += '<li><a href="%s"%s>%s</a></li>' % (dest, ' aria-current="page"' if act else '', txt)
    items += ''.join('<li><a href="%s" class="lang" lang="%s" hreflang="%s" aria-label="%s">%s</a></li>'
                     % (u, l, l, n, f) for u, l, n, f in t['langs'])
    return ('<header><div class="wrap"><nav class="nav" id="nav" aria-label="Principal">%s'
            '<ul class="menu">%s</ul>'
            '<a class="btn btn-p btn-sm" href="%s">%s &rarr;</a>'
            '<button class="burger" id="burger" type="button" aria-label="%s" aria-expanded="false">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
            '<path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            '</nav></div></header>') % (brand(lang), items, t['cta'][0], t['cta'][1], t['burger'])


def contacto(titulo, lead, lang='es'):
    t = L[lang]
    tipos = ''.join('<option>%s</option>' % x for x in t['f_tipos'])
    return ('<section id="contacto" class="fijo contact-sec"><div class="wrap cform">'
     '<div class="contact-copy"><p class="eyebrow">%s</p><h2>%s</h2><p class="lead">%s</p>'
     '<div class="cdir">'
     '<p><b>%s</b><a href="mailto:%s">%s</a></p>'
     '<p><b>%s</b><a href="tel:%s">%s</a></p>'
     '<p><b>WhatsApp</b><a href="https://wa.me/%s?text=%s" target="_blank" rel="noopener">%s</a></p>'
     '</div></div>'
     '<form id="f"><p class="fhead">%s</p><p class="fsub">%s</p><div class="f2">'
     '<div><label for="n">%s</label><input id="n" name="nombre" autocomplete="name" required></div>'
     '<div><label for="e">%s</label><input id="e" name="email" type="email" autocomplete="email" required></div></div>'
     '<label for="o">%s</label><input id="o" name="organizacion" autocomplete="organization">'
     '<div class="f2">'
     '<div><label for="mo">%s</label><select id="mo" name="tipo">%s</select></div>'
     '<div><label for="c">%s</label><input id="c" name="participantes" type="number" min="1" inputmode="numeric"></div></div>'
     '<label for="d">%s</label><textarea id="d" name="descripcion" placeholder="%s"></textarea>'
     '<label class="consent"><input type="checkbox" id="ok" required> %s</label>'
     '<button class="btn btn-p" type="submit" style="width:100%%">%s &rarr;</button>'
     '<p id="fmsg" class="form-msg" hidden></p></form>'
     '</div></section>') % (
        t['f_eyebrow'], titulo, lead, t['f_mail'], MAIL, MAIL, t['f_tel'], TELR, TEL, WA, t['wa_msg'], t['f_wa'],
        t['f_head'] % ('<a href="tel:%s">%s</a>' % (TELR, TEL)), t['f_sub'],
        t['f_nombre'], t['f_email'], t['f_org'], t['f_tipo'], tipos, t['f_part'],
        t['f_desc'], t['f_desc_ph'], t['f_ok'], t['f_send'])


# ───────────────────────── fotos ─────────────────────────
# Sin img, el hueco dice qué foto va ahí. Con img='/img/x.avif', la foto.

def foto(desc, img=None, cls='ph-foto', eager=False):
    if img:
        carga = 'fetchpriority="high"' if eager else 'loading="lazy"'
        return '<img class="%s" src="%s" alt="%s" %s decoding="async">' % (cls, img, desc, carga)
    return ('<div class="%s is-ph" aria-hidden="true"><span class="ph-tag">%s<b>Foto</b>%s</span></div>'
            % (cls, I['camara'], desc))


def banda_foto(titulo, desc, img=None, eyebrow=''):
    """Banda a sangre con fotografía y titular encima, abajo a la izquierda."""
    eb = '<p class="eyebrow">%s</p>' % eyebrow if eyebrow else ''
    return ('<section class="foto">%s<div class="wrap"><div class="foto-tx">%s<p class="foto-h">%s</p>'
            '</div></div></section>') % (foto(desc, img, 'foto-bg'), eb, titulo)


# ───────────────────────── pie ─────────────────────────

def fl(href, ic, texto, ext=False):
    ico = WGL.replace('<svg ', '<svg class="wa-ic" ') if ic == 'wa' else I[ic]
    x = ' target="_blank" rel="noopener"' if ext else ''
    return '<li><a href="%s"%s>%s<span>%s</span></a></li>' % (href, x, ico, texto)


def footer(lang='es'):
    t = L[lang]
    redes = ''.join('<a class="fcirc" href="%s"%s aria-label="%s">%s</a>' % (
        h, ' target="_blank" rel="noopener"' if h.startswith('http') else '', l,
        WGL if ic == 'wa' else I[ic]) for h, ic, l in [
        ('mailto:' + MAIL, 'mail', MAIL), ('tel:' + TELR, 'tel', TEL), ('https://wa.me/' + WA, 'wa', 'WhatsApp')])
    cs = ''.join('<div><p class="fh">%s</p><ul>%s</ul></div>' % (tt, ''.join(fl(*x) for x in items))
                 for tt, items in FOOT[lang])
    ct = ''.join(fl(*x) for x in [('mailto:' + MAIL, 'mail', MAIL), ('tel:' + TELR, 'tel', TEL),
                                  ('https://wa.me/' + WA, 'wa', 'WhatsApp', True),
                                  (t['cta'][0], 'pin', t['ft_city'])])
    lg = ''.join('<a href="%s">%s</a>' % x for x in t['legal'])
    return ('<footer><div class="wrap">'
     '<div class="ftop"><p class="fbig">%s</p><div class="fact"><p class="eyebrow">%s</p>'
     '<div class="fbtns"><a class="btn btn-p" href="%s">%s &rarr;</a></div></div></div>'
     '<div class="fcols"><div class="fbrand">%s<p>%s</p><div class="fsoc">%s</div></div>'
     '%s<div><p class="fh">%s</p><ul class="fcont">%s</ul></div></div>'
     '<div class="fbot"><span>&copy; <span id="y">2026</span> Cataris</span><span class="flegal">%s</span></div>'
     '</div></footer>'
     '<a class="wa" href="https://wa.me/%s?text=%s" target="_blank" rel="noopener" aria-label="%s">%s</a>'
     ) % (t['ft_big'], t['ft_eb'], t['cta'][0], t['cta'][1], brand(lang), t['ft_desc'], redes, cs,
          t['ft_contact'], ct, lg, WA, t['wa_msg'], t['f_wa'], WGL)


def page(url, title, desc, body, jsonld=None, img='/img/og.jpg', lang='es', robots=None, og_type='website'):
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)) if jsonld else ''
    alt = hreflang(url)
    rb = '<meta name="robots" content="%s">\n' % robots if robots else ''
    return ('<!DOCTYPE html>\n<html lang="%s"><head>\n'
     '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
     '<title>%s</title>\n<meta name="description" content="%s">\n%s'
     '<link rel="canonical" href="%s%s">\n'
     '%s'
     '<link rel="icon" href="data:image/svg+xml;base64,%s">\n'
     '<meta name="theme-color" content="#221012">\n'
     '<meta property="og:type" content="%s"><meta property="og:url" content="%s%s">\n'
     '<meta property="og:site_name" content="Cataris"><meta property="og:locale" content="%s">\n'
     '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'
     '<meta property="og:image" content="%s%s"><meta property="og:image:width" content="1200">'
     '<meta property="og:image:height" content="630">\n'
     '<meta name="twitter:card" content="summary_large_image">\n'
     '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
     '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
     '<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Cinzel:wght@600&display=swap" rel="stylesheet">\n'
     '<link rel="stylesheet" href="/css/cataris.css">\n'
     '%s\n'
     '<!-- Analítica · pon tu ID de GA4 y quita los comentarios\n'
     '<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>\n'
     '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}\n'
     'gtag("js",new Date());gtag("config","G-XXXXXXXXXX");</script>\n-->\n'
     '</head><body>\n'
     '<a class="skip" href="#main">%s</a>\n'
     '%s\n<main id="main">\n%s\n</main>\n%s\n'
     '<script src="/js/cataris.js" defer></script>\n</body></html>\n'
     ) % (lang, title, desc, rb, D, url, alt, FAV, og_type, D, url, L[lang]['locale'], title, desc, D, img, ld,
          L[lang]['skip'], nav(url, lang), body, footer(lang))
