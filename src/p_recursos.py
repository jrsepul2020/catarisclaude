# -*- coding: utf-8 -*-
"""Sección Recursos: portada /recursos/ con categorías y artículos.
   Los artículos son útiles por sí mismos: CATARIS aparece en una sección al final, no en cada párrafo.
   Todo dato normativo cita su fuente (lista FUENTES)."""
import re
from layout import page, contacto
from bloques import crumbs, ph, og, relacionados, src, IMG
import geo

PUBLICADO = '2026-11-29'
FECHA = '29 de noviembre de 2026'

CATS = [
 ('vinos', 'Cata de vinos', 'Fichas, fases de la cata y cómo valorar un vino.'),
 ('aove', 'Cata de AOVE', 'Paneles, atributos y defectos del aceite de oliva virgen extra.'),
 ('profesionales', 'Catas profesionales', 'Criterios, escalas y método en catas técnicas.'),
 ('participativas', 'Catas participativas', 'Catas en las que los invitados valoran y comparan.'),
 ('concursos', 'Organización de concursos', 'Bases, muestras, jurado, puntuaciones y palmarés.'),
]
CAT = {c: n for c, n, _ in CATS}

OIV = ('https://www.oiv.int/node/4087',
       'OIV. Resolución OIV-OENO 671A-2025: revisión de la «Norma OIV para concursos internacionales de vinos '
       'y bebidas espirituosas de origen vitivinícola». Organización Internacional de la Viña y el Vino, 2025.')
OIV_PDF = ('https://www.oiv.int/sites/default/files/documents/%C2%A92025_OIV%20standard%20for%20international'
           '%20wine%20and%20spirituous%20beverages%20of%20vitivinicultural%20origin%20competitions.pdf')
IOC = ('https://www.internationaloliveoil.org/',
       'COI / IOC. Consejo Oleícola Internacional: método de valoración organoléptica del aceite de oliva '
       'virgen y documentos técnicos publicados en internationaloliveoil.org.')


def _a(url, txt):
    return '<a href="%s">%s</a>' % (url, txt)


def _ext(url, txt):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, txt)


def _nota(titulo, texto):
    return '<aside class="nota"><p class="nota-h">%s</p><p>%s</p></aside>' % (titulo, texto)


def _tabla(cab, filas, cls='tbl txt'):
    th = ''.join('<th>%s</th>' % c for c in cab)
    tr = ''.join('<tr>%s</tr>' % ''.join('<td data-l="%s">%s</td>' % (cab[i], c) for i, c in enumerate(f))
                 for f in filas)
    return '<div class="tbl-w"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, th, tr)


def _ul(items, cls=''):
    return '<ul%s>%s</ul>' % (' class="%s"' % cls if cls else '', ''.join('<li>%s</li>' % i for i in items))


# ───────────────────────── artículos ─────────────────────────

ARTICULOS = []


def _art(**kw):
    ARTICULOS.append(kw)
    return kw


TEMP_OIV = _tabla(['Tipo de vino', 'Temperatura de servicio'], [
    ['Espumosos', '8–10 °C'], ['Blancos y rosados', '10–12 °C'], ['Tintos', '15–18 °C'],
    ['Dulces naturales, vinos de licor y mistelas', '10–14 °C'],
    ['Bebidas espirituosas de origen vitivinícola', '12–16 °C']])

_art(
 url='/recursos/como-organizar-concurso-cata-vinos/', k='muestras', cats=['concursos', 'vinos', 'profesionales'],
 corto='Organizar un concurso',
 h1='Cómo organizar un concurso de cata de vinos',
 title='Cómo organizar un concurso de cata de vinos: guía paso a paso | CATARIS',
 desc='Guía para organizar un concurso de cata de vinos: bases, preparación de muestras, jurado, fichas de '
      'evaluación, registro de puntuaciones, clasificación y resultados.',
 lead='Una guía práctica para organizadores: desde las bases del certamen hasta el palmarés, con las '
      'referencias que usan los concursos internacionales.',
 resumen='Bases, muestras, jurado, fichas, puntuaciones y resultados: lo que hay que decidir antes, durante y después.',
 fuentes=[OIV],
 rel=['art-ficha', 'concursos', 'servicios', 'suite'],
 secciones=[
  ('que-implica', 'Qué implica organizar un concurso de cata',
   '<p>Un concurso de cata de vinos es, ante todo, un procedimiento. Un grupo de catadores evalúa muestras '
   'anónimas con unos criterios comunes, y la organización convierte esas valoraciones en una clasificación '
   'que pueda defender ante los participantes. La cata dura unas horas; la organización, meses.</p>'
   '<p>Antes de abrir inscripciones conviene tener decidido:</p>'
   + _ul(['<b>Qué se premia.</b> Las categorías: blancos, rosados, tintos, espumosos, dulces; o por zona, '
          'añada o variedad.',
          '<b>Quién participa y qué se pide.</b> Número de botellas por muestra, ficha técnica, cuota de inscripción.',
          '<b>Cómo se evalúa.</b> Ficha, escala de puntuación y número de catadores por jurado.',
          '<b>Cómo se premia.</b> Umbrales de medalla, límite de premios y menciones especiales.',
          '<b>Calendario.</b> Inscripción, recepción de muestras, días de cata y publicación de resultados.'])
   + '<p>Todo eso se recoge en las bases o reglamento, que se publican antes de abrir la inscripción. Las '
   'bases protegen a la organización: cuando llega una duda o una reclamación, la respuesta ya está escrita.</p>'
   + _nota('Una referencia útil',
           'La Organización Internacional de la Viña y el Vino (OIV) publica una norma para concursos '
           'internacionales de vinos y bebidas espirituosas de origen vitivinícola, revisada en 2025. Un concurso '
           'local no tiene por qué seguirla al pie de la letra, pero es la referencia más citada y ayuda a tomar '
           'decisiones con criterio. Los datos de esta guía que proceden de ella van señalados.')),
  ('muestras', 'Preparación de las muestras',
   '<h3>Recepción y registro</h3>'
   '<p>Cada muestra que llega se comprueba frente a su inscripción y se registra: productor, nombre del vino, '
   'categoría, añada y número de botellas recibidas. Un error en este punto se arrastra hasta el palmarés, así '
   'que merece la pena revisar dos veces. Las muestras se guardan en un lugar seguro y con condiciones de '
   'temperatura adecuadas hasta el día de la cata.</p>'
   '<h3>Anonimato</h3>'
   '<p>Es el principio sobre el que descansa todo el concurso. A cada muestra se le asigna un código, y las '
   'botellas se presentan de forma que el catador no pueda reconocer la etiqueta, la forma de la botella ni el '
   'tapón: con fundas, trasvasadas o servidas fuera de su vista. La relación entre código y vino solo la conoce '
   'la secretaría del concurso, y no se desvela hasta cerrar los resultados.</p>'
   '<h3>Orden de servicio</h3>'
   '<p>Las muestras se agrupan en series homogéneas: misma categoría y, si es posible, misma variedad, zona, '
   'añada o tipo de crianza. Dentro de la jornada se sirve de lo más ligero a lo más intenso. La norma de la '
   'OIV establece este orden general: espumosos blancos, blancos tranquilos, blancos con maceración, espumosos '
   'rosados, rosados tranquilos, espumosos tintos, tintos tranquilos y, al final, vinos dulces, mistelas, '
   'vinos de licor y vinos de crianza biológica.</p>'
   '<h3>Temperatura de servicio</h3>'
   '<p>La OIV recomienda estas temperaturas, con una condición importante: todas las muestras del mismo tipo '
   'dentro de una sesión deben catarse a la misma temperatura.</p>' + TEMP_OIV),
  ('catadores', 'Organización de catadores',
   '<p>El jurado es lo que da valor a una medalla. La norma de la OIV pide jurados de al menos cinco personas '
   '(recomienda siete), con al menos un enólogo en cada uno, y que la mayoría absoluta de un jurado no proceda '
   'de un mismo país. Un concurso local adaptará el criterio geográfico, pero la idea sigue valiendo: varios '
   'catadores por muestra, perfiles diversos y experiencia demostrable.</p>'
   '<h3>Cuántas muestras por catador</h3>'
   '<p>La fatiga sensorial es real. La OIV fija un máximo de 45 muestras de vino por catador y día, '
   'normalmente en tres sesiones de unas 15, con una pausa mínima de 15 minutos entre sesiones. Para las '
   'bebidas espirituosas el máximo es de 30 al día.</p>'
   '<p>Con esa cifra se planifica el número de jurados. Por ejemplo, con 300 muestras y 45 por jurado y día '
   'harían falta 7 jurados para catar en una sola jornada (300 ÷ 45 = 6,7), o 4 jurados si la cata se reparte '
   'en dos jornadas.</p>'
   '<h3>La sala</h3>'
   '<p>Aislada, silenciosa, bien iluminada, ventilada y sin olores, con una temperatura ambiente de entre 20 y '
   '24 °C según la OIV. Cada catador necesita copas adecuadas (como referencia, la copa normalizada ISO 3591), '
   'agua, algo neutro para limpiar el paladar y escupidera.</p>'
   '<h3>Calibración antes de empezar</h3>'
   '<p>Antes de la primera sesión conviene reunir al jurado, repasar la ficha y catar juntos una o dos muestras '
   'de prueba para comentar cómo puntúa cada uno. Durante la evaluación, en cambio, los catadores no deben '
   'hablar entre sí hasta haber confirmado su valoración.</p>'),
  ('fichas', 'Fichas y criterios de evaluación',
   '<p>La ficha define qué se valora y cuánto pesa cada aspecto. Un concurso puede diseñar la suya o partir de '
   'una de referencia. La ficha OIV-UIOE para vinos tranquilos, por ejemplo, evalúa once descriptores '
   'agrupados en aspecto visual, olfato, gusto e impresión general, suma 100 puntos y reserva un espacio para '
   'señalar defectos.</p>'
   '<p>Más importante que la ficha elegida es que todos los catadores la entiendan igual. La norma de la OIV '
   'pide entregar al jurado la definición de cada descriptor, y una sesión previa para explicar cómo se usa la '
   'ficha. Si quieres entrar en detalle, lo contamos en la guía sobre la %s.</p>'
   % _a('/recursos/ficha-cata-vinos-criterios-puntuaciones/', 'ficha de cata de vinos: criterios y puntuaciones')),
  ('puntuaciones', 'Registro de puntuaciones',
   '<p>En papel, el proceso es siempre el mismo: recoger las fichas, comprobar que están completas, sumar y '
   'transcribir a una hoja de cálculo. Cada transcripción es un punto donde puede colarse un error. Si se '
   'trabaja en papel, ayuda mucho:</p>'
   + _ul(['Comprobar que cada ficha está completa antes de que el catador pase a la siguiente muestra.',
          'Identificar en cada ficha al catador, el jurado y el código de la muestra.',
          'Que dos personas distintas revisen la suma y la transcripción.',
          'Conservar los originales hasta cerrar cualquier reclamación.'])
   + '<p>La revisión de 2025 de la norma OIV recomienda expresamente las herramientas digitales: cada catador '
   'con una aplicación en su móvil o tablet que contenga la ficha digitalizada y las definiciones de los '
   'descriptores, y el papel solo como respaldo si falla el equipo.</p>'
   '<h3>Cómo se calcula la puntuación de cada muestra</h3>'
   '<p>Según la OIV, la puntuación de una muestra es la media de las de los catadores del jurado, y se '
   'recomienda descartar las valoraciones que se alejen más de siete puntos de la media, avisando antes al '
   'jurado del método. Además, una muestra que al menos dos catadores marquen como eliminada por un defecto '
   'grave no puede recibir premio. Otros concursos usan la mediana u otros métodos: lo importante es decidirlo '
   'antes y que figure en las bases.</p>'),
  ('resultados', 'Clasificación y resultados',
   '<p>Cada organización fija sus umbrales de medalla. Como referencia, estos son los de la norma de la OIV de '
   '2025, que además limita el total de medallas al 30 % de las muestras presentadas: si se supera, pierden la '
   'medalla las muestras con menor puntuación.</p>'
   + _tabla(['Distinción (OIV 2025)', 'Puntuación mínima'],
            [['Gran Oro', '93 puntos'], ['Oro', '89 puntos'], ['Plata', '85 puntos']])
   + _nota('Los umbrales son configurables',
           'Son los de la norma OIV; el reglamento de tu concurso puede fijar otros, añadir una categoría de '
           'bronce o no limitar el porcentaje. Lo que no debe cambiar es que se publiquen antes de la cata.')
   + '<p>Antes de comunicar el palmarés quedan varios pasos: revisar las puntuaciones, que la secretaría '
   'deshaga el anonimato, comunicar los resultados a los participantes, publicar el palmarés y preparar '
   'diplomas y etiquetas de medalla.</p>'
   '<h3>Lista de comprobación</h3>'
   + _ul(['Bases publicadas con categorías, ficha, método de cálculo y umbrales.',
          'Registro de muestras cotejado con las inscripciones.',
          'Códigos asignados y botellas preparadas para la cata a ciegas.',
          'Jurados formados y número de muestras por jurado y día planificado.',
          'Sala, copas, temperatura y orden de servicio preparados.',
          'Sesión de calibración antes de la primera serie.',
          'Método para revisar puntuaciones y resolver reclamaciones.',
          'Plan de comunicación del palmarés.'], 'chk')),
  ('cataris', 'Cómo puede ayudar una aplicación digital como CATARIS',
   '<p>Una aplicación de cata no sustituye al reglamento ni al criterio del jurado. Lo que hace es eliminar '
   'transcripciones y dejar cada valoración registrada desde el primer momento.</p>'
   '<p>Con CATARIS, la ficha se configura según las bases del concurso (criterios, escalas y ponderaciones), '
   'los catadores puntúan desde móvil, tablet u ordenador y sus notas de cata quedan registradas. Para '
   'certámenes de varias jornadas existe el servicio presencial %s, y los %s (inscripciones, web, fotografía) '
   'se pueden pedir por separado.</p>'
   % (_a('/cataris-suite-360/', 'Cataris Suite 360'), _a('/servicios-concursos-de-cata/', 'servicios para concursos de cata'))),
 ])

_art(
 url='/recursos/ficha-cata-vinos-criterios-puntuaciones/', k='ficha', cats=['vinos', 'profesionales'],
 corto='Ficha de cata de vinos',
 h1='Ficha de cata de vinos: criterios y puntuaciones',
 title='Ficha de cata de vinos: fases, criterios y escalas de puntuación | CATARIS',
 desc='Qué es una ficha de cata de vinos, cómo se evalúan las fases visual, olfativa y gustativa, qué '
      'escalas de puntuación existen y cómo digitalizar la ficha.',
 lead='Qué se valora en una ficha de cata, cómo se puntúa y en qué se diferencia una ficha profesional de '
      'una pensada para aficionados.',
 resumen='Fases de la cata, criterios, escalas de 100 y 20 puntos, notas de cata y cómo pasar la ficha a digital.',
 fuentes=[OIV],
 rel=['art-concurso', 'app', 'escuelas', 'art-party'],
 secciones=[
  ('que-es', 'Qué es una ficha de cata',
   '<p>Una ficha de cata es el documento, en papel o en pantalla, que guía al catador y recoge su valoración. '
   'Tiene dos funciones. La primera es ordenar la cata: qué observar y en qué orden. La segunda es hacer '
   'comparables las valoraciones: si todos usan los mismos criterios y la misma escala, sus notas se pueden '
   'sumar, promediar y comparar.</p>'
   '<p>Hay tres grandes tipos:</p>'
   + _ul(['<b>Descriptiva.</b> Recoge impresiones sin puntuar. Habitual en formación y en catas técnicas de bodega.',
          '<b>Puntuada.</b> Cada criterio tiene un valor y la suma da la nota final. Es la de los concursos.',
          '<b>Mixta.</b> Puntúa los criterios y deja espacio para notas. Es la más útil en casi todos los casos.'])),
  ('fases', 'Fases visual, olfativa y gustativa',
   '<p>Casi todas las fichas siguen el orden natural de la cata: primero se mira, luego se huele y al final se '
   'prueba. Cada fase aporta información distinta.</p>'
   '<h3>Fase visual</h3>'
   '<p>Se valora la limpidez (que no haya turbidez ni partículas), el color y su intensidad, y los matices, '
   'que dan pistas sobre la edad y la evolución del vino. En los espumosos se observa también la burbuja.</p>'
   '<h3>Fase olfativa</h3>'
   '<p>Se huele primero la copa en reposo y después tras agitarla. Se valora la intensidad, la limpieza (que '
   'no haya defectos) y la complejidad, es decir, la variedad y riqueza de aromas. En formación es habitual '
   'clasificarlos en primarios (de la uva), secundarios (de la fermentación) y terciarios (de la crianza y el '
   'envejecimiento).</p>'
   '<h3>Fase gustativa</h3>'
   '<p>En boca se valora la intensidad de los sabores, la estructura (acidez, alcohol, taninos, azúcar), el '
   'equilibrio entre esos elementos y la persistencia: cuánto dura la sensación agradable después de tragar o '
   'escupir. También se observa si la boca es coherente con lo que prometía la nariz.</p>'
   '<h3>Impresión general</h3>'
   '<p>Muchas fichas terminan con una valoración global: la armonía del conjunto y la calidad que el catador '
   'percibe en el vino, teniendo en cuenta su tipicidad.</p>'),
  ('criterios', 'Principales criterios de una ficha',
   '<p>Como ejemplo de ficha profesional, esta es la estructura de la ficha OIV-UIOE para vinos tranquilos, '
   'en su versión revisada en 2025. Cada descriptor se puntúa eligiendo un nivel en una escala que va de '
   'excelente a insuficiente, y hay una casilla aparte para señalar defectos.</p>'
   + _tabla(['Fase', 'Descriptor', 'Puntos máximos'], [
       ['Aspecto visual', 'Limpidez', '5'], ['Aspecto visual', 'Color y matices', '5'],
       ['Olfato', 'Pureza', '10'], ['Olfato', 'Intensidad olfativa', '10'], ['Olfato', 'Complejidad olfativa', '10'],
       ['Gusto', 'Pureza', '10'], ['Gusto', 'Intensidad de sabores', '10'],
       ['Gusto', 'Estructura y complejidad', '10'], ['Gusto', 'Persistencia', '10'],
       ['Impresión general', 'Equilibrio y armonía', '10'], ['Impresión general', 'Apreciación general', '10'],
       ['<b>Total</b>', '', '<b>100</b>']])
   + '<p>Dos detalles de esta ficha son útiles para cualquiera que diseñe la suya. La «pureza» se valora dos '
   'veces, en nariz y en boca, porque es donde se detectan los defectos. Y el gusto pesa 40 de los 100 puntos, '
   'frente a 10 del aspecto visual: la ponderación dice qué considera importante quien diseña la ficha.</p>'),
  ('escalas', 'Escalas y puntuaciones',
   '<p>No hay una escala universal. Las más comunes son:</p>'
   + _ul(['<b>100 puntos.</b> La más extendida en concursos internacionales, como la ficha de la OIV, y en la '
          'crítica especializada. Permite matices finos, aunque en la práctica se usa sobre todo la parte alta.',
          '<b>20 puntos.</b> Tradicional en formación y en algunos ámbitos profesionales, como la escala '
          'desarrollada en la Universidad de California en Davis.',
          '<b>Escalas cortas.</b> De 1 a 5, de 1 a 10 o con estrellas. Rápidas e intuitivas, son las adecuadas para '
          'aficionados y catas participativas, aunque discriminan menos.'])
   + '<h3>La ponderación</h3>'
   '<p>Además de la escala, hay que decidir cuánto pesa cada criterio. Una ficha de concurso suele dar más '
   'peso a la boca y a la impresión general; una de formación puede repartirlo de forma más equilibrada para '
   'que el alumno se fije en todo.</p>'
   '<h3>Cómo leer una puntuación</h3>'
   '<p>Un número sin contexto dice poco. Un 88 solo se puede comparar con otro 88 de la misma ficha y, a ser '
   'posible, del mismo jurado. Cuando puntúan varios catadores se suele usar la media o la mediana, y es '
   'habitual descartar las valoraciones muy alejadas del resto: la OIV, por ejemplo, recomienda descartar las '
   'que se separan más de siete puntos de la media.</p>'),
  ('notas', 'La importancia de las notas de cata',
   '<p>La puntuación dice cuánto; la nota de cata dice por qué. Sirve para justificar una medalla, resolver '
   'una reclamación, recordar un vino meses después o tomar decisiones en una bodega.</p>'
   '<p>Algunas pautas para escribir buenas notas:</p>'
   + _ul(['Escribir en el momento, no al final de la sesión.',
          'Ser concreto: «fruta roja madura y algo de regaliz» dice más que «agradable».',
          'Separar la descripción (lo que se percibe) de la valoración (si es bueno o no).',
          'Anotar siempre los defectos, aunque sean leves.'])),
  ('profesional-aficionado', 'Fichas profesionales y fichas para aficionados',
   '<p>La ficha tiene que encajar con quien la usa. Una ficha técnica abruma a un grupo de amigos, y una ficha '
   'de estrellas se queda corta en un concurso.</p>'
   + _tabla(['Aspecto', 'Ficha profesional', 'Ficha para aficionados'], [
       ['Objetivo', 'Clasificar, premiar o controlar la calidad', 'Disfrutar, aprender y comparar'],
       ['Criterios', 'Muchos y con definición escrita', 'Pocos e intuitivos'],
       ['Escala', '100 o 20 puntos, con ponderación', 'De 1 a 5, de 1 a 10 o estrellas'],
       ['Vocabulario', 'Técnico y compartido por el jurado', 'Libre'],
       ['Defectos', 'Casilla específica', 'Rara vez'],
       ['Dónde se usa', 'Concursos, paneles, control de calidad', 'Catas sociales, clubes, enoturismo']])),
  ('digitalizar', 'Cómo digitalizar una ficha de cata',
   '<p>Pasar una ficha de papel a una aplicación no consiste en copiarla tal cual. Estos pasos ayudan a que '
   'funcione desde el primer día:</p>'
   '<ol class="ol">'
   '<li><b>Partir de la ficha que ya funciona.</b> No hace falta rediseñarlo todo.</li>'
   '<li><b>Definir criterios, escala y peso</b> de cada uno, por escrito.</li>'
   '<li><b>Decidir qué es obligatorio</b> para que no se pueda confirmar una ficha incompleta.</li>'
   '<li><b>Incluir la definición de cada descriptor</b> donde el catador pueda consultarla.</li>'
   '<li><b>Probarla en una cata real</b> antes de usarla en un concurso o un curso.</li>'
   '<li><b>Decidir qué se hace con los datos:</b> cálculo, histórico, comparación y exportación.</li></ol>'
   '<p>La ventaja principal es que desaparece la transcripción: lo que el catador marca ya está registrado y '
   'calculado. Por eso la norma de la OIV de 2025 recomienda las herramientas digitales en los concursos.</p>'
   '<p>En CATARIS la ficha es configurable (criterios, escalas y ponderaciones) y funciona en móvil, tablet y '
   'ordenador. Cada valoración queda registrada con sus notas de cata, el histórico y el perfil organoléptico. '
   'Lo explicamos en la %s.</p>' % _a('/app-para-cata-de-vinos/', 'página de la app para cata de vinos')),
 ])

_art(
 url='/recursos/como-organizar-cata-vinos-participativa/', k='party', cats=['participativas', 'vinos'],
 corto='Cata participativa',
 h1='Cómo organizar una cata de vinos participativa',
 title='Cómo organizar una cata de vinos participativa | CATARIS',
 desc='Guía para organizar una cata de vinos participativa en una bodega, una asociación o un evento: '
      'selección de vinos, invitados, cómo recoger valoraciones y comparar resultados.',
 lead='Ideas prácticas para que los invitados no solo prueben vinos, sino que los valoren, los comparen y se '
      'lleven algo aprendido.',
 resumen='Bodega, asociación o evento: vinos, dinámica, valoraciones y cómo comparar los resultados del grupo.',
 fuentes=[OIV],
 rel=['art-ficha', 'privadas', 'bodegas', 'art-concurso'],
 secciones=[
  ('que-es', 'Qué es una cata participativa',
   '<p>En una cata dirigida clásica, una persona experta explica y los asistentes escuchan. En una cata '
   'participativa, los asistentes valoran cada vino, comparan su opinión con la del grupo y con la de quien '
   'conduce la cata, y la conversación sale de esas diferencias.</p>'
   '<p>No es un concurso: no hay respuestas correctas. El objetivo es aprender a fijarse en el vino y pasarlo '
   'bien haciéndolo. Funciona en contextos muy distintos:</p>'
   + _ul(['Bodegas, en visitas de enoturismo o con su club de clientes.',
          'Asociaciones, cofradías y clubes de cata.',
          'Empresas, como actividad de equipo o con clientes.',
          'Tiendas y vinotecas que presentan novedades.',
          'Celebraciones privadas.'])),
  ('organizar', 'Cómo organizarla en una bodega, una asociación o un evento',
   '<h3>En una bodega</h3>'
   '<p>El lugar ya cuenta una historia: la sala de barricas, el viñedo, el depósito. Se puede comparar el '
   'mismo vino en distintas añadas, un vino antes y después de la crianza, o las distintas parcelas de una '
   'misma variedad. Para la bodega, las valoraciones de los visitantes son además una pista de qué gusta.</p>'
   '<h3>En una asociación o club</h3>'
   '<p>El grupo suele tener un nivel parecido y se ve con regularidad. Funciona bien elegir un tema por sesión '
   '(una zona, una variedad, una añada) y guardar las valoraciones para comparar entre sesiones.</p>'
   '<h3>En un evento</h3>'
   '<p>El público es variado y muchos no han catado nunca. Conviene una ficha muy sencilla, un ritmo ágil y '
   'dejar espacio a la conversación.</p>'
   '<h3>Lo que no puede faltar</h3>'
   + _ul(['Copas suficientes (una por vino o tiempo para enjuagarlas) y buena luz.',
          'Agua, pan o picos para limpiar el paladar, y escupideras.',
          'Los vinos a la temperatura adecuada.',
          'Una hoja con la lista de vinos para desvelar al final.',
          'Fichas en papel o una forma de valorar desde el móvil.'], 'chk')),
  ('vinos', 'Selección de vinos',
   '<p>La selección es lo que convierte una degustación en una cata con sentido.</p>'
   + _ul(['<b>Cuántos.</b> Como orientación, entre cuatro y ocho vinos permiten comparar sin saturar a quien '
          'no está acostumbrado.',
          '<b>Con un hilo conductor.</b> Una variedad de distintas zonas, una zona con distintas variedades, '
          'varias añadas del mismo vino, con y sin crianza, o rangos de precio distintos.',
          '<b>En orden.</b> De lo más ligero a lo más intenso: espumosos, blancos, rosados, tintos y dulces. Es '
          'el mismo criterio que sigue la norma de la OIV para los concursos.',
          '<b>A la temperatura adecuada.</b> Como referencia, la OIV indica 8–10 °C para espumosos, 10–12 °C para '
          'blancos y rosados y 15–18 °C para tintos.',
          '<b>En cantidad suficiente.</b> Con unos 5 cl por copa, una botella de 75 cl da para unas 15 personas.'])
   + '<h3>¿A ciegas o con la etiqueta a la vista?</h3>'
   '<p>A ciegas, los invitados valoran el vino y no la etiqueta o el precio, y desvelarlo al final aporta '
   'sorpresa. Con la etiqueta visible es más fácil aprender sobre zonas y elaboraciones. Las dos opciones son '
   'válidas; se pueden combinar desvelando cada vino después de valorarlo.</p>'),
  ('invitados', 'Participación de los invitados',
   '<p>Para que todos participen, no solo quienes más saben:</p>'
   + _ul(['Explica en cinco minutos cómo catar: mirar, oler y probar, y qué buscar en cada paso.',
          'Usa una ficha sencilla: tres o cuatro criterios, una nota global y una pregunta abierta.',
          'Propón dinámicas: adivinar la variedad o el precio, votar el favorito, comparar la nota del grupo con '
          'la de quien conduce la cata.',
          'Da la palabra a distintas personas y valora las opiniones de quien empieza.',
          'Fomenta el consumo responsable: escupideras, agua y comida, y nadie está obligado a beber.'])),
  ('valoraciones', 'Cómo recoger las valoraciones',
   '<p>Hay tres formas habituales, cada una con sus ventajas:</p>'
   + _tabla(['Forma', 'A favor', 'En contra'], [
       ['Ficha en papel', 'Sencilla y sin tecnología', 'Hay que transcribirla para comparar resultados'],
       ['Formulario online genérico', 'Rápido de preparar', 'No está pensado para catar ni para comparar vino a vino'],
       ['Aplicación de cata', 'Ficha específica y resultados ya registrados', 'Hay que prepararla antes del evento']])
   + '<p>Sea cual sea la forma, conviene que todos usen la misma escala, que las valoraciones se recojan antes '
   'de desvelar los vinos y que, si se van a comparar en público, nadie se sienta señalado.</p>'),
  ('comparar', 'Cómo comparar resultados',
   '<p>La comparación es el momento más interesante de la cata. Algunas ideas:</p>'
   + _ul(['<b>La media del grupo por vino</b> y la clasificación que resulta.',
          '<b>La dispersión.</b> Los vinos que dividen opiniones son los que más conversación generan.',
          '<b>Grupo frente a experto.</b> Comparar la nota media con la de quien conduce la cata.',
          '<b>Antes y después de desvelar.</b> Ver si cambia la opinión al conocer la etiqueta o el precio.'])
   + '<p>Los resultados se pueden mostrar en una pizarra, en una pantalla o comentarse de viva voz. Y conviene '
   'guardarlos: qué vinos se cataron, cuándo y cómo se valoraron sirve para la siguiente sesión y, en una '
   'bodega o una tienda, para decidir qué ofrecer.</p>'),
  ('cataris', 'La posibilidad de usar CATARIS',
   '<p>Si el grupo es pequeño, una ficha en papel funciona perfectamente. Cuando hay más invitados o se quiere '
   'conservar el registro, una aplicación ahorra trabajo.</p>'
   '<p>Con %s, cada invitado valora desde su propio móvil con una ficha adaptada al público, más lúdica o más '
   'técnica, y la cata deja un registro. Al terminar se pueden comentar y comparar las valoraciones del grupo.</p>'
   % _a('/catas-privadas/', 'Cataris Party')),
 ])


def _palabras(a):
    return len(re.sub(r'<[^>]+>', ' ', ' '.join(s[2] for s in a['secciones'])).split())


def _minutos(a):
    return max(3, round(_palabras(a) / 200))


def _tags(cats):
    return ''.join('<span class="rc-tag">%s</span>' % CAT[c] for c in cats)


_art(
 url='/recursos/como-organizar-cata-aove/', k='aove', cats=['aove', 'profesionales'],
 corto='Cata de AOVE',
 h1='Cómo organizar una cata de AOVE',
 title='Cómo organizar una cata de AOVE: panel, atributos y defectos | CATARIS',
 desc='Guía para organizar una cata de aceite de oliva virgen extra: panel de cata, atributos positivos, '
      'defectos, preparación de muestras y registro de puntuaciones.',
 lead='Lo esencial para montar una cata de AOVE con método: sala, muestras, vocabulario del panel y cómo '
      'registrar cada valoración.',
 resumen='Panel, atributos, defectos, muestras y registro: cómo plantear una cata de aceite de oliva virgen extra.',
 fuentes=[IOC],
 rel=['aove', 'art-ficha', 'concursos', 'escuelas'],
 secciones=[
  ('que-es', 'Qué implica catar AOVE',
   '<p>El aceite de oliva virgen extra (AOVE) se valora por vía sensorial: olfato y gusto, en unas condiciones '
   'controladas. No es una cata social de «me gusta / no me gusta»: un panel busca atributos positivos '
   '(frutado, amargo, picante) y defectos que pueden bajar la categoría del aceite.</p>'
   '<p>Organizar una cata de AOVE exige decidir quién cata, con qué ficha, cómo se preparan las muestras y '
   'cómo se registran las puntuaciones. El Consejo Oleícola Internacional (COI / IOC) publica el método de '
   'valoración organoléptica del aceite de oliva virgen; es la referencia habitual de paneles y concursos.</p>'),
  ('panel', 'El panel de cata',
   '<p>Un panel es un grupo de catadores entrenados que trabajan con el mismo vocabulario. Suele haber un '
   'jefe de panel que organiza la sesión, presenta las muestras a ciegas y vela por que se respete el método.</p>'
   + _ul(['Catadores formados en atributos y defectos del AOVE.',
          'Sesiones cortas para no saturar el olfato ni el gusto.',
          'Copas oficiales (azul o ámbar) para no influirse por el color del aceite.',
          'Sala limpia, sin olores y con luz controlada.',
          'Agua y manzana para limpiar el paladar entre muestras.'])
   + '<p>No hace falta un panel oficial para una cata formativa o de selección interna, pero sí conviene '
   'usar el mismo lenguaje que usa el sector: así las notas sirven de una sesión a otra.</p>'),
  ('atributos', 'Atributos positivos y defectos',
   '<p>En la cata de AOVE se distinguen, como mínimo:</p>'
   + _ul(['<b>Frutado:</b> el aroma propio de aceitunas sanas, maduras o verdes.',
          '<b>Amargo:</b> sensación típica de aceitunas verdes o en envero.',
          '<b>Picante:</b> sensación de picor en la garganta, también propia de aceites frescos.'])
   + '<p>Y los defectos, que el panel debe reconocer y puntuar cuando aparecen (por ejemplo atrojado, '
   'moho, avinado, metálico u otros recogidos en el método del COI). La presencia e intensidad de defectos '
   'condiciona la categoría comercial del aceite.</p>'
   + _nota('Importante', 'Esta guía no sustituye al método oficial del COI ni a la formación de un panel. '
          'Si certificáis o clasificáis aceite, seguid la documentación vigente del Consejo Oleícola Internacional.')),
  ('muestras', 'Preparación de las muestras',
   '<p>Antes de catar:</p>'
   '<ol class="ol">'
   '<li><b>Codificar a ciegas</b> cada muestra para que el catador no sepa el origen.</li>'
   '<li><b>Temperaturar</b> el aceite en la copa según la práctica del panel (suele calentarse ligeramente '
   'para liberar aromas).</li>'
   '<li><b>Servir la misma cantidad</b> en cada copa.</li>'
   '<li><b>Ordenar las series</b> para no fatigar: de más suave a más intenso, o según el protocolo del panel.</li>'
   '<li><b>Registrar lote, fecha y sesión</b> para poder volver sobre el histórico de campaña.</li></ol>'),
  ('registro', 'Registro de puntuaciones y notas',
   '<p>En papel, cada catador rellena su ficha y alguien tiene que pasar medianas y resultados. En digital, '
   'la puntuación y las notas de cata quedan registradas en el momento.</p>'
   '<p>Una aplicación de cata permite configurar la ficha del panel (atributos, defectos, escalas), trabajar '
   'en móvil, tablet u ordenador y guardar el histórico de campaña. La decisión y la firma siguen siendo del '
   'jefe de panel: el software no certifica.</p>'),
  ('cataris', 'Cómo puede ayudar CATARIS',
   '<p>CATARIS ofrece una base de aplicación de cata configurable. Para AOVE se puede plantear una ficha con '
   'los atributos y defectos de vuestro panel, el registro de cada sesión y el histórico de campaña. Cada '
   'proyecto se estudia aparte.</p>'
   '<p>Lo explicamos en la página de %s. Si organizáis también un concurso de aceite, conviene leer la guía '
   'de %s y la de %s.</p>'
   % (_a('/software-cata-aove/', 'software de cata de AOVE'),
      _a('/recursos/como-organizar-concurso-cata-vinos/', 'organización de concursos de cata'),
      _a('/recursos/ficha-cata-vinos-criterios-puntuaciones/', 'ficha de cata'))),
 ])


# Segunda foto interior por artículo (además del hero)
_ART_FIG = {
 '/recursos/como-organizar-concurso-cata-vinos/': 'sala',
 '/recursos/ficha-cata-vinos-criterios-puntuaciones/': 'copas',
 '/recursos/como-organizar-cata-vinos-participativa/': 'privada',
 '/recursos/como-organizar-cata-aove/': 'muestras',
}
_CAT_FOTO = {
 'vinos': 'copas', 'aove': 'aove', 'profesionales': 'concursos',
 'participativas': 'party', 'concursos': 'muestras',
}


def articulo(a):
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (i, h) for i, h, _ in a['secciones'])
    secs = list(a['secciones'])
    cuerpo = ''
    for i, s in enumerate(secs):
        cuerpo += '<section id="%s" class="art-s"><h2>%s</h2>%s</section>' % s
        if i == 0 and a['url'] in _ART_FIG:
            cuerpo += '<figure class="art-fig">%s</figure>' % ph(_ART_FIG[a['url']])
    fuentes = ''.join('<li>%s</li>' % _ext(u, t) for u, t in a['fuentes'])
    body = (
        '<section class="fijo dark srv-hero art-hero"><div class="wrap wc-hero-g"><div>%s'
        '<p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p>'
        '<p class="art-meta">Guía · %d min de lectura · Actualizada el %s</p></div>'
        '<div class="wc-hero-ph">%s</div></div></section>'
        % (crumbs([('Recursos', '/recursos/'), (a['corto'], None)]), ' · '.join(CAT[c] for c in a['cats']),
           a['h1'], a['lead'], _minutos(a), FECHA, ph(a['k'], eager=True))
        + '<section class="fijo art-sec"><div class="wrap art-g">'
          '<nav class="toc" aria-label="En este artículo"><p class="toc-h">En este artículo</p><ol>%s</ol></nav>'
          '<article class="prose">%s<section class="art-s fuentes"><h2>Fuentes</h2><ul>%s</ul></section>'
          '</article></div></section>' % (toc, cuerpo, fuentes)
        + relacionados(a['rel'])
        + contacto('Cuéntanos qué tipo de cata quieres organizar',
                   'Si después de leer esta guía quieres ver cómo aplicarlo a tu caso, escríbenos.')
    )
    migas = [('Inicio', '/'), ('Recursos', '/recursos/'), (a['corto'], a['url'])]
    ld = geo.grafo(geo.org(), geo.article(a['url'], a['h1'], a['desc'], src(a['k']), PUBLICADO, migas))
    return page(a['url'], a['title'], a['desc'], body, ld, og(a['k']), og_type='article')


def _fn(a):
    return lambda: articulo(a)


PAGINAS = {a['url']: _fn(a) for a in ARTICULOS}


def hub():
    chips = ('<button type="button" class="chip" data-f="" aria-pressed="true">Todas</button>'
             + ''.join('<button type="button" class="chip" data-f="%s" aria-pressed="false">%s <span>%d</span></button>'
                       % (c, n, sum(c in a['cats'] for a in ARTICULOS)) for c, n, _ in CATS))
    cats = ''.join(
        '<div class="rcat" id="%s"><div class="rcat-ph">%s</div><div class="rcat-bd"><h3>%s</h3><p>%s</p>'
        '<p class="rcat-n">%s</p></div></div>'
        % (c, ph(_CAT_FOTO[c]), n, d, ('%d guía%s' % (k, 's' if k > 1 else '')) if k else
           'Próximamente.')
        for c, n, d in CATS for k in [sum(c in a['cats'] for a in ARTICULOS)])
    cards = ''.join(
        '<article class="rc" data-cat="%s"><a class="rc-ph" href="%s" tabindex="-1" aria-hidden="true">%s</a>'
        '<div class="rc-bd"><p class="rc-tags">%s</p><h3><a href="%s">%s</a></h3><p>%s</p>'
        '<p class="rc-meta">%d min de lectura</p></div></article>'
        % (' '.join(a['cats']), a['url'], ph(a['k']), _tags(a['cats']), a['url'], a['h1'], a['resumen'], _minutos(a))
        for a in ARTICULOS)
    desc = ('Guías prácticas sobre cata de vinos, cata de AOVE, catas profesionales, catas participativas y '
            'organización de concursos de cata.')
    body = (
        '<section class="fijo dark srv-hero"><div class="wrap wc-hero-g"><div>%s'
        '<p class="eyebrow">Recursos</p><h1>Recursos sobre cata</h1>'
        '<p class="lead">Guías prácticas para organizar catas, diseñar fichas y evaluar productos. Escritas para '
        'quien organiza, con fuentes y sin rodeos.</p></div><div class="wc-hero-ph">%s</div></div></section>'
        % (crumbs([('Recursos', None)]), ph('recursos', eager=True))
        + '<section class="fijo srv-list rec-sec"><div class="wrap">'
          '<div class="srv-list-h"><p class="eyebrow">Guías</p><h2>Todas las guías</h2>'
          '<p class="lead">Filtra por categoría.</p></div>'
          '<div class="chips" role="group" aria-label="Filtrar por categoría">%s</div>'
          '<div class="rc-grid">%s</div>'
          '<p class="rc-vacio" hidden>Aún no hay guías en esta categoría. Mientras tanto, puedes ver el %s.</p>'
          '</div></section>' % (chips, cards, _a('/software-cata-aove/', 'software de cata de AOVE'))
        + '<section class="fijo rcat-sec"><div class="wrap"><div class="srv-list-h"><p class="eyebrow">Categorías</p>'
          '<h2>Qué encontrarás en Recursos</h2></div><div class="rcat-grid">%s</div></div></section>' % cats
        + contacto('¿Quieres que tratemos algún tema?',
                   'Si organizas catas y echas en falta una guía, cuéntanoslo. También si quieres aplicar alguna a tu caso.')
    )
    lista = {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": geo.D + a['url'], "name": a['h1']}
        for i, a in enumerate(ARTICULOS)]}
    ld = geo.grafo(geo.org(), geo.web('/recursos/', 'Recursos sobre cata', desc,
                                      [('Inicio', '/'), ('Recursos', '/recursos/')]), lista)
    return page('/recursos/', 'Recursos sobre cata: guías para organizar y evaluar catas | CATARIS', desc, body,
                ld, og('recursos'))
