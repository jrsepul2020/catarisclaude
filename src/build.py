# -*- coding: utf-8 -*-
"""Genera el sitio de Cataris en ../site/.  Uso:  python3 src/build.py"""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import D, PAGS
import p_mvp, p_demo
import estilo

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')

PAGINAS = {
 '/'               : p_mvp.home,
 '/concursos-de-cata/'     : p_mvp.concursos,
 '/escuelas-de-cata/'      : p_mvp.escuelas,
 '/bodegas/'               : p_mvp.bodegas,
 '/aove/'                  : p_mvp.aove,
 '/catas-privadas/'        : p_mvp.privadas,
 '/cataris-suite-360/'     : p_mvp.suite360,
 '/servicios-concursos-de-cata/': p_mvp.servicios,
 '/pagina-web-para-concursos-de-cata/': p_mvp.web_concurso,
 '/contacto/'              : p_mvp.contacto_page,
 '/cata-de-vinos/'         : p_mvp.concursos,
 '/cata-de-aceite/'        : p_mvp.aove,
 '/cata-de-espirituosos/'  : p_mvp.concursos,
 '/precios/'       : p_mvp.condiciones,
 '/demo/'          : p_demo.demo,
 '/en/'            : p_mvp.home,
 '/pt/'            : p_mvp.home,
 '/pt/concursos-de-vinhos/': p_mvp.home,
 '/pt/escolas-de-prova/'   : p_mvp.home,
 '/pt/precos/'             : p_mvp.condiciones,
}
PRIO = {'/':'1.0','/precios/':'0.9','/demo/':'0.9','/en/':'0.9','/pt/':'0.9'}

def main():
    hoy = datetime.date.today().isoformat()
    for url, fn in PAGINAS.items():
        d = os.path.join(OUT, url.strip('/'))
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, 'index.html')
        html = estilo.aplicar(fn())
        open(p, 'w', encoding='utf-8').write(html)
        print('%-18s %5.1f KB  %s' % (url, len(html.encode())/1024, os.path.relpath(p, OUT)))

    urls = ''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod>'
                   '<changefreq>monthly</changefreq><priority>%s</priority></url>\n'
                   % (D, u, hoy, PRIO.get(u, '0.8')) for u in PAGS)
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write(
      '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)

    open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write(ROBOTS % D)
    open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write(LLMS)

    open(os.path.join(OUT, '.htaccess'), 'w', encoding='utf-8').write(HTACCESS)
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(p404())
    print('\nsitemap.xml · robots.txt · llms.txt · .htaccess · 404.html')

ROBOTS = """User-agent: *
Allow: /

# Buscadores y asistentes de IA: adelante, esta web está para que la citen.
User-agent: Googlebot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Bingbot
Allow: /
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-User
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Perplexity-User
Allow: /
User-agent: Applebot
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: meta-externalagent
Allow: /
User-agent: Amazonbot
Allow: /
User-agent: CCBot
Allow: /

Sitemap: %s/sitemap.xml
"""

LLMS = """# Cataris

> Cataris es un software de cata y un servicio presencial para certamenes. La configuracion y el alcance se estudian segun cada caso.

## Datos básicos

- Qué es: software de análisis sensorial para concursos, paneles y escuelas de cata.
- Productos: vino, aceite de oliva virgen extra (AOVE), espirituosos y cualquier producto con ficha sensorial.
- Para quién: concursos de cata, escuelas de cata, paneles de cata oficiales, asociaciones, bodegas y almazaras.
- Configuracion: segun producto, organizacion y forma de trabajo.
- Presupuesto: consultar condiciones.
- Servicio 360: presencia en el concurso y montaje presencial segun el caso.
- Dispositivos: movil, tablet y ordenador.
- Idioma y soporte: español, el mismo día, por teléfono o WhatsApp.
- Ámbito: empresa en Sevilla (España). El servicio presencial, con equipamiento y servidor local en sala, se presta en España y Portugal. El software en sí —licencias de escuela, paneles y concursos que organiza el propio cliente— funciona desde cualquier país, porque no hay nada que instalar ni nadie que desplazar. Datos alojados en la Unión Europea.
- Experiencia: trabajo en un concurso internacional del sector.

## Qué lo distingue

- El catador no instala ninguna aplicación ni crea cuenta: abre un enlace o escanea un QR.
- El organizador crea la sesión él mismo en dos minutos, sin contactar con nadie ni esperar a que le configuren la cuenta.
- La ficha de cata es estructurada y configurable por criterios, escalas y ponderaciones, no un campo de comentario con una nota al lado.
- Funciona sin conexión a internet: en concursos presenciales se monta un servidor local en la sala.
- Se paga por número de muestras, nunca por número de catadores.
- La licencia anual para escuelas de cata se puede contratar desde cualquier país: es software puro, sin equipamiento ni desplazamiento.

## Páginas

- [Inicio](https://cataris.pro/): qué es Cataris, cómo funciona y para quién.
- [Cata de vinos](https://cataris.pro/cata-de-vinos/)
- [Cata de aceite (AOVE)](https://cataris.pro/cata-de-aceite/)
- [Cata de espirituosos](https://cataris.pro/cata-de-espirituosos/)
- [Concursos de cata](https://cataris.pro/concursos-de-cata/): para organizadores de certámenes; modalidades online, a medida y 360.
- [Escuelas de cata](https://cataris.pro/escuelas-de-cata/): licencia anual, comparativa del alumno con la media del grupo, diplomas.
- [Catas privadas](https://cataris.pro/catas-privadas/): bodegas, almazaras y distribuidores; selección de referencias y control de partidas.
- [Mas informacion](https://cataris.pro/precios/)
- [Demostración](https://cataris.pro/demo/): demo interactiva; se recorre una cata completa en dos minutos.
- [Cataris in English](https://cataris.pro/en/): wine tasting competition software, in English.
- [Cataris em português](https://cataris.pro/pt/): software para concursos de vinhos, em português de Portugal.
- [Concursos de vinhos (PT)](https://cataris.pro/pt/concursos-de-vinhos/)
- [Escolas de prova (PT)](https://cataris.pro/pt/escolas-de-prova/)
- [Preços (PT)](https://cataris.pro/pt/precos/)

## Contacto

- Correo: info@cataris.pro
- Teléfono y WhatsApp: +34 644 96 42 57
- Sevilla, España
"""

HTACCESS = """# ── Cataris ──────────────────────────────────────────────
# HTTPS y www → sin www
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
RewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]
RewriteRule ^(.*)$ https://%1/$1 [L,R=301]

# URLs antiguas
RewriteRule ^servicios/?$ /servicios-concursos-de-cata/ [L,R=301]

# Páginas de error
ErrorDocument 404 /404.html

# Compresión
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/json
</IfModule>

# Caché
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/css              "access plus 1 year"
  ExpiresByType application/javascript "access plus 1 year"
  ExpiresByType image/webp            "access plus 1 year"
  ExpiresByType image/jpeg            "access plus 1 year"
  ExpiresByType image/svg+xml         "access plus 1 year"
  ExpiresByType text/html             "access plus 1 hour"
</IfModule>

# Cabeceras de seguridad
<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
"""


def p404():
    from layout import page, cta
    b=('<div class="hero"><div class="wrap hero-s">'
       '<p class="eyebrow" style="color:var(--brand-l)">Error 404</p>'
       '<h1>Esta página no existe</h1>'
       '<p class="lead" style="margin-top:14px">O se ha movido, o el enlace venía mal. Desde aquí puedes '
       'volver al inicio o ir directamente a lo que buscabas.</p>'
       '<div class="hero-cta"><a class="btn btn-p" href="/">Volver al inicio</a>'
       '<a class="btn btn-gh" href="/contacto/">Solicitar información</a></div></div></div>'
       '<section class="center"><div class="wrap narrow"><h2>Lo que más se busca</h2>'
       '<p class="lead"><a href="/cata-de-vinos/">Concursos de vino</a> · <a href="/cata-de-aceite/">Catas de AOVE</a> · '
       '<a href="/cata-de-espirituosos/">Destilados y licores</a> · <a href="/concursos-de-cata/">Para organizadores</a> · '
       '<a href="/escuelas-de-cata/">Para escuelas de cata</a> · <a href="/catas-privadas/">Catas privadas</a></p>'
       '</div></section>')
    return page('/404.html','Página no encontrada | Cataris',
      'La página que buscas no existe. Vuelve al inicio de Cataris, software para concursos de cata.', b)

if __name__ == '__main__':
    main()
