# -*- coding: utf-8 -*-
from layout import *
from p_home import bloque_proceso, bloque_faq, ld_faq
import geo

def hero_s(url, eyebrow, h1, lead, crumb='Sectores'):
    return ('<div class="hero"><div class="wrap hero-s">'
      '<p class="crumb"><a href="/">Inicio</a> &rsaquo; %s</p>'
      '<p class="eyebrow" style="color:var(--brand-l)">%s</p><h1>%s</h1>'
      '<p class="lead" style="margin-top:14px">%s</p>'
      '<div class="hero-cta"><a class="btn btn-p" href="/#contacto">Solicita una demo &rarr;</a>'
      '<a class="btn btn-gh" href="/precios/">Ver precios</a></div>'
      '</div></div>') % (crumb, eyebrow, h1, lead)

def tarjetas(items, dark=False, cols='g3'):
    c=''.join('<div class="card">%s<h3>%s</h3><p>%s</p></div>'%(I[ic],t,d) for ic,t,d in items)
    return '<div class="%s" style="margin-top:42px">%s</div>'%(cols,c)

def tabla(cols, rows, nota=None):
    th=''.join('<th>%s</th>'%c for c in cols)
    tb=''.join('<tr>%s</tr>'%''.join('<td data-l="%s">%s</td>'%(cols[i],v) for i,v in enumerate(r)) for r in rows)
    n=('<p class="center" style="margin-top:18px;font-size:.84rem;color:var(--muted)">%s</p>'%nota) if nota else ''
    return '<table class="tbl txt"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>%s'%(th,tb,n)

def banda_casos(titulo, lead, items):
    c=''.join('<a class="esc" href="%s">%s<h3>%s</h3><p>%s</p><span class="go">&rarr;</span></a>'
              %(u,I[ic],n,d) for n,ic,u,d in items)
    return ('<section class="wine"><div class="wrap"><div class="esc-grid">'
      '<div><p class="eyebrow">A quién le sirve</p><h2>%s</h2><p class="lead">%s</p></div>'
      '<div class="esc-cards">%s</div></div></div></section>')%(titulo,lead,c)

# ════════════════════════════════════════════════════════════ VINOS
def vinos():
    ficha=[('Vista','Limpidez · Color','10 puntos'),
           ('Olfato','Intensidad · Franqueza · Calidad','30 puntos'),
           ('Boca','Intensidad · Armonía · Persistencia · Calidad','40 puntos'),
           ('Juicio global','Impresión de conjunto','20 puntos')]
    faq=[('¿Qué software se usa para organizar un concurso de cata de vino?',
      'Cataris es un software para concursos de cata de vino. Carga la ficha de 100 puntos o la escala '
      'de 20 puntos, reparte las muestras en mesas y tandas, mantiene la cata a ciegas con códigos de '
      'muestra y calcula la clasificación por categoría y añada con las medallas que fijen las bases. El '
      'jurado puntúa desde el móvil o la tablet, sin instalar nada. Desde 149 € por concurso.'),
     ('¿Qué ficha de cata usa Cataris para el vino?',
      'La que diga el reglamento de tu concurso. De serie viene la estructura de 100 puntos que usan los certámenes internacionales, que '
      'es la que emplean la mayoría de certámenes, y la escala de 20 puntos. Si tus bases tienen criterios, '
      'pesos o descriptores propios, se configuran y listo.'),
     ('¿Puedo poner mis propios umbrales de medalla?',
      'Sí. Los umbrales de Gran Oro, Oro y Plata son un parámetro más: los fijas tú según tus bases. También '
      'puedes limitar el porcentaje de muestras premiadas si tu reglamento lo exige.'),
     ('¿Cómo se organizan las mesas y las tandas?',
      'Defines cuántas mesas hay, qué catadores van en cada una y qué muestras entran en cada tanda. El '
      'presidente de mesa abre y cierra las tandas, y ve en todo momento quién ha terminado y quién no.'),
     ('¿Cómo se garantiza la cata a ciegas?',
      'El catador solo ve el código de la muestra. Los códigos se generan automáticamente y las etiquetas salen '
      'en PDF listas para pegar en las botellas enfundadas. La correspondencia entre código y vino queda '
      'guardada y solo se revela al cerrar la sesión.'),
     ('¿Se puede catar por categorías y añadas?',
      'Sí. Cada muestra lleva su categoría, su añada y los datos que quieras registrar, y la clasificación final '
      'se calcula por categoría, no solo en global.')]
    defi = geo.definicion(
      '<b>Un concurso de cata de vino digitalizado con Cataris</b> funciona así: las muestras se dan de '
      'alta con su categoría y su añada, los códigos ciegos se generan solos, el jurado puntúa a ciegas '
      'desde el móvil o la tablet con la ficha de 100 puntos o la de 20, y al cerrar la última tanda '
      'sale la clasificación por categoría con las medallas que fijen las bases. Sirve igual para una cata '
      'de veinte muestras de una asociación que para un certamen internacional de varias jornadas.')
    body=(
     hero_s('/cata-de-vinos/','Vinos','Software para concursos de cata de vino',
       'Ficha de 100 o 20 puntos, cata a ciegas por mesas y tandas, clasificación por categorías y añadas, '
       'y medallas calculadas según tus bases. Tintos, blancos, rosados, espumosos y generosos.')
     + defi
     + banda_foto('Cada copa,<br>con su ficha y su nota',
        'Primer plano de una copa de vino tinto inclinada sobre mantel blanco, la mano del catador sujetándola por el tallo. Fondo oscuro desenfocado.')
     + '<section><div class="wrap center">'
       '<p class="eyebrow">Qué resuelve</p><h2>Del jurado al acta, sin hojas de cálculo</h2>'
       '<p class="lead">El concurso de vino tiene sus propias reglas, y casi todas se pierden cuando las notas '
       'acaban en papel. Cataris las mantiene de principio a fin.</p>'
       + tarjetas([
         ('uva','Categorías y añadas','Cada muestra con su categoría, su añada y su ficha. La clasificación se '
          'calcula por categoría, no solo en global.'),
         ('gente','Mesas con presidente','Mesas, tandas y presidente de mesa que abre, cierra, recata o anula '
          'una muestra sin cortar el ritmo del concurso.'),
         ('escudo','Cata a ciegas de verdad','El catador solo ve el código. La correspondencia con el vino se '
          'revela al cerrar la sesión, y queda registrada.'),
         ('medalla','Medallas según tus bases','Umbrales de Gran Oro, Oro y Plata configurables, con límite de '
          'porcentaje premiado si tu reglamento lo exige.'),
         ('reloj','Resultados el mismo día','El acta y la clasificación salen al cerrar la última tanda, no '
          'tres semanas después.'),
         ('desc','Exportación inmediata','Clasificaciones, actas y fichas individuales en PDF y en hoja de '
          'cálculo, listas para publicar.')])
       + '</div></section>'
     + '<section class="alt"><div class="wrap split"><div class="tx">'
       '<p class="eyebrow">La ficha</p><h2>La ficha, criterio a criterio</h2>'
       '<p class="lead">La estructura clásica de 100 puntos viene cargada de serie: cuatro bloques, once '
       'criterios y sus ponderaciones. El catador la recorre de arriba abajo en una sola pantalla y ve su '
       'puntuación total mientras puntúa.</p>'
       '<ul class="chk"><li>Escala de 100 puntos o de 20 puntos</li>'
       '<li>Criterios, pesos y descriptores editables</li>'
       '<li>Comentario libre por muestra, si tus bases lo piden</li>'
       '<li>Aviso si queda algún criterio sin puntuar</li></ul></div>'
       '<img src="/img/ficha-detalle.webp" width="1000" height="1017" loading="lazy" '
       'alt="Rejilla de puntuación de la ficha de cata de vino con los bloques de vista, olfato, boca y '
       'valoración global"></div></section>'
     + ('<section><div class="wrap narrow center">'
        '<p class="eyebrow">Estructura</p><h2>Cómo reparte los 100 puntos</h2>'
        '<p class="lead">Es la distribución habitual en los certámenes internacionales. Si tu concurso usa otra, se cambia en '
        'la configuración.</p><div style="margin-top:38px;text-align:left">%s</div></div></section>'
        % tabla(['Bloque','Criterios','Peso'], ficha,
          'Los pesos y los umbrales de medalla son configurables por concurso.'))
     + banda_casos('Quién organiza concursos de vino',
        'Desde el certamen internacional con jurado extranjero hasta la cata de una asociación con treinta '
        'muestras. El sistema es el mismo; cambia la configuración.', CASOS)
     + bloque_proceso()
     + bloque_faq(faq, 'Preguntas sobre concursos de vino')
     + cta('¿Organizas un concurso de vino?','Cuéntanos cuántas muestras y catadores esperas y te decimos qué '
           'configuración te encaja.')
     + contacto('Tu concurso de vino, digitalizado',
       'Dinos cuántas muestras, cuántos catadores y en qué fechas. Te proponemos la configuración y, si quieres, '
       'te enseñamos el sistema funcionando en quince minutos.',
       ['Concurso de vino puntual','Concurso oficialmente reconocido','Escuela o panel de cata',
        'Catas privadas en bodega','Servicio 360 con equipamiento']))
    return page('/cata-de-vinos/','Software para concursos de cata de vino | Cataris',
      'Software para concursos de vino: ficha de 100 o 20 puntos, cata a ciegas por mesas y tandas, '
      'clasificación por categorías y añadas y medallas según tus bases. Desde 149 € por concurso.',
      body, geo.interior('/cata-de-vinos/',
        'Software para concursos de cata de vino',
        'Ficha adaptable, cata a ciegas por mesas y tandas y medallas según tus bases.',
        'Cata de vinos', None,
        'Software para concursos de cata de vino',
        'Digitalización de concursos de cata de vino: ficha de 100 o 20 puntos, cata a ciegas por '
        'mesas y tandas, clasificación por categorías y añadas y medallas según las bases.',
        ld_faq(faq)))

# ════════════════════════════════════════════════════════════ AOVE
def aove():
    atrib=[('Frutado','Positivo','Conjunto de sensaciones que recuerdan al fruto sano y fresco'),
           ('Amargo','Positivo','Sabor característico del aceite de aceituna verde o en envero'),
           ('Picante','Positivo','Sensación táctil de picor, propia de los aceites de campaña temprana'),
           ('Atrojado / borras','Defecto','Flavor característico de aceitunas apiladas o de fondos de depósito'),
           ('Moho / humedad','Defecto','Aceitunas con hongos y levaduras por varios días de almacenamiento'),
           ('Avinado / avinagrado','Defecto','Recuerda al vino o al vinagre, por fermentación de la aceituna'),
           ('Metálico','Defecto','Contacto prolongado con superficies metálicas durante el proceso'),
           ('Rancio','Defecto','Aceite oxidado por el paso del tiempo, la luz o el calor')]
    faq=[('¿Qué software usan los paneles de cata de aceite de oliva?',
      'Cataris es un software para paneles y concursos de cata de aceite de oliva virgen extra. Recoge los '
      'atributos positivos (frutado, amargo y picante) y los defectos reconocidos, en la escala que '
      'use el panel, calcula la mediana del defecto y la del frutado, propone la categoría y muestra al '
      'jefe de panel el grado de acuerdo entre catadores. Licencia anual desde 390 € para paneles que '
      'catan todo el año.'),
     ('¿Sirve para un panel de cata oficial?',
      'Sí. El panel trabaja con los atributos y defectos de su protocolo, cada catador puntúa sin ver al '
      'resto, y el sistema calcula las medianas y la clasificación. El jefe de panel ve el grado de acuerdo '
      'entre catadores antes de dar la sesión por buena.'),
     ('¿Calcula la mediana del defecto y la del frutado?',
      'Sí, y con ellas propone la categoría que corresponde. La decisión final siempre es del jefe de panel: '
      'el sistema calcula y deja constancia, no firma.'),
     ('Nuestro panel cata todo el año, ¿cómo se paga?',
      'Con licencia anual, que es lo que tiene sentido cuando no hay un único evento. Sesiones ilimitadas, la '
      'ficha configurada una sola vez y el histórico de todas las muestras en un sitio.'),
     ('¿Se pueden organizar concursos de AOVE por categorías?',
      'Sí: por intensidad del frutado, por variedad, por zona o por el criterio que fijen tus bases. Cada '
      'categoría tiene su clasificación y sus premios.'),
     ('¿Y la trazabilidad de cada sesión?',
      'Cada puntuación queda guardada con su catador, su muestra y su hora. Puedes exportar la hoja de perfil '
      'de cada catador y la de la sesión completa.')]
    defi = geo.definicion(
      '<b>Una sesión de cata de aceite de oliva virgen extra con Cataris</b> sigue el protocolo del panel: cada '
      'catador puntúa el frutado, el amargo y el picante y marca los defectos en su propia pantalla, sin '
      'ver lo que puntúan los demás. El sistema calcula la mediana del defecto y la del frutado, propone '
      'la categoría que corresponde y deja la decisión final al jefe de panel. Sirve tanto para el panel '
      'oficial que evalúa cada semana como para un concurso de AOVE con categorías por frutado o variedad.')
    body=(
     hero_s('/cata-de-aceite/','AOVE','Software para catas y concursos de aceite de oliva virgen extra',
       'Atributos positivos y defectos, cálculo de medianas, clasificación por '
       'categorías y panel de cata que trabaja todo el año, no una vez al año.')
     + defi
     + banda_foto('El panel cata<br>toda la campaña',
        'Copa azul de cata de aceite tapada con vidrio de reloj, junto a una cabina de panel. Luz blanca y limpia, plano corto.')
     + '<section><div class="wrap center">'
       '<p class="eyebrow">Qué resuelve</p><h2>El panel cata; el sistema cuenta</h2>'
       '<p class="lead">Un panel de aceite no evalúa igual que un jurado de vino: trabaja con medianas, con '
       'defectos y con repetibilidad. Cataris está montado para eso, no adaptado a eso.</p>'
       + tarjetas([
         ('oliva','Atributos y defectos','Frutado, amargo y picante, y los defectos reconocidos, en la '
          'escala que use tu panel.'),
         ('calc','Medianas automáticas','El sistema calcula la mediana del defecto y la del frutado y propone '
          'la categoría. Decide el jefe de panel.'),
         ('grafico','Acuerdo entre catadores','El jefe de panel ve de un vistazo si hay un catador que se '
          'desvía del resto antes de cerrar la sesión.'),
         ('reloj','Sesiones todo el año','Pensado para el panel que cata cada semana, con histórico de '
          'muestras y licencia anual en vez de pago por evento.'),
         ('trofeo','Concursos de AOVE','Categorías por intensidad de frutado, por variedad o por zona, con '
          'su clasificación y sus premios.'),
         ('doc','Hojas de perfil','Exportación de la hoja de cada catador y de la sesión completa, en PDF y '
          'en hoja de cálculo.')])
       + '</div></section>'
     + ('<section class="alt"><div class="wrap narrow center">'
        '<p class="eyebrow">La ficha</p><h2>Los atributos que puntúa tu panel</h2>'
        '<p class="lead">La ficha viene con los atributos y defectos habituales. Si tu panel añade descriptores '
        'propios, se configuran sin tocar nada más.</p>'
        '<div style="margin-top:38px;text-align:left">%s</div></div></section>'
        % tabla(['Atributo','Tipo','Descripción'], atrib,
          'La escala y los descriptores se configuran según el protocolo de cada panel.'))
     + '<section><div class="wrap split rev"><div class="tx">'
       '<p class="eyebrow">Para el jefe de panel</p><h2>Ves la sesión entera antes de firmarla</h2>'
       '<p class="lead">Quién ha puntuado, quién va por la mitad y quién se está yendo del rango del resto. '
       'Si hay que repetir una muestra, se repite en el momento, no al día siguiente.</p>'
       '<ul class="chk"><li>Estado de cada catador en tiempo real</li>'
       '<li>Medianas y categoría propuesta al cerrar</li>'
       '<li>Repetición de muestra sin perder lo ya puntuado</li>'
       '<li>Histórico de sesiones y de muestras del panel</li></ul></div>'
       '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
       'alt="Panel de control con el estado de cada catador y el progreso de la sesión de cata de aceite">'
       '</div></section>'
     + banda_casos('Quién cata aceite',
        'Paneles oficiales, almazaras que controlan su producción, escuelas que forman catadores y concursos '
        'de AOVE. Todos con la misma herramienta, configurada distinto.', CASOS)
     + bloque_proceso()
     + bloque_faq(faq, 'Preguntas sobre catas de aceite')
     + cta('¿Tienes un panel de cata de aceite?','Te enseñamos cómo quedaría tu protocolo dentro del sistema.')
     + contacto('Tu panel de aceite, sin papel',
       'Cuéntanos cuántos catadores sois y con qué frecuencia catáis. Si es durante todo el año, lo normal es '
       'que te salga mejor una licencia anual que pagar sesión a sesión.',
       ['Panel de cata que evalúa todo el año','Concurso de AOVE','Almazara o envasador',
        'Escuela de cata de aceite','Todavía no lo sé']))
    return page('/cata-de-aceite/','Software para catas y concursos de aceite de oliva (AOVE) | Cataris',
      'Software para paneles y concursos de aceite de oliva virgen extra: atributos y defectos según el método '
      'reconocidos, cálculo de medianas, acuerdo entre catadores y licencia anual para paneles.',
      body, geo.interior('/cata-de-aceite/',
        'Software para catas y concursos de aceite de oliva (AOVE)',
        'Atributos y defectos, medianas y licencia anual para paneles.',
        'Cata de aceite', None,
        'Software para paneles y concursos de cata de aceite de oliva',
        'Digitalización de paneles de cata y concursos de AOVE: atributos positivos y defectos según el '
        'protocolo del panel, cálculo de medianas y acuerdo entre catadores.',
        ld_faq(faq)))

# ═════════════════════════════════════════════════════ ESPIRITUOSOS
def espirituosos():
    faq=[('¿Qué software sirve para un concurso de destilados y licores?',
      'Cataris es un software para concursos de espirituosos. Permite una ficha distinta para cada '
      'categoría del certamen, respeta el orden de servicio en las tandas, mantiene la cata a ciegas con '
      'códigos de muestra y calcula una clasificación independiente por tipo y graduación, de forma que un '
      'licor de 20 grados no compita con un whisky de 43. Desde 149 € por concurso.'),
     ('¿Qué productos entran aquí?',
      'Destilados, licores y vinos generosos: brandy, ron, ginebra, vodka, whisky, orujos, anís, cremas, '
      'vermuts, y los generosos y de licor que muchos concursos cuelgan de esta categoría.'),
     ('¿La ficha es la misma que la del vino?',
      'No, y no debe serlo. Los descriptores, los pesos y la escala son distintos, igual que lo es el orden de '
      'servicio. Se configura una ficha propia para cada categoría del concurso.'),
     ('¿Se puede catar por graduación o por tipo?',
      'Sí. Cada muestra lleva su categoría, su tipo y su graduación, y la clasificación se calcula por '
      'categoría para que un licor de 20 grados no compita con un whisky de 43.'),
     ('¿Cuántas muestras aguanta una mesa?',
      'Eso lo decides tú en las bases. El sistema controla las tandas y avisa al presidente de mesa, pero el '
      'número de muestras por sesión es una decisión del concurso, no del software.')]
    defi = geo.definicion(
      '<b>Un concurso de espirituosos es, en la práctica, varios concursos a la vez.</b> Cataris permite '
      'cargar una ficha propia para cada categoría, con sus descriptores, sus pesos y su escala, preparar '
      'las tandas respetando el orden de servicio que fije el jurado y calcular una clasificación separada '
      'por tipo y graduación. Vale para destilados, licores y vinos generosos.')
    body=(
     hero_s('/cata-de-espirituosos/','Espirituosos','Software para concursos de destilados y licores',
       'Fichas propias para cada categoría, cata a ciegas por tandas y clasificación independiente por tipo y '
       'graduación. Destilados, licores y vinos generosos.')
     + defi
     + banda_foto('Destilados con<br>su escala propia',
        'Copa tulipa con destilado ámbar a contraluz, sobre barra de madera oscura. Fondo negro, luz lateral cálida.')
     + '<section><div class="wrap center">'
       '<p class="eyebrow">Qué resuelve</p><h2>Cada categoría, con su ficha</h2>'
       '<p class="lead">Un ron añejo y una ginebra no se puntúan igual, ni se sirven en el mismo orden. El '
       'concurso de espirituosos es, en realidad, varios concursos a la vez.</p>'
       + tarjetas([
         ('botella','Ficha por categoría','Descriptores, pesos y escala distintos para cada tipo de producto, '
          'dentro del mismo concurso.'),
         ('nariz','Orden de servicio','Las tandas se preparan respetando el orden que fije el jurado, de menor '
          'a mayor intensidad.'),
         ('tabla','Clasificación separada','Cada categoría tiene su ranking y sus premios. Nada de mezclar un '
          'licor de 20 grados con un whisky de 43.'),
         ('escudo','Cata a ciegas','Código de muestra y nada más. Las etiquetas salen en PDF para pegar en las '
          'botellas enfundadas.'),
         ('gente','Mesas y presidente','El presidente de mesa controla el ritmo, las recatas y las '
          'incidencias de su jurado.'),
         ('medalla','Medallas configurables','Umbrales por categoría, con límite de porcentaje premiado si tus '
          'bases lo exigen.')])
       + '</div></section>'
     + '<section class="alt"><div class="wrap split"><div class="tx">'
       '<p class="eyebrow">En la sala</p><h2>Todo el concurso desde la mesa de dirección</h2>'
       '<p class="lead">Qué mesa va adelantada, cuál se ha atascado y cuántas muestras quedan. Si una botella '
       'viene mal, se anula y se repone sin parar al resto del jurado.</p>'
       '<ul class="chk"><li>Progreso por mesa y por tanda, en directo</li>'
       '<li>Recata, aplazamiento o anulación de una muestra</li>'
       '<li>Servidor local si el recinto no tiene cobertura</li>'
       '<li>Clasificación y actas al cerrar la última tanda</li></ul></div>'
       '<img src="/img/movil.webp" width="1024" height="1536" loading="lazy" style="max-width:330px;margin:0 auto" '
       'alt="Tandas del concurso y panel de control en el móvil del organizador">'
       '</div></section>'
     + banda_casos('Quién cata destilados',
        'Certámenes de espirituosos, consejos reguladores, destilerías que controlan sus partidas y escuelas '
        'que forman catadores.', CASOS)
     + bloque_proceso()
     + bloque_faq(faq, 'Preguntas sobre concursos de espirituosos')
     + cta('¿Organizas un concurso de destilados?','Te enseñamos cómo quedarían tus categorías dentro del sistema.')
     + contacto('Tu concurso de espirituosos, bajo control',
       'Dinos cuántas categorías, cuántas muestras y cuántos catadores. Te proponemos cómo repartir las mesas '
       'y las tandas.',
       ['Concurso de espirituosos','Destilería o bodega','Escuela de cata','Servicio 360 con equipamiento',
        'Todavía no lo sé']))
    return page('/cata-de-espirituosos/','Software para concursos de destilados y licores | Cataris',
      'Software para concursos de espirituosos: ficha propia por categoría, cata a ciegas por tandas, '
      'clasificación independiente por tipo y graduación y medallas según tus bases.',
      body, geo.interior('/cata-de-espirituosos/',
        'Software para concursos de destilados y licores',
        'Ficha propia por categoría y clasificación independiente por tipo y graduación.',
        'Cata de espirituosos', None,
        'Software para concursos de cata de espirituosos',
        'Digitalización de concursos de destilados, licores y vinos generosos: ficha propia por categoría '
        'y clasificación independiente por tipo y graduación.',
        ld_faq(faq)))
