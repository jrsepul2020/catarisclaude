# -*- coding: utf-8 -*-
"""Bloques de la portada (ronda 2) en los tres idiomas.

portada(T) devuelve el hero, la franja de audiencias, la banda «ideal para»,
las tres versiones, el carrusel de fotos, la fila de experiencia y productos
y la banda de cierre. Cada idioma pasa su diccionario (T_ES, T_EN, T_PT).
"""
from base import I, logo
from layout import foto

_PROD_IC = ['copa', 'oliva', 'botella', 'cerveza', 'gota', 'queso']
_AUD_IC = ['birrete', 'bodega', 'trofeo', 'institucion', 'gente']
_TIER = [('t-basic feat', 'uva', 'Cataris Basic'),
         ('t-pro', 'estrella', 'Cataris Pro'),
         ('t-360', 'diamante', 'Cataris Suite 360')]

# Huecos del carrusel: pasar img='/img/x.webp' en foto() cuando haya archivo real.
_GAL_PH = [
 'Cata de vinos: catadores con tablet Cataris y copas en una mesa de concurso. Plano medio, luz natural.',
 'Panel de AOVE: catador evaluando aceite en vaso azul con el móvil. Fondo de almazara o sala de cata.',
 'Cata de espirituosos: copas de destilado y ficha en tablet sobre mantel oscuro. Detalle de manos.',
 'Escuela de cata: aula con alumnos puntuando desde el móvil. Ambiente luminoso, plano general.',
 'Concurso presencial: mesa de jurado con presidente revisando el panel en tablet. Sala de cata formal.',
 'Resultados en sala: pantalla o portátil con clasificación y medallas al cerrar la sesión.',
]


def portada(T):
    aud = ''.join('<li><a href="%s">%s<span>%s</span></a></li>' % (u, I[ic], t)
                  for ic, (t, u) in zip(_AUD_IC, T['aud']))

    tiers = ''.join(
      '<article class="tier %s">'
      '<div class="tier-h"><div class="tier-h-l">%s<h3>%s</h3></div>'
      '<p class="tier-price">%s</p></div>'
      '<div class="tier-b">'
      '<p class="tier-who">%s</p>'
      '<p class="tier-t">%s</p>'
      '<ul class="chk">%s</ul>'
      '<p class="tier-note">%s</p>'
      '</div>'
      '<a class="tier-f" href="%s">%s</a></article>'
      % (cls, I[ic], n, price, who, t, ''.join('<li>%s</li>' % x for x in xs), note,
         T['contacto'], pie)
      for (cls, ic, n), (who, t, xs, price, note, pie) in zip(_TIER, T['tiers']))

    slides = ''.join('<div class="gal-slide">%s</div>' % foto(d, cls='gal-ph')
                     for d in _GAL_PH)

    gal = ('<section class="fijo gal-sec" aria-label="%s">'
           '<div class="wrap"><p class="eyebrow">%s</p><h2>%s</h2>'
           '<p class="lead">%s</p></div>'
           '<div class="gal" tabindex="0"><div class="gal-track">%s</div></div>'
           '</section>') % (T['gal_lbl'], T['gal_eb'], T['gal_h'], T['gal_p'], slides)

    prods = ''.join('<li><%s><i>%s</i>%s</%s></li>'
      % (('a href="%s"' % u) if u else 'span', I[ic], n, 'a' if u else 'span')
      for ic, (n, u) in zip(_PROD_IC, T['prods']))

    hero = ('<div class="hero2"><div class="wrap"><div class="hero2-grid">'
      '<div class="hero2-copy"><p class="eyebrow">Cataris</p>'
      '<h1>%s</h1><p class="sub">%s</p>'
      '<div class="hero-cta"><a class="btn btn-p" href="/demo/">%s %s</a>'
      '<a class="btn btn-gh" href="%s">%s</a></div></div>'
      '<div class="hero2-visual"><div class="hero2-frame">'
      '<img class="hero2-img" src="/img/ficha.webp" width="1004" height="904" fetchpriority="high" '
      'alt="%s"></div></div></div></div></div>'
      '<section class="fijo aud-sec"><div class="wrap">'
      '<ul class="aud" aria-label="%s">%s</ul></div></section>'
      ) % (T['h1'], T['sub'], I['play'], T['ver'], T['contacto'], T['demo'],
           T['hero_alt'], T['aud_lbl'], aud)

    ideal = ('<section class="fijo ideal-sec"><div class="wrap"><div class="ideal">'
      '<div class="ideal-ic" aria-hidden="true">%s</div>'
      '<div class="ideal-tx"><h2>%s</h2><p>%s</p></div></div></div></section>'
      ) % (I['trofeo'], T['ideal_h'], T['ideal_p'])

    tiers = ('<section class="fijo tiers-sec" id="versiones"><div class="wrap">'
      '<h2 class="sr">%s</h2><div class="tiers">%s</div></div></section>') % (T['tiers_sr'], tiers)

    exp = ('<section class="fijo exp-sec" id="resumen"><div class="wrap"><div class="exp">'
      '<a class="exp-ph" href="%s" style="background-image:url(\'/img/hero.webp\')">'
      '<div><b>%s</b><span>%s</span></div></a>'
      '<div class="exp-copy">'
      '<p class="eyebrow">%s</p><h2>%s</h2>'
      '<p class="deftx">%s</p>'
      '<p class="prods-lead">%s</p>'
      '<ul class="prods-list" aria-label="%s">%s</ul>'
      '<ul class="chk">%s</ul>'
      '<a class="btn btn-p" href="%s">%s &rarr;</a>'
      '</div></div></div></section>'
      ) % (T['exp_link'], T['exp_h'], T['exp_p'], T['def_eb'], T['def_h'], T['def_tx'],
           T['prods_p'], T['prods_h'], prods,
           ''.join('<li>%s</li>' % x for x in T['ventajas']), T['contacto'], T['demo'])

    cierre = ('<section class="fijo dark cierre"><div class="wrap">%s<p>%s</p>'
      '<div class="dev" aria-hidden="true">%s%s%s</div></div></section>'
      ) % (logo(T['desc']), T['cierre'], I['tablet'], I['movil'], I['monitor'])

    return {'hero': hero, 'ideal': ideal, 'tiers': tiers, 'gal': gal, 'exp': exp, 'cierre': cierre}


T_ES = {
 'h1': 'Organiza tus catas y concursos de forma fácil, rápida y profesional',
 'sub': 'Aplicación de cata para vino, AOVE, espirituosos y muchos más tipos. '
        'Desde 10 hasta 700 muestras.',
 'aud_lbl': 'Para quién es',
 'aud': [('Escuelas<br>de cata', '/escuelas-de-cata/'), ('Bodegas y<br>organismos', '/catas-privadas/'),
         ('Concursos<br>pequeños', '/concursos-de-cata/'), ('Consejos<br>reguladores', '/concursos-de-cata/'),
         ('Entidades<br>organizadoras', '/concursos-de-cata/')],
 'ver': 'Ver cómo funciona', 'demo': 'Solicitar una demo', 'contacto': '#contacto',
 'hero_alt': 'Ficha de cata de Cataris en una tablet, con los criterios de vista, olfato, sabor y valoración '
             'global y la puntuación total',
 'ideal_h': 'Aplicación de cata preparada para catar desde 10 hasta 700 muestras '
            'de vino, AOVE, espirituosos y muchos más tipos',
 'ideal_p': 'Una aplicación de cata ágil para concursos, escuelas y catas privadas. Funciona en '
            'tablet, móvil y ordenador. Tú eliges el producto; nosotros te orientamos sobre la versión.',
 'tiers_sr': 'Las tres versiones de Cataris',
 'tiers': [
  ('Para escuelas, bodegas y concursos pequeños de vino, AOVE y espirituosos',
   'Fichas preparadas, sin personalización. Te explicamos el sistema y el pago contigo.',
   ['Solo vino, AOVE y espirituosos (sin ficha a medida)',
    'Máximo 100 muestras y 10 catadores por cata',
    'Organiza una cata en 15 minutos: simple y rápido',
    'Resultados al cerrar y descarga en CSV',
    'Prueba gratuita bajo solicitud'],
   'Desde 149 €',
   'Unos 5 € por muestra. Solicita más información o la prueba gratuita.',
   'Solicitar información &rarr;'),
  ('Para concursos con bases propias, mesas, tandas y presidente de mesa',
   'Ficha a medida, marca blanca y panel de dirección en tiempo real.',
   ['Ficha según tu reglamento (personalización)',
    'Mesas, tandas e incidencias',
    'Panel de dirección y marca blanca',
    'Trazabilidad de cada puntuación',
    'Cualquier producto con ficha sensorial'],
   'Desde 649 €',
   'Solicita más información para un presupuesto según tu concurso.',
   'Solicitar información &rarr;'),
  ('Para certámenes de gran formato, con equipos y presencia en sala',
   'El concurso completo: inscripciones, equipamiento y soporte presencial.',
   ['Todo lo de Pro, más inscripciones y web',
    'Equipamiento y servidor local si hace falta',
    'Soporte presencial en España y Portugal',
    'Informes, redes y fotografía del evento',
    'Análisis e informe por muestra'],
   'Desde 1.800 €',
   'Solicita más información. Presupuesto según jornadas y sede.',
   'Solicitar información &rarr;')],
 'gal_lbl': 'Cataris en uso', 'gal_eb': 'En la sala',
 'gal_h': 'Cataris en catas y concursos reales',
 'gal_p': 'Vino, AOVE, espirituosos y más. Fotos de sesiones y certámenes con la aplicación en marcha.',
 'exp_link': '#virtus', 'exp_h': '4 años organizando concursos de cata',
 'exp_p': 'Experiencia, tecnología y compromiso.',
 'def_eb': 'En resumen',
 'def_h': 'Software de cata para cualquier producto catable',
 'def_tx': '<b>Cataris es un software de cata</b> — una aplicación de cata (app de cata) para concursos, '
           'escuelas, catas privadas y paneles. El catador puntúa a ciegas desde <b>tablet, móvil u '
           'ordenador</b>; al cerrar la sesión están los resultados. Tres versiones: desde una cata '
           'guiada contigo hasta un certamen completo con nosotros en la sala.',
 'prods_h': 'Productos',
 'prods_p': 'Basic: vino, AOVE y espirituosos. Pro y Suite 360: también cerveza, agua, queso, café u otro '
            'producto con ficha sensorial. Misma app de cata; distinto alcance.',
 'prods': [('Vino', '/cata-de-vinos/'), ('AOVE', '/cata-de-aceite/'), ('Espirituosos', '/cata-de-espirituosos/'),
           ('Cerveza', ''), ('Agua', ''), ('Queso', '')],
 'ventajas': ['Fácil de usar', 'Resultados al instante', 'Soporte especializado'],
 'cierre': 'La tecnología al servicio de la cultura de la cata', 'desc': 'CATA PROFESIONAL',
}

T_EN = {
 'h1': 'Run your tastings and competitions the easy, fast and professional way',
 'sub': 'Tasting software for wine, olive oil, spirits and many more products. '
        'From 10 to 700 samples.',
 'aud_lbl': 'Who it is for',
 'aud': [('Wine<br>schools', '#schools'), ('Wineries and<br>institutions', '#what'),
         ('Small<br>competitions', '#how'), ('Regional<br>wine boards', '#how'),
         ('Organising<br>bodies', '#contact')],
 'ver': 'See how it works', 'demo': 'Request a demo', 'contacto': '#contact',
 'hero_alt': 'The Cataris tasting sheet on a tablet, showing appearance, nose, palate and overall judgement '
             'with the running total score',
 'ideal_h': 'Tasting software ready for 10 to 700 samples of wine, olive oil, spirits and many more types',
 'ideal_p': 'A fast setup for competitions, schools and private tastings. You choose the product; '
            'we help you pick the right edition.',
 'tiers_sr': 'The three editions of Cataris',
 'tiers': [
  ('For schools, wineries and small wine, olive-oil and spirits competitions',
   'Ready-made sheets, no customisation. We walk you through the system and payment.',
   ['Wine, olive oil and spirits only (no custom sheet)',
    'Up to 100 samples and 10 judges per tasting',
    'Set up a tasting in 15 minutes: simple and fast',
    'Results on close and CSV download',
    'Free trial on request'],
   'From 149 €',
   'About 5 € per sample. Request more information or a free trial.',
   'Request information &rarr;'),
  ('For competitions with their own rules, tables, flights and a head of table',
   'Custom sheet, white label and live direction panel.',
   ['Sheet matched to your rules (customisation)',
    'Tables, flights and incidents',
    'Direction panel and white label',
    'Full score traceability',
    'Any product with a sensory sheet'],
   'From 649 €',
   'Request more information for a quote tailored to your competition.',
   'Request information &rarr;'),
  ('For large competitions needing kit and on-site presence',
   'The full competition: entries, equipment and on-site support.',
   ['Everything in Pro, plus entries and website',
    'Equipment and a local server if needed',
    'On-site support in Spain and Portugal',
    'Reports, social media and photography',
    'Per-sample analysis for producers'],
   'From 1,800 €',
   'Request more information. Quote by days and venue.',
   'Request information &rarr;')],
 'gal_lbl': 'Cataris in use', 'gal_eb': 'In the room',
 'gal_h': 'Cataris at real tastings and competitions',
 'gal_p': 'Wine, olive oil, spirits and more. Photos of sessions with the app in action.',
 'exp_link': '#virtus', 'exp_h': '4 years running tasting competitions',
 'exp_p': 'Experience, technology and commitment.',
 'def_eb': 'In short',
 'def_h': 'Tasting software for any tastable product',
 'def_tx': '<b>Cataris is tasting software.</b> It is used in competitions, schools, private tastings and '
           'panels. Judges score blind from a phone or tablet; results are ready when the session closes. '
           'Three editions: from a guided tasting with us to a full competition on site.',
 'prods_h': 'Products',
 'prods_p': 'Basic: wine, olive oil and spirits. Pro and Suite 360: also beer, water, cheese, coffee or any '
            'other product with a sensory sheet.',
 'prods': [('Wine', ''), ('Olive oil', ''), ('Spirits', ''), ('Beer', ''), ('Water', ''), ('Cheese', '')],
 'ventajas': ['Easy to use', 'Instant results', 'Specialist support'],
 'cierre': 'Technology in service of tasting culture', 'desc': 'PROFESSIONAL TASTING',
}

T_PT = {
 'h1': 'Organize as suas provas e concursos de forma fácil, rápida e profissional',
 'sub': 'Aplicação de prova para vinho, azeite, espirituosos e muitos mais tipos. '
        'De 10 a 700 amostras.',
 'aud_lbl': 'Para quem é',
 'aud': [('Escolas<br>de prova', '/pt/escolas-de-prova/'), ('Adegas e<br>organismos', '#contacto'),
         ('Concursos<br>pequenos', '/pt/concursos-de-vinhos/'),
         ('Comissões<br>vitivinícolas', '/pt/concursos-de-vinhos/'),
         ('Entidades<br>organizadoras', '/pt/concursos-de-vinhos/')],
 'ver': 'Ver como funciona', 'demo': 'Pedir uma demonstração', 'contacto': '#contacto',
 'hero_alt': 'Ficha de prova do Cataris num tablet, com os critérios de vista, aroma, boca e apreciação global '
             'e a pontuação total',
 'ideal_h': 'Aplicação de prova preparada para catar de 10 a 700 amostras '
            'de vinho, azeite, espirituosos e muitos mais tipos',
 'ideal_p': 'Uma solução ágil para concursos, escolas e provas privadas. Escolhe o produto; '
            'nós orientamos sobre a versão certa.',
 'tiers_sr': 'As três versões do Cataris',
 'tiers': [
  ('Para escolas, adegas e concursos pequenos de vinho, azeite e espirituosos',
   'Fichas prontas, sem personalização. Explicamos o sistema e o pagamento consigo.',
   ['Só vinho, azeite e espirituosos (sem ficha à medida)',
    'Máximo 100 amostras e 10 provadores por prova',
    'Organize uma prova em 15 minutos: simples e rápida',
    'Resultados ao fechar e descarga em CSV',
    'Teste gratuito sob pedido'],
   'Desde 149 €',
   'Cerca de 5 € por amostra. Peça mais informação ou o teste gratuito.',
   'Pedir informação &rarr;'),
  ('Para concursos com regulamento próprio, mesas, séries e presidente de mesa',
   'Ficha à medida, marca branca e painel de direção em tempo real.',
   ['Ficha segundo o regulamento (personalização)',
    'Mesas, séries e incidências',
    'Painel de direção e marca branca',
    'Rastreio completo de cada pontuação',
    'Qualquer produto com ficha sensorial'],
   'Desde 649 €',
   'Peça mais informação para um orçamento à medida do seu concurso.',
   'Pedir informação &rarr;'),
  ('Para certames de grande formato, com equipamento e presença na sala',
   'O concurso completo: inscrições, equipamento e apoio presencial.',
   ['Tudo o do Pro, mais inscrições e site',
    'Equipamento e servidor local se for preciso',
    'Apoio presencial em Espanha e Portugal',
    'Relatórios, redes e fotografia',
    'Análise e relatório por amostra'],
   'Desde 1.800 €',
   'Peça mais informação. Orçamento conforme jornadas e sede.',
   'Pedir informação &rarr;')],
 'gal_lbl': 'Cataris em uso', 'gal_eb': 'Na sala',
 'gal_h': 'Cataris em provas e concursos reais',
 'gal_p': 'Vinho, azeite, espirituosos e mais. Fotos de sessões com a aplicação em marcha.',
 'exp_link': '#contacto', 'exp_h': '4 anos a organizar concursos de prova',
 'exp_p': 'Experiência, tecnologia e compromisso.',
 'def_eb': 'Em resumo',
 'def_h': 'Software de prova para qualquer produto que se prove',
 'def_tx': '<b>Cataris é um software de prova.</b> Usa-se em concursos, escolas, provas privadas e painéis. '
           'O provador pontua às cegas no telemóvel ou tablet; ao fechar a sessão estão os resultados. '
           'Três versões: desde uma prova guiada consigo até um certame completo connosco na sala.',
 'prods_h': 'Produtos',
 'prods_p': 'Basic: vinho, azeite e espirituosos. Pro e Suite 360: também cerveja, água, queijo, café ou '
            'outro produto com ficha sensorial.',
 'prods': [('Vinho', ''), ('Azeite', ''), ('Espirituosos', ''), ('Cerveja', ''), ('Água', ''), ('Queijo', '')],
 'ventajas': ['Fácil de usar', 'Resultados imediatos', 'Apoio especializado'],
 'cierre': 'A tecnologia ao serviço da cultura da prova', 'desc': 'PROVA PROFISSIONAL',
}
