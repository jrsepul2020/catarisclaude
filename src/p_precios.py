# -*- coding: utf-8 -*-
from layout import *
from p_sector import hero_s, tarjetas
from p_home import bloque_faq, ld_faq, tabla_precios
import geo

def precios():
    faq=[('¿Cuánto cuesta Cataris?',
      'Por concurso: hasta 25 muestras, 149 €; hasta 75 muestras, 349 €; hasta 200 muestras, 690 €. Por '
      'encima de 200 muestras, presupuesto. Hasta 10 muestras y 5 catadores es gratis. Los catadores nunca '
      'pagan y no hay límite de catadores en ningún plan. Licencias anuales con sesiones ilimitadas: '
      'Formador 390 € al año y Aula 690 € al año. El servicio 360, con equipamiento y presencia, va a '
      'presupuesto. Precios sin IVA, con factura.'),
     ('¿Los catadores pagan algo?',
      'Nunca. El cliente es quien organiza la cata. Los catadores entran por un enlace y puntúan; no crean '
      'cuenta ni pagan.'),
     ('¿Hay cuota mensual?',
      'No en los concursos: pagas ese concurso y ya está. Las licencias anuales sí son una cuota, pero al año, '
      'y con sesiones ilimitadas.'),
     ('¿Qué pasa si me paso de muestras?',
      'Subes al tramo siguiente y pagas la diferencia. No se bloquea el concurso a mitad de cata.'),
     ('¿Qué incluye el servicio 360?',
      'Nuestra presencia durante las jornadas, el equipamiento (tablets y red), un servidor local en sala para '
      'que no dependáis de la wifi del recinto y la configuración de la ficha a medida de vuestras bases. Se '
      'presupuesta según el número de jornadas y la sede.'),
     ('¿Emitís factura?',
      'Sí, con los datos fiscales de tu organización, válida para bodegas, consejos reguladores, asociaciones y '
      'administraciones públicas.'),
     ('¿Se puede probar antes de pagar?',
      'Sí. Hasta 10 muestras y 5 catadores es gratis, sin tarjeta y sin hablar con nadie. Es una cata real, no '
      'una demostración recortada.')]
    comp=[('Ficha de cata configurable','Sí','Sí','Sí'),
          ('Cata a ciegas con códigos','Sí','Sí','Sí'),
          ('Etiquetas de muestra en PDF','Sí','Sí','Sí'),
          ('Clasificación y medallas','Sí','Sí','Sí'),
          ('Exportación PDF y hoja de cálculo','Sí','Sí','Sí'),
          ('Mesas, tandas y presidente de mesa','—','Sí','Sí'),
          ('Ficha a medida de vuestro reglamento','—','Sí','Sí'),
          ('Marca blanca','—','Sí','Sí'),
          ('Módulo de inscripciones','—','Opcional','Sí'),
          ('Servidor local en sala','—','—','Sí'),
          ('Tablets y equipamiento','—','—','Sí'),
          ('Nuestra presencia durante las jornadas','—','—','Sí')]
    th=''.join('<th>%s</th>'%c for c in ['','Estándar','Pro','360'])
    tb=''.join('<tr><td data-l="Función">%s</td><td data-l="Estándar">%s</td><td data-l="Pro">%s</td>'
               '<td data-l="360">%s</td></tr>'%r for r in comp)
    defi = geo.definicion(
      '<b>Cataris se paga por muestras, no por catadores.</b> Un concurso puntual cuesta 149 € hasta 25 '
      'muestras, 349 € hasta 75 y 690 € hasta 200, siempre con catadores ilimitados y sin cuota mensual. '
      'Las catas de hasta 10 muestras y 5 catadores son gratuitas. Quien cata durante todo el año —una '
      'escuela, un panel oficial, una asociación— usa licencia anual con sesiones ilimitadas: 390 € la '
      'licencia Formador y 690 € la licencia Aula. El servicio 360, con equipamiento y presencia en sala, '
      'va a presupuesto. Todos los precios son sin IVA y se factura con los datos fiscales del cliente.')
    body=(
     hero_s('/precios/','Precios','Precios de Cataris',
       'Pagas por muestras, no por catadores. Sin cuotas mensuales en los concursos y con licencia anual para '
       'quien cata todo el año.','Precios')
     + defi
     + ('<section><div class="wrap"><div class="center">'
        '<p class="eyebrow">Por concurso</p><h2>Un concurso, un pago</h2>'
        '<p class="lead">Mete los catadores que hagan falta: lo que marca el precio es el número de muestras. '
        'Si el concurso no se repite, no pagas nada más.</p></div>'
        '<div style="margin-top:42px">%s</div>'
        '<p class="center" style="margin-top:20px;font-size:.86rem;color:var(--muted)">IVA no incluido. '
        'Factura con tus datos fiscales.</p></div></section>' % tabla_precios())
     + ('<section class="alt"><div class="wrap"><div class="center">'
        '<p class="eyebrow">Licencias anuales</p><h2>¿Organizas catas todo el año?</h2>'
        '<p class="lead">A partir de tres o cuatro sesiones al año sale mejor una licencia. Pensada para '
        'escuelas, paneles de cata y asociaciones.</p></div>'
        '<div class="g3" style="margin-top:44px">'
        '<div class="plan"><h3>Cataris Formador</h3><p class="who">Profesional individual</p>'
        '<p class="pr">390 €<small>al año</small></p><ul>'
        '<li>Sesiones ilimitadas</li><li>Hasta 30 muestras por sesión</li><li>Ficha configurable</li>'
        '<li>Comparativa con la media del grupo</li><li>Informes en PDF con tu nombre</li></ul>'
        '<a class="btn btn-o" href="/#contacto">Me interesa</a></div>'
        '<div class="plan feat"><span class="tag">Escuelas y paneles</span><h3>Cataris Aula</h3>'
        '<p class="who">Escuelas y asociaciones</p><p class="pr">690 €<small>al año</small></p><ul>'
        '<li>Todo lo de Formador</li><li>Varios profesores y aulas</li><li>Hasta 100 muestras por sesión</li>'
        '<li>Diplomas con vuestro logotipo</li><li>Vuestra marca en la experiencia</li>'
        '<li>Soporte en español, por correo y WhatsApp</li></ul>'
        '<a class="btn btn-p" href="/#contacto">Solicitar demostración</a></div>'
        '<div class="plan"><h3>A medida</h3><p class="who">Concursos y servicio 360</p>'
        '<p class="pr">Presupuesto<small>según alcance</small></p><ul>'
        '<li>Ficha a medida de vuestro reglamento</li><li>Mesas, tandas y presidentes</li>'
        '<li>Inscripciones y gestión de muestras</li><li>Equipamiento y soporte presencial</li>'
        '<li>Datos alojados en la Unión Europea</li></ul>'
        '<a class="btn btn-o" href="/#contacto">Hablemos</a></div>'
        '</div></div></section>')
     + ('<section><div class="wrap"><div class="center">'
        '<p class="eyebrow">Comparativa</p><h2>Qué lleva cada versión</h2>'
        '<p class="lead">Es el mismo software con distintas opciones activadas. No hay tres programas, hay '
        'tres configuraciones.</p></div>'
        '<div style="margin-top:42px"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
        '</div></div></section>' % (th, tb))
     + '<section class="dark"><div class="wrap center">'
       '<p class="eyebrow">Lo que siempre está incluido</p><h2>Sin letra pequeña</h2>'
       + tarjetas([
         ('gente','Catadores sin límite','En todos los planes de concurso. Nunca pagas por persona.'),
         ('globo','Datos en la Unión Europea','Alojamiento europeo y los datos de tus catadores bajo el RGPD.'),
         ('ok','Soporte en español','El mismo día, por teléfono o WhatsApp. No hay un formulario que contesta '
          'alguien dentro de tres días.'),
         ('desc','Tus datos son tuyos','Exportas todo cuando quieras, en PDF y en hoja de cálculo. También si '
          'decides dejar de usarlo.')], cols='g4')
       + '</div></section>'
     + bloque_faq(faq,'Preguntas sobre precios')
     + cta('¿No sabes qué plan te encaja?','Dinos cuántas muestras y con qué frecuencia catas, y te lo decimos.')
     + contacto('Te decimos qué te encaja',
       'No hace falta que lo decidas tú. Cuéntanos el tamaño de la cata y la frecuencia y te proponemos el '
       'plan, con su precio, sin compromiso.'))
    ld = geo.grafo(
      geo.org(), geo.sw(),
      geo.web('/precios/', 'Precios de Cataris', 'Precios por concurso y licencias anuales.',
              [('Inicio','/'), ('Precios','/precios/')]),
      {"@type":"Product","name":"Cataris","description":"Software para concursos y paneles de cata de vino, "
       "aceite de oliva virgen extra y espirituosos.","brand":{"@type":"Brand","name":"Cataris"},
       "url":D+"/precios/",
       "offers":[
        {"@type":"Offer","name":"Demostración · hasta 10 muestras","price":"0","priceCurrency":"EUR",
         "description":"Hasta 10 muestras y 5 catadores, gratis."},
        {"@type":"Offer","name":"Concurso pequeño · hasta 25 muestras","price":"149","priceCurrency":"EUR",
         "description":"Catadores ilimitados. Pago por concurso, sin cuota mensual."},
        {"@type":"Offer","name":"Concurso medio · hasta 75 muestras","price":"349","priceCurrency":"EUR",
         "description":"Catadores ilimitados. Pago por concurso, sin cuota mensual."},
        {"@type":"Offer","name":"Concurso grande · hasta 200 muestras","price":"690","priceCurrency":"EUR",
         "description":"Catadores ilimitados. Pago por concurso, sin cuota mensual."},
        {"@type":"Offer","name":"Licencia anual Formador","price":"390","priceCurrency":"EUR",
         "description":"Sesiones ilimitadas de hasta 30 muestras durante un año."},
        {"@type":"Offer","name":"Licencia anual Aula","price":"690","priceCurrency":"EUR",
         "description":"Sesiones ilimitadas de hasta 100 muestras, varios profesores y diplomas."}]},
      ld_faq(faq))

    return page('/precios/','Precios | Cataris · Software de cata',
      'Precios de Cataris: desde 149 € por concurso con catadores ilimitados, licencias anuales desde 390 € '
      'para escuelas y paneles, y servicio 360 a presupuesto. Hasta 10 muestras, gratis.',
      body, ld)
