# -*- coding: utf-8 -*-
from layout import *
from p_sector import hero_s, tarjetas, tabla
from p_home import bloque_proceso, bloque_faq, ld_faq, tabla_precios
import geo

def banda_sectores(titulo, lead):
    c=''.join('<a class="esc" href="%s">%s<h3>%s</h3><p>%s</p><span class="go">&rarr;</span></a>'
              %(u,I[ic],n,d) for n,col,ic,u,d in SECTORES[:3])
    return ('<section class="wine"><div class="wrap"><div class="esc-grid">'
      '<div><p class="eyebrow">Qué podéis catar</p><h2>%s</h2><p class="lead">%s</p></div>'
      '<div class="esc-cards">%s</div></div></div></section>')%(titulo,lead,c)

# ═══════════════════════════════════════════════════════ CONCURSOS
def concursos():
    faq=[('¿Qué software hay para organizar un concurso de cata?',
      'Cataris es un software para organizadores de concursos de cata de vino, aceite de oliva virgen extra '
      'y espirituosos. Cubre el alta de muestras, las mesas y tandas con presidente de mesa, la cata a '
      'ciegas con códigos, el cálculo de puntuaciones, la clasificación con medallas según las bases y la '
      'exportación de actas. Hay tres modalidades: online, que monta el propio organizador; a medida, con '
      'ficha adaptada al reglamento y marca blanca; y 360, con equipamiento y servidor local en la sala.'),
     ('Organizamos un concurso de 40 muestras, ¿nos sirve?',
      'Es exactamente el tamaño para el que está pensado. No hace falta infraestructura: los catadores usan su '
      'propio móvil, tú creas la sesión y el concurso funciona. Son 149 € hasta 25 muestras y 349 € hasta 75.'),
     ('¿Hace falta que vayáis al concurso?',
      'No, salvo que queráis. La modalidad online la montáis vosotros. El servicio 360, con presencia, '
      'equipamiento y servidor local, es para certámenes grandes o para sedes sin cobertura.'),
     ('¿Qué pasa si se cae la wifi a mitad de la cata?',
      'Las puntuaciones se guardan en el dispositivo antes de enviarse, así que no se pierde ninguna ficha. '
      'En los concursos presenciales montamos un servidor local en la sala y la red exterior deja de importar.'),
     ('¿Podemos gestionar también las inscripciones?',
      'Sí, es un módulo aparte: formulario de inscripción, recepción de muestras, pago y alta automática en el '
      'concurso. Se puede contratar con el concurso o por separado.'),
     ('¿Los resultados son auditables?',
      'Cada puntuación queda registrada con su catador, su mesa y su hora, y las incidencias quedan anotadas '
      'con quien las resolvió. Si alguien reclama, hay con qué responder.')]
    defi = geo.definicion(
      '<b>Organizar un concurso de cata con Cataris</b> consiste en dar de alta las muestras, repartirlas '
      'en mesas y tandas e invitar al jurado con un enlace. Cada catador puntúa a ciegas desde su móvil o '
      'desde una tablet del evento; el presidente de mesa abre y cierra las tandas y resuelve las '
      'incidencias; y al cerrar la última tanda están calculadas la clasificación y las medallas, con cada '
      'puntuación registrada con su catador, su mesa y su hora. Un certamen de hasta 25 muestras cuesta '
      '149 €, con catadores ilimitados.')
    body=(
     hero_s('/concursos-de-cata/','Concursos de cata','Software para concursos de cata',
       'Desde el certamen con jurado internacional hasta la cata de una asociación con treinta muestras. Mesas, '
       'tandas, cata a ciegas, medallas según vuestras bases y resultados el mismo día.','Casos de uso')
     + defi
     + banda_foto('Del primer código ciego<br>a la última medalla',
        'Mesa de jurado en un concurso: catadores de perfil puntuando en tablet, copas en fila con etiqueta de código. Plano medio.')
     + '<section><div class="wrap center">'
       '<p class="eyebrow">El problema</p><h2>El concurso sale bien; el recuento, regular</h2>'
       '<p class="lead">La cata está resuelta: el jurado sabe catar. Lo que se atasca siempre es lo de después, '
       'y es justo lo que decide si el acta sale hoy o dentro de tres semanas.</p>'
       + tarjetas([
         ('doc','Fichas en papel','Alguien tiene que teclearlas después, una por una, y ahí aparecen los '
          'errores que nadie detecta hasta que se publica el acta.'),
         ('calc','Hojas de cálculo','Una fórmula mal arrastrada cambia un oro por una plata. Y no queda '
          'rastro de quién la tocó.'),
         ('reloj','Resultados tarde','Entre teclear, cuadrar y revisar, la clasificación llega cuando a los '
          'bodegueros ya se les ha pasado el momento.'),
         ('escudo','Sin trazabilidad','Si una bodega reclama, hace falta poder enseñar quién puntuó qué, en '
          'qué mesa y a qué hora.')], cols='g4')
       + '</div></section>'
     + '<section class="alt"><div class="wrap split"><div class="tx">'
       '<p class="eyebrow">Cómo queda</p><h2>El acta sale al cerrar la última tanda</h2>'
       '<p class="lead">No hay paso intermedio. Cuando el último catador envía su ficha, la clasificación ya '
       'está calculada y las medallas asignadas según los umbrales de vuestras bases.</p>'
       '<ul class="chk"><li>Clasificación general y por categoría</li>'
       '<li>Medallas con los umbrales de vuestro reglamento</li>'
       '<li>Ficha individual de cada muestra, para enviar a la bodega</li>'
       '<li>Exportación en PDF y en hoja de cálculo</li>'
       '<li>Registro completo de quién puntuó qué y cuándo</li></ul></div>'
       '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
       'alt="Panel de dirección del concurso con el estado de las mesas y el progreso de cada tanda">'
       '</div></section>'
     + '<section class="dark"><div class="wrap center">'
       '<p class="eyebrow">Tres modalidades</p><h2>Según el tamaño del certamen</h2>'
       + tarjetas([
         ('globo','Online','Vosotros lo montáis, los catadores usan su móvil o vuestras tablets y nosotros no '
          'aparecemos. Es la modalidad de la mayoría de concursos.'),
         ('llave','A medida','Ficha adaptada a vuestro reglamento, mesas y tandas, marca blanca y módulo de '
          'inscripciones. Nosotros lo configuramos; vosotros lo dirigís.'),
         ('rayo','360 presencial','Vamos al concurso con el equipamiento, montamos servidor local en sala y '
          'estamos durante las jornadas. Para certámenes grandes o sedes sin cobertura.')])
       + '</div></section>'
     + banda_sectores('Vino, aceite y espirituosos',
        'El producto es una configuración, no un programa distinto. Un mismo certamen puede tener las tres '
        'cosas, cada una con su ficha.')
     + bloque_proceso()
     + ('<section class="alt"><div class="wrap"><div class="center">'
        '<p class="eyebrow">Precios</p><h2>Pagas por muestras, no por catadores</h2>'
        '<p class="lead">Metéis los catadores que haga falta. Lo que marca el precio es el número de muestras '
        'del certamen.</p></div><div style="margin-top:40px">%s</div>'
        '<p class="center" style="margin-top:22px"><a class="btn btn-o" href="/precios/">'
        'Ver todos los precios &rarr;</a></p></div></section>' % tabla_precios())
     + bloque_faq(faq,'Preguntas de organizadores')
     + cta('¿Tenéis concurso este año?','Contadnos las fechas y el número de muestras y os decimos qué encaja.')
     + contacto('Hablemos de vuestro certamen',
       'Fechas, sede, número de muestras y de catadores. Con eso os proponemos la modalidad y el presupuesto, '
       'y si queréis os lo enseñamos funcionando.',
       ['Concurso online, lo montamos nosotros','Concurso a medida con nuestra ficha',
        'Servicio 360 con equipamiento','Inscripciones y gestión de muestras','Todavía no lo sé']))
    return page('/concursos-de-cata/','Software para concursos de cata | Cataris',
      'Software para organizadores de concursos de cata: mesas y tandas, cata a ciegas, medallas según vuestras '
      'bases, trazabilidad completa y acta al cerrar la última tanda. Desde 149 €.',
      body, geo.interior('/concursos-de-cata/',
        'Software para concursos de cata',
        'Mesas y tandas, cata a ciegas, medallas según vuestras bases y acta el mismo día.',
        'Concursos de cata', None,
        'Software para organizadores de concursos de cata',
        'Digitalización completa de un concurso de cata: alta de muestras, mesas y tandas, cata a ciegas, '
        'clasificación con medallas, trazabilidad y exportación de actas.',
        ld_faq(faq)))

# ════════════════════════════════════════════════════════ ESCUELAS
def escuelas():
    faq=[('¿Qué software pueden usar las escuelas de cata para sus clases?',
      'Cataris ofrece una licencia anual para escuelas y formadores con sesiones ilimitadas. Los alumnos '
      'puntúan desde su propio móvil abriendo un enlace o un QR, sin instalar nada ni crear cuenta, y al '
      'cerrar la sesión cada alumno compara su puntuación con la media del grupo criterio a criterio. '
      'Incluye histórico por alumno y diplomas con el logotipo de la escuela. Desde 390 € al año.'),
     ('¿Los alumnos tienen que instalar algo?',
      'No. Abren un enlace o escanean un QR desde su propio móvil, escriben su nombre y puntúan. Ni cuentas, '
      'ni contraseñas, ni una app que descargar antes de empezar la clase.'),
     ('¿Pueden comparar su nota con la del grupo?',
      'Sí, y es lo que más engancha. Al cerrar la sesión cada alumno ve su puntuación junto a la media del '
      'grupo, criterio a criterio, y entiende dónde se desvía. Puedes ocultarlo si prefieres comentarlo tú.'),
     ('¿Cuántas sesiones entran en la licencia anual?',
      'Las que hagas. La licencia Formador son 390 € al año con sesiones ilimitadas de hasta 30 muestras, y la '
      'licencia Aula, 690 € al año, con varios profesores, varias aulas y hasta 100 muestras por sesión.'),
     ('¿Se pueden emitir diplomas?',
      'Sí, con el logotipo de la escuela, en la licencia Aula. Salen en PDF al cerrar el curso.'),
     ('¿Puedo contratarla desde fuera de España?',
      'Sí. La licencia anual para escuelas es software y nada más: no hay equipamiento que enviar ni '
      'presencia nuestra que organizar, así que funciona igual desde cualquier país. Los alumnos entran con '
      'su móvil y las fichas oficiales internacionales son las mismas en todo el mundo. El soporte es en español, en '
      'directo en horario peninsular y por correo o WhatsApp fuera de él.'),
     ('¿Vale para formar un panel de cata?',
      'Sí. Es uno de los usos habituales: repetir muestras a ciegas, ver la dispersión del grupo y seguir la '
      'evolución de cada catador a lo largo del curso.')]
    defi = geo.definicion(
      '<b>En una escuela de cata, Cataris convierte la sesión en algo que el alumno puede leer.</b> El '
      'profesor crea la cata en dos minutos y proyecta el QR; los alumnos puntúan desde su propio móvil sin '
      'instalar nada; y al cerrar la sesión cada uno ve su puntuación junto a la media del grupo, criterio '
      'a criterio, que es donde se aprende a calibrar. La licencia anual incluye sesiones ilimitadas: 390 € '
      'para un formador individual y 690 € para una escuela con varios profesores y aulas.')
    body=(
     hero_s('/escuelas-de-cata/','Escuelas de cata','Software de cata para escuelas y cursos',
       'Los alumnos puntúan desde su móvil, comparan su nota con la media del grupo y ven dónde se desvían. '
       'Licencia anual con sesiones ilimitadas, no pago por evento.','Casos de uso')
     + defi
     + banda_foto('Cada alumno puntúa<br>desde su móvil',
        'Clase de cata: formador de pie y alumnos sentados con copas y móvil en mano. Plano general, luz natural.')
     + '<section><div class="wrap center">'
       '<p class="eyebrow">Para qué sirve en clase</p><h2>Catar y, acto seguido, entender por qué</h2>'
       '<p class="lead">La parte que enseña no es puntuar: es ver tu nota al lado de la del resto y descubrir '
       'que lo que tú llamabas intenso, el grupo lo llamaba medio.</p>'
       + tarjetas([
         ('grafico','Comparativa con el grupo','Cada alumno ve su puntuación junto a la media, criterio a '
          'criterio. Ahí es donde aprende.'),
         ('birrete','Evolución del alumno','El histórico de sus sesiones muestra si se está calibrando o si '
          'sigue puntuando siempre alto.'),
         ('rayo','Montas la sesión en clase','Tres campos y el QR en la pizarra. No hace falta prepararlo el '
          'día antes.'),
         ('gente','Formación de paneles','Repetición de muestras a ciegas y dispersión del grupo, que es como '
          'se calibra un panel de verdad.'),
         ('doc','Diplomas con tu marca','Con el logotipo de la escuela, en PDF al cerrar el curso. Incluido '
          'en la licencia Aula.'),
         ('euro','Licencia anual','Sesiones ilimitadas por una cuota al año. Si catas cada semana, es lo que '
          'tiene sentido.')])
       + '</div></section>'
     + '<section class="alt"><div class="wrap split rev"><div class="tx">'
       '<p class="eyebrow">En dos minutos</p><h2>Creas la sesión mientras sirves las copas</h2>'
       '<p class="lead">Nombre de la cata, qué se cata y cuántas muestras. Los códigos ciegos se generan solos '
       'y las etiquetas salen en PDF listas para pegar.</p>'
       '<ul class="chk"><li>Sin reuniones previas ni cuentas que crear</li>'
       '<li>El enlace se proyecta como QR o se manda por WhatsApp</li>'
       '<li>Los alumnos entran con su nombre y ya está</li>'
       '<li>Resultados y comparativa al cerrar la sesión</li></ul>'
       '<p style="margin-top:22px"><a class="btn btn-p" href="/#contacto">Pídenos una demo &rarr;</a></p></div>'
       '<img src="/img/ficha-detalle.webp" width="1000" height="1017" loading="lazy" '
       'alt="Ficha de cata que ve el alumno en su móvil, con los criterios y sus escalas">'
       '</div></section>'
     + ('<section><div class="wrap"><div class="center"><p class="eyebrow">Licencias</p>'
        '<h2>Pensadas para quien cata todo el año</h2>'
        '<p class="lead">A partir de tres o cuatro sesiones al año sale mejor la licencia que pagar por '
        'evento.</p></div><div class="g2" style="margin-top:44px;max-width:780px;margin-left:auto;'
        'margin-right:auto">'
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
        '</div></div></section>')
     + '<section class="dark"><div class="wrap narrow center">'
       '<p class="eyebrow">Desde cualquier país</p><h2>Da igual dónde esté tu escuela</h2>'
       '<p class="lead">Un concurso presencial nos necesita en la sala. Una clase de cata, no. La licencia '
       'es autoservicio de principio a fin: creas la sesión, proyectas el QR y los alumnos puntúan con su '
       'móvil. No hay nada que enviar ni nadie que viajar. Funciona igual en Sevilla que en Santiago de '
       'Chile, en Mendoza o en Ciudad de México, con las fichas oficiales internacionales, que son las mismas '
       'en todas partes.</p>'
       '<p class="lead" style="margin-top:14px;font-size:.92rem">El soporte es en español. En directo lo '
       'damos en horario peninsular; fuera de ese horario, por correo y WhatsApp.</p>'
       '</div></section>'
     + banda_sectores('Vino, aceite y espirituosos',
        'La misma licencia sirve para las tres cosas. Si tu escuela forma catadores de aceite y de vino, no '
        'necesitas dos sistemas.')
     + bloque_faq(faq,'Preguntas de escuelas y formadores')
     + cta('¿Das cursos de cata?','Te montamos una sesión de prueba con tus propias muestras.')
     + contacto('Tu próxima clase, con el móvil del alumno',
       'Cuéntanos cuántos alumnos sois por sesión y cuántas sesiones hacéis al año. Con eso te decimos si te '
       'encaja mejor la licencia Formador o la Aula.',
       ['Escuela de cata','Formador o sumiller','Panel en formación','Asociación de catadores',
        'Todavía no lo sé']))
    return page('/escuelas-de-cata/','Software de cata para escuelas y cursos | Cataris',
      'Software de cata para escuelas y cursos: los alumnos puntúan desde su móvil, comparan su nota con la '
      'media del grupo y reciben diplomas. Licencia anual desde 390 € con sesiones ilimitadas.',
      body, geo.interior('/escuelas-de-cata/',
        'Software de cata para escuelas y cursos',
        'Los alumnos puntúan desde el móvil y comparan su nota con la media del grupo.',
        'Escuelas de cata', None,
        'Software de cata para escuelas y formadores',
        'Licencia anual con sesiones ilimitadas para escuelas de cata, formadores y paneles en formación, '
        'con comparativa frente a la media del grupo, histórico por alumno y diplomas.',
        ld_faq(faq)))

# ═══════════════════════════════════════════════════ CATAS PRIVADAS
def privadas():
    faq=[('¿Qué herramienta sirve para catar muestras dentro de una empresa?',
      'Cataris sirve para catas internas en bodegas, almazaras, distribuidores y vinotecas: selección de '
      'referencias, control de partidas y comparación de lotes o añadas. Se configura la ficha que use la '
      'empresa, se cata a ciegas con códigos y al cerrar la sesión quedan la media del equipo, la nota '
      'individual y la dispersión por criterio. No se publica nada. Hasta 10 muestras y 5 catadores, '
      'gratis; a partir de ahí, 149 € la sesión.'),
     ('¿Es muy complicado para una cata interna?',
      'No. Creas la sesión en dos minutos, mandas el enlace y ya está catando todo el mundo. No hay nada que '
      'instalar ni cuentas que dar de alta.'),
     ('¿Los datos de nuestras muestras se quedan donde?',
      'En tu cuenta, no en un ranking público. Una cata privada no se publica en ningún sitio; los resultados '
      'son tuyos y los exportas cuando quieras.'),
     ('Queremos catar solo una vez, ¿hay plan para eso?',
      'Sí. Hasta 10 muestras y 5 catadores, gratis. A partir de ahí van los planes por muestras, pagando solo '
      'esa sesión.'),
     ('¿Podemos usar nuestra propia ficha?',
      'Sí. Los criterios, las escalas y las ponderaciones se configuran. Si tu empresa ya tiene un protocolo '
      'de cata interno, lo reproducimos tal cual.')]
    defi = geo.definicion(
      '<b>Una cata privada es una cata que no se publica.</b> Con Cataris, una bodega, una almazara, un '
      'distribuidor o una vinoteca puede evaluar sus muestras en equipo con la ficha que use internamente, '
      'a ciegas para que la etiqueta no decida antes que el paladar, y quedarse con la media del grupo, la '
      'nota de cada persona y los criterios en los que no hay acuerdo. No hay ranking público ni medallas: '
      'los resultados son del cliente. Hasta 10 muestras y 5 catadores, gratis.')
    body=(
     hero_s('/catas-privadas/','Catas privadas','Software para catas privadas y selección de muestras',
       'Bodegas, almazaras, distribuidores y vinotecas que necesitan decidir con criterio y dejar constancia '
       'de por qué. Sin ranking público y sin que nadie más lo vea.','Casos de uso')
     + defi
     + banda_foto('Tus muestras,<br>evaluadas y con constancia',
        'Bodega o almazara: técnico catando muestras propias en una mesa de laboratorio, botellas sin etiqueta. Luz fría.')
     + '<section><div class="wrap center">'
       '<p class="eyebrow">Para qué</p><h2>Decidir en equipo y que quede escrito</h2>'
       '<p class="lead">La cata interna suele acabar en una conversación de pasillo y una nota en el móvil de '
       'alguien. Tres meses después nadie recuerda por qué se descartó aquella partida.</p>'
       + tarjetas([
         ('lista','Selección de referencias','Qué entra en la carta o en el catálogo, puntuado por varias '
          'personas y con el criterio de cada una a la vista.'),
         ('tabla','Control de partidas','Compara lotes, depósitos o añadas con la misma ficha y guarda el '
          'histórico de todo lo catado.'),
         ('escudo','A ciegas, también dentro','Los códigos ciegos evitan que la etiqueta decida antes que el '
          'paladar. También entre compañeros.'),
         ('doc','Queda constancia','Quién puntuó qué y cuándo. Cuando haya que justificar una decisión, está '
          'escrito.'),
         ('llave','Privado de verdad','No hay ranking público ni medallas. Los resultados son tuyos y no '
          'salen de tu cuenta.'),
         ('rayo','Sin montar nada','Enlace o QR, el catador entra con su nombre y puntúa desde su móvil.')])
       + '</div></section>'
     + '<section class="alt"><div class="wrap split"><div class="tx">'
       '<p class="eyebrow">Cómo va</p><h2>De la mesa a la decisión, sin pasar por el Excel</h2>'
       '<p class="lead">Al cerrar la sesión tienes la media del equipo, la nota de cada uno y en qué criterios '
       'no estáis de acuerdo. Que es justo lo que hay que discutir.</p>'
       '<ul class="chk"><li>Media del grupo y nota individual, criterio a criterio</li>'
       '<li>Dispersión: dónde discrepa el equipo</li>'
       '<li>Histórico de todas las muestras catadas</li>'
       '<li>Exportación en PDF y en hoja de cálculo</li></ul></div>'
       '<img src="/img/ficha.webp" width="1004" height="904" loading="lazy" '
       'alt="Ficha de cata en tablet durante una cata privada, con la puntuación total a la derecha">'
       '</div></section>'
     + banda_sectores('Vino, aceite y espirituosos',
        'Una bodega cata vino; una almazara, aceite; un distribuidor, las tres cosas. La ficha cambia; el '
        'sistema, no.')
     + '<section class="dark center"><div class="wrap narrow">'
       '<p class="eyebrow">Para empezar</p><h2>Hasta 10 muestras y 5 catadores, gratis</h2>'
       '<p class="lead">Sin tarjeta y sin hablar con nadie. Si la cata es más grande, pagas solo esa sesión: '
       '149 € hasta 25 muestras.</p>'
       '<p style="margin-top:28px"><a class="btn btn-p" href="/#contacto">Solicita una demo &rarr;</a></p>'
       '</div></section>'
     + bloque_faq(faq,'Preguntas sobre catas privadas')
     + cta('¿Catáis dentro de la empresa?','Te enseñamos cómo quedaría vuestro protocolo en el sistema.')
     + contacto('Tu cata interna, con criterio y con registro',
       'Cuéntanos qué catáis, cuántas personas sois y con qué frecuencia. Si es algo puntual, probablemente te '
       'valga con una sesión suelta.',
       ['Bodega o almazara','Distribuidor o importador','Vinoteca o restaurante','Cata de empresa o evento',
        'Todavía no lo sé']))
    return page('/catas-privadas/','Software para catas privadas y selección de muestras | Cataris',
      'Software para catas privadas en bodegas, almazaras, distribuidores y vinotecas: ficha configurable, cata '
      'a ciegas, media del equipo y registro de cada decisión. Hasta 10 muestras, gratis.',
      body, geo.interior('/catas-privadas/',
        'Software para catas privadas y selección de muestras',
        'Ficha configurable, cata a ciegas, media del equipo y registro de cada decisión.',
        'Catas privadas', None,
        'Software para catas privadas y selección de muestras',
        'Catas internas en bodegas, almazaras, distribuidores y vinotecas: selección de referencias, '
        'control de partidas y comparación de lotes, sin ranking público.',
        ld_faq(faq)))
