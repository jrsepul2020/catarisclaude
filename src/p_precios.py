# -*- coding: utf-8 -*-
from layout import *
from p_sector import hero_s, tarjetas
from p_home import bloque_faq, ld_faq, tabla_precios
import geo

def precios():
    faq=[('¿Cuánto cuesta Cataris?',
      'La versión sencilla, Cataris Basic, se paga por muestras: hasta 25 muestras, 149 €; hasta 75, 349 €; hasta '
      '200, 690 €. Por encima de 200 muestras, presupuesto. Hasta 10 muestras y 5 catadores es gratis. Los '
      'catadores nunca pagan y no hay límite de catadores. Si catas todo el año hay licencias anuales con '
      'sesiones ilimitadas: 390 € la Formador y 690 € la Aula. Cataris Pro y Cataris Suite 360 se '
      'presupuestan según el alcance. Precios sin IVA.'),
     ('¿Por qué Pro y Premium no tienen tarifa?',
      'Porque no hay dos iguales. En Cataris Pro el trabajo depende de cómo sea vuestra ficha y de cuántas '
      'mesas haya; en Cataris Suite 360, de las jornadas, de la sede y del equipamiento que haga falta. '
      'Poner un número ahí sería inventárselo. Nos decís el caso y os damos el presupuesto.'),
     ('¿Los catadores pagan algo?',
      'Nunca, en ninguna de las tres versiones. El cliente es quien organiza la cata. Los catadores entran '
      'por un enlace y puntúan; ni crean cuenta ni pagan.'),
     ('¿Hay cuota mensual?',
      'No. En Cataris pagas el concurso y ya está. Las licencias anuales sí son una cuota, pero al año y '
      'con sesiones ilimitadas.'),
     ('¿Qué pasa si me paso de muestras?',
      'Subes al tramo siguiente y pagas la diferencia. El concurso no se bloquea a mitad de cata.'),
     ('¿Cuál me conviene?',
      'Si no necesitas mesas, ni ficha a medida, ni marca blanca, te conviene Cataris: es la más barata y '
      'la montas tú. Si tu concurso tiene bases propias y jurado repartido en mesas, Cataris Pro. Si además '
      'hay inscripciones, varias jornadas y una sede sin cobertura, Cataris Suite 360.'),
     ('¿Emitís factura?',
      'Sí, con los datos fiscales de tu organización, válida para bodegas, consejos reguladores, '
      'asociaciones y administraciones públicas.'),
     ('¿Se puede probar antes de pagar?',
      'Sí. Hasta 10 muestras y 5 catadores es gratis, sin tarjeta y sin hablar con nadie. Es una cata real, '
      'no una demostración recortada.')]

    body=(
     hero_s('/precios/','Precios','Precios de Cataris',
       'La versión sencilla tiene tarifa pública y se paga por muestras. Las dos versiones grandes se '
       'presupuestan, porque no hay dos concursos iguales.','Precios')
     + geo.definicion(
       '<b>Cataris Basic tiene tarifa; Cataris Pro y Cataris Suite 360 se presupuestan.</b> La versión sencilla '
       'cuesta 149 € hasta 25 muestras, 349 € hasta 75 y 690 € hasta 200, siempre con catadores ilimitados '
       'y sin cuota mensual, y es gratis hasta 10 muestras y 5 catadores. Quien cata durante todo el año '
       'usa licencia anual con sesiones ilimitadas: 390 € la licencia Formador y 690 € la licencia Aula. '
       'Las dos versiones grandes dependen del reglamento, de las mesas, de las jornadas y de la sede, así '
       'que se presupuestan caso por caso. Todos los precios son sin IVA.')

     + geo.bloque_soluciones(
        titulo='Qué incluye cada versión',
        lead='Antes de mirar la tarifa, mira cuál necesitas. Lo que no aparece en una columna, no está en '
             'esa versión.')

     + ('<section><div class="wrap"><div class="center">'
        '<p class="eyebrow">Tarifa de Cataris</p><h2>Pagas por muestras,<br>no por catadores</h2>'
        '<p class="lead">Esta tabla es solo de la versión sencilla. Mete los catadores que hagan falta: lo '
        'que marca el precio es el número de muestras.</p></div>'
        '<div style="margin-top:42px">%s</div>'
        '<p class="center" style="margin-top:20px;font-size:.86rem;color:var(--muted)">IVA no incluido. '
        'Factura con tus datos fiscales.</p></div></section>' % tabla_precios())

     + ('<section class="alt"><div class="wrap"><div class="center">'
        '<p class="eyebrow">Licencias anuales de Cataris</p><h2>¿Catas todo el año?</h2>'
        '<p class="lead">A partir de tres o cuatro sesiones al año sale mejor una licencia que pagar por '
        'evento. Pensada para escuelas de cata, paneles de aceite y asociaciones.</p></div>'
        '<div class="g2" style="margin-top:44px;max-width:780px;margin-left:auto;margin-right:auto">'
        '<div class="plan"><h3>Cataris Formador</h3><p class="who">Profesional individual</p>'
        '<p class="pr">390 €<small>al año</small></p><ul>'
        '<li>Sesiones ilimitadas</li><li>Hasta 30 muestras por sesión</li>'
        '<li>Comparativa con la media del grupo</li><li>Informes en PDF con tu nombre</li></ul>'
        '<a class="btn btn-o" href="#contacto">Me interesa</a></div>'
        '<div class="plan feat"><span class="tag">Escuelas y paneles</span><h3>Cataris Aula</h3>'
        '<p class="who">Escuelas y asociaciones</p><p class="pr">690 €<small>al año</small></p><ul>'
        '<li>Todo lo de Formador</li><li>Varios profesores y aulas</li><li>Hasta 100 muestras por sesión</li>'
        '<li>Diplomas con vuestro logotipo</li></ul>'
        '<a class="btn btn-p" href="#contacto">Solicitar demostración</a></div>'
        '</div></div></section>')

     + '<section class="dark"><div class="wrap center">'
       '<p class="eyebrow">En las tres versiones</p><h2>Sin letra pequeña</h2>'
       + tarjetas([
         ('gente','Catadores sin límite','Nunca se paga por persona, ni en la versión más barata.'),
         ('globo','Datos en la Unión Europea','Alojamiento europeo y los datos de tus catadores bajo el RGPD.'),
         ('ok','Soporte en español','Por correo y WhatsApp. En directo, en horario peninsular.'),
         ('desc','Tus datos son tuyos','Exportas todo cuando quieras, en PDF y en hoja de cálculo. También '
          'si decides dejar de usarlo.')], cols='g4')
       + '</div></section>'
     + bloque_faq(faq,'Preguntas sobre precios')
     + cta('¿No sabes cuál te encaja?','Dinos qué catas y con qué frecuencia, y te lo decimos nosotros.')
     + contacto('Te decimos cuál te encaja',
       'No tienes que decidirlo tú. Cuéntanos qué vas a catar, cuántas muestras y si necesitas mesas o '
       'presencia nuestra, y te proponemos la versión con su precio.',
       ['Cataris Basic · la versión sencilla','Licencia anual para escuela o panel','Cataris Pro · ficha a medida',
        'Cataris Suite 360 · certamen completo','Todavía no lo sé']))

    ld = geo.grafo(
      geo.org(), geo.sw(),
      geo.web('/precios/', 'Precios de Cataris', 'Tarifa de la versión sencilla y licencias anuales.',
              [('Inicio','/'), ('Precios','/precios/')]),
      {"@type":"Product","name":"Cataris","description":"Software de cata para concursos, escuelas de cata, "
       "catas privadas y paneles.","brand":{"@type":"Brand","name":"Cataris"},"url":D+"/precios/",
       "offers":[
        {"@type":"Offer","name":"Cataris · demostración, hasta 10 muestras","price":"0","priceCurrency":"EUR",
         "description":"Hasta 10 muestras y 5 catadores, gratis."},
        {"@type":"Offer","name":"Cataris · hasta 25 muestras","price":"149","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Cataris · hasta 75 muestras","price":"349","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Cataris · hasta 200 muestras","price":"690","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Licencia anual Formador","price":"390","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Licencia anual Aula","price":"690","priceCurrency":"EUR"}]},
      ld_faq(faq))
    return page('/precios/','Precios | Cataris · Software de cata',
      'Cataris desde 149 € por concurso con catadores ilimitados y licencias anuales desde 390 €. Cataris '
      'Pro y Cataris Suite 360, a presupuesto. Hasta 10 muestras, gratis.',
      body, ld)
