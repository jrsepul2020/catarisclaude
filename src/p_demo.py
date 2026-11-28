# -*- coding: utf-8 -*-
"""La demo es una app autónoma: no la metemos en el layout del sitio,
   le ponemos cabeza (SEO) y pie (CTA) y la dejamos funcionar."""
import os
import json
from base import D, MARK, FAV, MAIL, TEL, TELR, WA, WAM
import geo

TITLE = 'Prueba Cataris · Demostración interactiva'
DESC  = ('Recorre una cata completa en dos minutos desde el móvil: crea la sesión, imprime las '
         'etiquetas, puntúa como catador y mira los resultados con sus medallas.')

HEAD = '''<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s/demo/">
<link rel="icon" href="data:image/svg+xml;base64,%s">
<meta property="og:type" content="website"><meta property="og:url" content="%s/demo/">
<meta property="og:site_name" content="Cataris"><meta property="og:locale" content="es_ES">
<meta property="og:title" content="%s"><meta property="og:description" content="%s">
<meta property="og:image" content="%s/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">''' % (
 TITLE, DESC, D, FAV, D, TITLE, DESC, D)

NOSCRIPT = '''<noscript><div class="nojs">
<h1>Demostración interactiva de Cataris</h1>
<p>Esta demostración recorre una cata completa en dos minutos: creas la sesión como organizador, se generan
los códigos ciegos de las muestras, cambias a catador y puntúas con la ficha, y al cerrar la última muestra
aparecen la clasificación y las medallas. Los demás catadores están simulados y no se guarda nada.</p>
<p>Necesita JavaScript activado. Si prefieres que te la enseñemos nosotros,
<a href="/#contacto">pídenos una demostración</a> o mira
<a href="/">qué es Cataris</a> y <a href="/precios/">cuánto cuesta</a>.</p>
</div></noscript>'''

CSS_EXTRA = '''
.nojs{max-width:460px;margin:0 auto;background:#fff;padding:28px 24px}
.nojs h1{font-size:1.4rem;letter-spacing:-.02em;margin:0 0 12px}
.nojs p{font-size:.92rem;color:var(--muted)}
.nojs a{color:var(--brand);font-weight:700}
/* ---- añadidos de la web ---- */
.app{min-height:auto}
.rolebar a.home{display:flex;align-items:center;gap:8px;text-decoration:none;margin-right:auto}
.intro{background:var(--ink);color:#fff;padding:18px 20px 22px;text-align:center}
.intro p{margin:0;font-size:.84rem;color:rgba(255,255,255,.72);line-height:1.5}
.intro b{color:#fff;display:block;font-size:.95rem;margin-bottom:5px;letter-spacing:-.01em}
.outro{max-width:460px;margin:0 auto;background:var(--ink);color:#fff;padding:34px 24px 30px;text-align:center}
.outro h2{margin:0 0 8px;font-size:1.25rem;font-weight:800;letter-spacing:-.02em;line-height:1.2}
.outro p{margin:0 0 20px;font-size:.88rem;color:rgba(255,255,255,.72)}
.outro .bb{display:flex;flex-direction:column;gap:10px}
.outro a.b1,.outro a.b2{display:block;padding:13px 20px;border-radius:10px;text-decoration:none;
  font-weight:700;font-size:.88rem}
.outro a.b1{background:var(--brand);color:#fff}
.outro a.b2{border:1.6px solid rgba(255,255,255,.4);color:#fff}
.outro .dir{margin:22px 0 0;font-size:.8rem;color:rgba(255,255,255,.55);line-height:1.9}
.outro .dir a{color:var(--brand2);font-weight:700;text-decoration:none}
.outro .leg{margin:20px 0 0;font-size:.72rem;color:rgba(255,255,255,.35)}
.outro .leg a{color:rgba(255,255,255,.5);text-decoration:none}
'''

INTRO = '''<div class="intro">
  <b>Esto es una demostración</b>
  <p>Recorre una cata entera en dos minutos. Primero creas la sesión como organizador;
  luego cambias a catador y puntúas. Los otros catadores están simulados.</p>
</div>'''

OUTRO = '''<div class="outro">
  <h2>¿Encaja con tu cata?</h2>
  <p>Cuéntanos cuántas muestras y catadores esperas y te decimos qué configuración necesitas.</p>
  <div class="bb">
    <a class="b1" href="/#contacto">Pedir presupuesto</a>
    <a class="b2" href="/precios/">Ver precios</a>
  </div>
  <p class="dir">
    <a href="mailto:%s">%s</a><br>
    <a href="tel:%s">%s</a> &middot;
    <a href="https://wa.me/%s?text=%s" target="_blank" rel="noopener">WhatsApp</a>
  </p>
  <p class="leg"><a href="/">cataris.pro</a> &middot; <a href="/aviso-legal.html">Aviso legal</a>
  &middot; <a href="/privacidad.html">Privacidad</a></p>
</div>''' % (MAIL, MAIL, TELR, TEL, WA, WAM)

def demo():
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo.html'),
             encoding='utf-8').read()
    # 1 · cabeza
    old = '<title>Cataris · Demostración</title>\n<meta name="theme-color" content="#14141A">'
    assert old in s, 'cabecera de la demo cambiada'
    s = s.replace(old, '<meta name="theme-color" content="#14141A">\n' + HEAD, 1)
    # 2 · estilos extra
    s = s.replace('</style>', CSS_EXTRA + '</style>', 1)
    # 3 · logo clicable + intro
    old = ('<div class="rolebar">\n  <svg class="mk" viewBox="0 0 100 100" id="mk"></svg>\n'
           '  <b>CATARIS</b>')
    assert old in s, 'barra de rol cambiada'
    s = s.replace(old, '<div class="rolebar">\n  <a class="home" href="/" aria-label="Ir a cataris.pro">'
                       '<svg class="mk" viewBox="0 0 100 100" id="mk"></svg><b>CATARIS</b></a>', 1)
    # 4 · contenido para quien no ejecuta JavaScript
    s = s.replace('<div id="screen"></div>', '<div id="screen"></div>\n' + NOSCRIPT, 1)
    # 5 · pie
    s = s.replace('</div>\n\n<script>', '</div>\n' + OUTRO + '\n\n<script>', 1)
    # 6 · datos estructurados
    ld = geo.grafo(
      geo.org(), geo.sw(),
      geo.web('/demo/', TITLE, DESC, [('Inicio','/'), ('Demostración','/demo/')]))
    s = s.replace('</head>',
      '<script type="application/ld+json">%s</script>\n</head>'
      % json.dumps(ld, ensure_ascii=False), 1)
    return s
