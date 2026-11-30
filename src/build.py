# -*- coding: utf-8 -*-
"""Genera el sitio de Cataris en ../site/.  Uso:  python3 src/build.py"""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import D, PAGS, REDIRIGE
import p_mvp, p_demo, p_recursos, p_idiomas
import estilo

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')

PAGINAS = {
 '/': p_mvp.home,
 '/concursos-de-cata/': p_mvp.concursos,
 '/escuelas-de-cata/': p_mvp.escuelas,
 '/bodegas/': p_mvp.bodegas,
 '/software-cata-aove/': p_mvp.aove,
 '/catas-privadas/': p_mvp.privadas,
 '/app-para-cata-de-vinos/': p_mvp.app_vinos,
 '/software-cata-espirituosos/': p_mvp.espirituosos,
 '/cataris-suite-360/': p_mvp.suite360,
 '/servicios-concursos-de-cata/': p_mvp.servicios,
 '/pagina-web-para-concursos-de-cata/': p_mvp.web_concurso,
 '/recursos/': p_recursos.hub,
 **p_recursos.PAGINAS,
 '/contacto/': p_mvp.contacto_page,
 '/precios/': p_mvp.condiciones,
 '/demo/': p_demo.demo,
 '/en/': p_idiomas.en,
 '/pt/': p_idiomas.pt,
 '/pt/concursos-de-vinhos/': p_idiomas.pt_concursos,
 '/pt/escolas-de-prova/': p_idiomas.pt_escolas,
 '/pt/precos/': p_idiomas.pt_precos,
}
PRIO = {
 '/': '1.0',
 '/concursos-de-cata/': '0.9', '/escuelas-de-cata/': '0.9', '/bodegas/': '0.9',
 '/software-cata-aove/': '0.9', '/catas-privadas/': '0.9',
 '/app-para-cata-de-vinos/': '0.9', '/software-cata-espirituosos/': '0.9',
 '/servicios-concursos-de-cata/': '0.9', '/recursos/': '0.9',
 '/precios/': '0.8', '/contacto/': '0.8', '/demo/': '0.7',
 '/en/': '0.8', '/pt/': '0.8',
 '/pt/concursos-de-vinhos/': '0.7', '/pt/escolas-de-prova/': '0.7', '/pt/precos/': '0.6',
}


def _redir_html(destino):
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            '<title>Redirección</title>'
            '<link rel="canonical" href="%s%s">'
            '<meta http-equiv="refresh" content="0;url=%s">'
            '<script>location.replace(%r)</script></head>'
            '<body><p>Esta página se ha movido a <a href="%s">%s</a>.</p></body></html>\n'
            % (D, destino, destino, destino, destino, destino))


def main():
    hoy = datetime.date.today().isoformat()
    for url, fn in PAGINAS.items():
        d = os.path.join(OUT, url.strip('/')) if url != '/' else OUT
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, 'index.html')
        html = estilo.aplicar(fn())
        open(p, 'w', encoding='utf-8').write(html)
        print('%-42s %5.1f KB  %s' % (url, len(html.encode()) / 1024, os.path.relpath(p, OUT)))

    for old, new in REDIRIGE.items():
        d = os.path.join(OUT, old.strip('/'))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(_redir_html(new))
        print('%-42s  → %s' % (old, new))

    # Quitar carpetas antiguas que ya no deben indexarse como páginas propias
    for stale in ('aove',):
        # /aove/ ahora es redirect; no borrar. Otras carpetas huérfanas sí.
        pass

    urls = ''.join(
        '  <url><loc>%s%s</loc><lastmod>%s</lastmod>'
        '<changefreq>monthly</changefreq><priority>%s</priority></url>\n'
        % (D, u, hoy, PRIO.get(u, '0.7')) for u in PAGS)
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)

    open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write(ROBOTS % D)
    open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write(LLMS)
    open(os.path.join(OUT, '.htaccess'), 'w', encoding='utf-8').write(HTACCESS)
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(p404())
    print('\nsitemap.xml · robots.txt · llms.txt · .htaccess · 404.html')
    print('%d páginas + %d redirecciones' % (len(PAGINAS), len(REDIRIGE)))


ROBOTS = """User-agent: *
Allow: /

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

> Cataris es un software profesional de cata: la solución digital para catar, puntuar, evaluar y clasificar productos. Soluciones adaptadas a cada tipo de cata, en móvil, tablet y ordenador.

## Datos básicos

- Qué es: aplicación de cata con ficha configurable, evaluación y puntuación digital, registro de notas de cata, histórico y perfil organoléptico.
- Productos: vino, aceite de oliva virgen extra (AOVE), espirituosos y otros productos catables.
- Para quién: concursos de cata, escuelas de cata, bodegas y productores, almazaras y paneles de AOVE, catas privadas y eventos participativos (Cataris Party).
- Dispositivos: móvil, tablet y ordenador (iPhone y Android).
- Configuración: según producto, organización y forma de trabajo. Cada proyecto se estudia por separado.
- Presupuesto: consultar condiciones. No publicamos tarifas cerradas.
- Suite 360: sistema presencial para certámenes de varias jornadas. Usado cuatro años en International Awards Virtus.
- Ámbito: empresa en Sevilla (España). Servicio presencial en España y Portugal. El software funciona desde cualquier país.
- Idioma de la interfaz: se confirma en cada proyecto. Soporte comercial en español; páginas mínimas en inglés y português de Portugal.

## Qué no afirmamos

- No todas las funciones están disponibles en todas las modalidades.
- No inventamos clientes, cifras, certificaciones ni integraciones.
- No hay precios fijos publicados.

## Páginas

- [Inicio](https://cataris.pro/): software profesional de cata y soluciones por tipo de cata.
- [Concursos de cata](https://cataris.pro/concursos-de-cata/)
- [Escuelas de cata](https://cataris.pro/escuelas-de-cata/)
- [Bodegas y productores](https://cataris.pro/bodegas/)
- [Software de cata de AOVE](https://cataris.pro/software-cata-aove/)
- [Catas privadas · Cataris Party](https://cataris.pro/catas-privadas/)
- [App para cata de vinos](https://cataris.pro/app-para-cata-de-vinos/)
- [Software de cata de espirituosos](https://cataris.pro/software-cata-espirituosos/)
- [Cataris Suite 360](https://cataris.pro/cataris-suite-360/)
- [Servicios para concursos](https://cataris.pro/servicios-concursos-de-cata/)
- [Página web para concursos](https://cataris.pro/pagina-web-para-concursos-de-cata/)
- [Recursos](https://cataris.pro/recursos/)
- [Cómo organizar un concurso de cata de vinos](https://cataris.pro/recursos/como-organizar-concurso-cata-vinos/)
- [Ficha de cata de vinos](https://cataris.pro/recursos/ficha-cata-vinos-criterios-puntuaciones/)
- [Cómo organizar una cata participativa](https://cataris.pro/recursos/como-organizar-cata-vinos-participativa/)
- [Cómo organizar una cata de AOVE](https://cataris.pro/recursos/como-organizar-cata-aove/)
- [Información y condiciones](https://cataris.pro/precios/)
- [Contacto](https://cataris.pro/contacto/)
- [Demo](https://cataris.pro/demo/)
- [English](https://cataris.pro/en/)
- [Português](https://cataris.pro/pt/)

## Contacto

- Correo: info@cataris.pro
- Teléfono y WhatsApp: +34 644 96 42 57
- Sevilla, España
"""

_REDIR_RULES = '\n'.join(
    'RewriteRule ^%s/?$ %s [L,R=301]' % (old.strip('/'), new)
    for old, new in REDIRIGE.items()
)

HTACCESS = """# ── Cataris ──────────────────────────────────────────────
RewriteEngine On
RewriteCond %%{HTTPS} off
RewriteRule ^(.*)$ https://%%{HTTP_HOST}%%{REQUEST_URI} [L,R=301]
RewriteCond %%{HTTP_HOST} ^www\\.(.+)$ [NC]
RewriteRule ^(.*)$ https://%%1/$1 [L,R=301]

# URLs antiguas
%s

ErrorDocument 404 /404.html

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/json
</IfModule>

<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/css              "access plus 1 year"
  ExpiresByType application/javascript "access plus 1 year"
  ExpiresByType image/webp            "access plus 1 year"
  ExpiresByType image/avif            "access plus 1 year"
  ExpiresByType image/jpeg            "access plus 1 year"
  ExpiresByType image/svg+xml         "access plus 1 year"
  ExpiresByType text/html             "access plus 1 hour"
</IfModule>

<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
""" % _REDIR_RULES


def p404():
    from layout import page
    b = ('<div class="hero"><div class="wrap hero-s">'
         '<p class="eyebrow" style="color:var(--brand-l)">Error 404</p>'
         '<h1>Esta página no existe</h1>'
         '<p class="lead" style="margin-top:14px">O se ha movido, o el enlace venía mal. Desde aquí puedes '
         'volver al inicio o ir directamente a lo que buscabas.</p>'
         '<div class="hero-cta"><a class="btn btn-p" href="/">Volver al inicio</a>'
         '<a class="btn btn-gh" href="/contacto/">Solicitar información</a></div></div></div>'
         '<section class="center"><div class="wrap narrow"><h2>Lo que más se busca</h2>'
         '<p class="lead"><a href="/concursos-de-cata/">Concursos de cata</a> · '
         '<a href="/app-para-cata-de-vinos/">App para cata de vinos</a> · '
         '<a href="/software-cata-aove/">Cata de AOVE</a> · '
         '<a href="/escuelas-de-cata/">Escuelas de cata</a> · '
         '<a href="/catas-privadas/">Catas privadas</a> · '
         '<a href="/recursos/">Recursos</a></p></div></section>')
    return page('/404.html', 'Página no encontrada | Cataris',
                'La página que buscas no existe. Vuelve al inicio de Cataris, software profesional de cata.', b)


if __name__ == '__main__':
    main()
