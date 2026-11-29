# Cataris · web comercial (cataris.pro)

Sitio estático multiidioma. **El HTML de `site/` está generado: no se edita a mano.**
Se edita `src/` y se ejecuta el generador.

```bash
python3 src/build.py        # genera site/ (14 páginas + sitemap, robots, llms.txt, .htaccess, 404)
python3 src/preview.py      # genera preview/ con rutas relativas, solo para abrir con file://
```

Sin dependencias: Python 3 de la biblioteca estándar. No hay npm, ni build, ni framework.

## Por qué HTML estático y no Astro/Next

Para posicionar son idénticos: los tres escupen el mismo HTML. Se eligió estático porque
son ~14 páginas, se sube por FTP y no hay nada que se rompa. Astro compensaría a partir de
unas 20 páginas o si se añade blog; convertirlo entonces no afecta al SEO.

## Estructura

```
src/
  base.py      constantes, paleta, iconos SVG, SECTORES, CASOS, PAGS, mapa ALT de hreflang
  layout.py    cabecera, menú, pie, formulario de contacto y page() en español
  geo.py       bloques de definición y ficha de datos + helpers de datos estructurados
  p_home.py    home ES   · también exporta bloques reutilizados por otras páginas
  p_sector.py  /cata-de-vinos/ /cata-de-aceite/ /cata-de-espirituosos/
  p_casos.py   /concursos-de-cata/ /escuelas-de-cata/ /catas-privadas/
  p_precios.py /precios/
  p_demo.py    /demo/ — envuelve demo.html (app autónoma) con cabeza SEO, noscript y CTA
  p_en.py      /en/ — una sola página en inglés, a propósito
  p_pt.py      /pt/ y sus tres páginas, en português de Portugal
  demo.html    prototipo interactivo autónomo. Se parchea, no se reescribe.
  estilo.py    pasada sobre el HTML montado: alterna secciones blanco/oscuro y pone
               el formulario sin etiquetas visibles (las deja ocultas para lectores)
  build.py     orquestador + sitemap, robots.txt, llms.txt, .htaccess, 404
  preview.py   copia con rutas relativas para ver en local
site/          salida. ESTO es lo que se sube al hosting.
preview/       copia local. NO se sube.
```

## Reglas que no hay que romper

- **Rutas absolutas** (`/css/cataris.css`, `/img/...`). Son correctas en el dominio.
  Si no se ven los estilos al abrir con doble clic, es `file://`, no un fallo: usar `preview.py`.
- **hreflang solo donde hay equivalencia real**, declarado en `base.ALT`. Las tres portadas
  entre sí, `/precios/`↔`/pt/precos/`, `/escuelas-de-cata/`↔`/pt/escolas-de-prova/`,
  `/concursos-de-cata/`↔`/pt/concursos-de-vinhos/`. Nada más.
- **Las FAQ visibles y las del schema salen de la misma lista** de Python. Si se tocan en un
  sitio y no en el otro, Google lo penaliza por contenido no visible.
- **Un H1 por página**, ya verificado. `/demo/` lleva varios en plantillas JS pero solo
  renderiza uno; su H1 real para rastreadores está en el `<noscript>`.
- **La demo se dibuja con JavaScript.** Sin el `<noscript>` un rastreador ve página vacía.
- Paleta en `site/css/cataris.css` (estilo de nimble-northstar-studio.lovable.app): granate vino
  `#8B173A`, vino profundo `#701030`, vino oscuro `#221012` (hero, secciones oscuras, pie), blanco.
  Fuentes: Outfit (texto, pesos 400–600) y Cinzel 600 (logotipo). El logo es SVG inline: `base.logo(descriptor)`, colores en `.lg` del CSS. Radio 12px en tarjetas, 8px en botones.
  Nada de crema, beige ni pastel. El CSS se edita a mano ahí (no lo genera build.py).
- **Blanco y oscuro alternan solos** (`estilo.alternar`). No hace falta poner `alt`/`dark`
  en cada sección: se recalculan. Para fijar el tono a mano, clase `fijo` (+`dark` si oscura).
  `.def` va siempre blanca, `.wine` y `.foto` cuentan como oscuras, `#contacto` siempre oscura.
- **Fotos pendientes**: `layout.foto()` y `layout.banda_foto()` pintan un hueco rayado que
  dice qué foto va. Para poner la real, pasar `img='/img/x.webp'` y el aviso desaparece.
  Las de las soluciones están en `SOLUCIONES[...]['foto']` (base.py).

## Decisiones de contenido ya tomadas

- El producto es **un solo software en tres niveles**: Cataris Basic (lo monta el cliente),
  Cataris Pro (ficha a medida, mesas y tandas, marca blanca) y Cataris Suite 360 (presencial, servidor local,
  tablets). Vino, AOVE y espirituosos son **configuración**, no productos distintos.
- Cliente ideal: concursos pequeños y humildes, escuelas de cata, paneles de AOVE,
  asociaciones. **No** el concurso gigante.
- El SEO no es el canal: "software de cata" tiene 0 búsquedas/mes en España. La web es
  activo de venta para contactos, tarjeta en concurso y enlace reenviado. Por eso hay
  trabajo fuerte de GEO (bloques de definición, ficha de datos, schemas, llms.txt).
- **Inglés: una sola página**, deliberadamente. No se puede atender un concurso en Bruselas,
  así que no se monta un embudo que genere esas llamadas. Sirve para que te conozcan.
- **Portugués: cuatro páginas y sí se ofrece presencial.** Virtus tuvo tres ediciones en
  Lisboa y Portugal es alcanzable.
- Los umbrales de medalla se presentan como **configurables**, nunca como estándar fijo.

## Pendiente

1. **Pago con tarjeta (Stripe).** Es el bloqueo real del producto internacional: hoy los
   botones de escuelas dicen "me interesa" en los tres idiomas, es decir, piden una
   conversación. Una escuela en Oporto o en Mendoza no va a llamar.
2. `FORM_ENDPOINT` vacío en `site/js/cataris.js` (línea ~30). Sin él, el formulario abre
   el correo del visitante en vez de enviar.
3. GA4: bloque comentado en el `<head>` de cada página (se genera en `layout.page`).
4. Datos fiscales: `[TITULAR]`, `[NIF]`, `[DOMICILIO FISCAL]` en las tres páginas legales.
5. Buzón `info@cataris.pro` y DNS/HTTPS del dominio.
6. `sameAs` del schema `Organization` vacío: faltan perfiles sociales.
7. La captura del hero muestra la interfaz en español también en `/en/` y `/pt/`.
   Por eso la ficha de datos promete soporte en varios idiomas, **no interfaz**.
   No cambiar ese texto sin confirmar que la app está traducida.
