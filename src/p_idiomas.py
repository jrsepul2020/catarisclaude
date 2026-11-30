# -*- coding: utf-8 -*-
"""Páginas mínimas reales en inglés y portugués.
   Deliberadamente cortas: no abrimos embudo comercial que no se pueda atender.
   El formulario y el contacto son reales."""
from layout import page, contacto
from bloques import cab, intro, destacado, lista, fcard, pasos, banda, relacionados
import geo

YA = [
 ('Works on any device.', 'Phone, tablet and computer — iPhone and Android.'),
 ('Configurable tasting sheet.', 'Criteria, scales and weightings to match how you taste.'),
 ('Notes and history.', 'Digital scores, tasting notes, history and a sensory profile per sample.'),
]
YA_PT = [
 ('Em qualquer dispositivo.', 'Telemóvel, tablet e computador — iPhone e Android.'),
 ('Ficha configurável.', 'Critérios, escalas e ponderações à medida da vossa prova.'),
 ('Notas e histórico.', 'Pontuações digitais, notas de prova, histórico e perfil sensorial de cada amostra.'),
]


def en():
    body = (
        cab(None, 'Professional tasting software · Seville',
            'Cataris — professional tasting software',
            'A digital solution to taste, score, evaluate and rank products. Adaptable from a private tasting '
            'to a professional competition. Works on phone, tablet and computer.',
            cta=('#contacto', 'Get in touch'), k='hero',
            home=('Home', '/en/'))
        + intro('What it is', 'One tasting app, adapted to each project',
                ['Cataris is tasting software for competitions, schools, wineries, olive-oil panels and '
                 'private events. Wine, extra virgin olive oil, spirits and other products — what changes '
                 'is the tasting sheet.',
                 'We do not claim every feature for every use case. Tell us what you taste and we will say '
                 'what fits.'], sid='como-funciona')
        + destacado('What already exists', 'The current base of the application', YA)
        + lista('Solutions', 'Adapted to each type of tasting',
                'Competitions, schools, producers, olive-oil panels and private tastings.',
                [fcard('trofeo', 'Tasting competitions',
                       'Blind tasting, digital scoring for the jury and ordered results.', k='concursos'),
                 fcard('birrete', 'Tasting schools',
                       'Each student keeps a record of what they taste during the course.', k='escuelas'),
                 fcard('bodega', 'Wineries and producers',
                       'Internal tasting records for batches, tanks and vintages.', k='bodegas'),
                 fcard('oliva', 'Olive oil panels',
                       'Attributes, defects and campaign history in one place.', k='aove'),
                 fcard('privado', 'Private tastings',
                       'Guests score from their phone and leave with a real tasting sheet.', k='party'),
                 fcard('diamante', 'On-site system',
                       'Full setup for multi-day competitions: equipment, network and technical presence.',
                       k='sala')], sid='soluciones')
        + banda('From Seville, Spain', 'sala', eyebrow='Cataris')
        + pasos('How we start', 'From your enquiry to a proposal', [
            ('Tell us your tasting', 'Product, number of samples or guests, and what you need.'),
            ('We review the fit', 'Against the tasting software that already exists.'),
            ('We send a proposal', 'More information and conditions for your case.')])
        + contacto('What tasting are you planning?',
                   'Competitions, schools, wineries, olive-oil panels or private events. Write in English; '
                   'we reply from Seville.', lang='en')
    )
    ld = geo.grafo(geo.org(), geo.sw('en'),
                   geo.web('/en/', 'Cataris — professional tasting software',
                           'Tasting software for competitions, schools, wineries and private events.',
                           [('Home', '/en/')], 'en'))
    return page('/en/', 'Cataris | Professional tasting software',
                'Professional tasting software from Seville, Spain. Score, evaluate and record tasting notes '
                'on phone, tablet and computer.', body, ld, '/img/og/hero-home.jpg', lang='en')


def pt():
    body = (
        cab(None, 'Software profissional de prova · Sevilha',
            'Cataris — software profissional de prova',
            'A solução digital para provar, pontuar, avaliar e classificar produtos. Adaptável desde uma '
            'prova privada até um concurso profissional. Funciona no telemóvel, no tablet e no computador.',
            cta=('#contacto', 'Pedir informação'), k='hero',
            home=('Início', '/pt/'))
        + intro('O que é', 'Uma aplicação de prova, adaptada a cada projeto',
                ['O Cataris é software de prova para concursos, escolas, adegas, painéis de azeite e '
                 'provas privadas. Vinho, azeite virgem extra, bebidas espirituosas e outros produtos — '
                 'o que muda é a ficha.',
                 'Não afirmamos que todas as funções estejam disponíveis em todas as modalidades. Conte-nos '
                 'o que prova e dizemos o que encaixa.'])
        + destacado('O que já existe', 'A base actual da aplicação', YA_PT)
        + lista('Soluções', 'Adaptadas a cada tipo de prova',
                'Concursos, escolas, produtores, painéis de azeite e provas privadas.',
                [fcard('trofeo', 'Concursos de prova',
                       'Prova às cegas, pontuação digital do júri e resultados ordenados.',
                       link=('/pt/concursos-de-vinhos/', 'Ver concursos'), k='concursos'),
                 fcard('birrete', 'Escolas de prova',
                       'Cada aluno guarda o registo do que prova durante o curso.',
                       link=('/pt/escolas-de-prova/', 'Ver escolas'), k='escuelas'),
                 fcard('bodega', 'Adegas e produtores',
                       'Registo interno de provas de lotes, depósitos e colheitas.', k='bodegas'),
                 fcard('oliva', 'Painéis de azeite',
                       'Atributos, defeitos e histórico de campanha num só sítio.', k='aove'),
                 fcard('privado', 'Provas privadas',
                       'Os convidados pontuam no telemóvel e levam uma ficha real.', k='party'),
                 fcard('diamante', 'Sistema presencial',
                       'Montagem completa para certames de vários dias, com presença técnica.', k='sala')])
        + banda('Com experiência em Lisboa', 'sala', eyebrow='Cataris')
        + pasos('Como começamos', 'Do pedido à proposta', [
            ('Conta-nos a prova', 'Produto, número de amostras ou convidados e o que precisa.'),
            ('Vemos o que encaixa', 'Com a base de software de prova que já existe.'),
            ('Enviamos a proposta', 'Mais informação e condições para o seu caso.')])
        + contacto('Que prova quer organizar?',
                   'Concurso, escola, adega, painel de azeite ou prova privada. Escreva em português; '
                   'respondemos a partir de Sevilha. Também prestamos serviço presencial em Portugal.',
                   lang='pt')
    )
    ld = geo.grafo(geo.org(), geo.sw('pt'),
                   geo.web('/pt/', 'Cataris — software profissional de prova',
                           'Software de prova para concursos, escolas, adegas e provas privadas.',
                           [('Início', '/pt/')], 'pt'))
    return page('/pt/', 'Cataris | Software profissional de prova',
                'Software profissional de prova. Pontuar, avaliar e registar notas de prova no telemóvel, '
                'tablet e computador. Serviço presencial em Portugal.',
                body, ld, '/img/og/hero-home.jpg', lang='pt')


def pt_concursos():
    body = (
        cab([('Concursos de vinhos', None)], 'Concursos',
            'Software para concursos de prova',
            'Um concurso não falha na prova: falha no que vem a seguir. Ajudamos a planear a parte digital '
            'do vosso certame.',
            cta=('#contacto', 'Pedir informação'), k='concursos',
            home=('Início', '/pt/'))
        + intro('O que costuma acontecer', 'O difícil começa quando a prova acaba',
                ['As fichas em papel passam para uma folha de cálculo que demora dias e deixa falhas quando '
                 'chega uma reclamação.',
                 'Com software de prova, a pontuação fica registada no momento e a organização trabalha com '
                 'dados ordenados.'])
        + destacado('O que já existe', 'A base da aplicação de prova', YA_PT)
        + lista('O que se pode planear', 'Software de prova para o vosso concurso',
                'Cada caso estuda-se à parte. Isto é o que se pode planear convosco.',
                [fcard('escudo', 'Prova às cegas', 'Códigos e etiquetas para as amostras.', k='copas'),
                 fcard('tablet', 'Pontuação digital', 'O júri pontua no tablet ou no telemóvel.', k='app'),
                 fcard('doc', 'Ficha segundo as bases', 'Uma ficha adaptada às regras do concurso.', k='ficha'),
                 fcard('medalla', 'Resultados', 'Saída de resultados e documentos do certame.', k='muestras')])
        + pasos('Como começamos', 'Do pedido à proposta', [
            ('Conta-nos o concurso', 'Datas, sede e número aproximado de amostras.'),
            ('Vemos o que encaixa', 'Com a base de software que já existe.'),
            ('Enviamos a proposta', 'Mais informação e condições.')])
        + contacto('Organiza um concurso de prova?',
                   'Diga-nos o produto, as datas e o número de amostras. Respondemos com mais informação.',
                   lang='pt')
    )
    ld = geo.grafo(geo.org(), geo.sw('pt'),
                   geo.web('/pt/concursos-de-vinhos/', 'Software para concursos de prova',
                           'Software de prova para concursos de vinhos e outros produtos.',
                           [('Início', '/pt/'), ('Concursos', '/pt/concursos-de-vinhos/')], 'pt'))
    return page('/pt/concursos-de-vinhos/', 'Software para concursos de prova | Cataris',
                'Software para concursos de prova: pontuação digital do júri, fichas configuráveis e '
                'resultados ordenados.', body, ld, '/img/og/concursos.jpg', lang='pt')


def pt_escolas():
    body = (
        cab([('Escolas de prova', None)], 'Escolas',
            'Cataris para escolas e cursos de prova',
            'Numa aula diz-se muito e fica escrito pouco. Uma aplicação de prova para cada aluno guardar '
            'o que prova.',
            cta=('#contacto', 'Pedir informação'), k='escuelas',
            home=('Início', '/pt/'))
        + intro('O que costuma acontecer', 'O aluno aprende, mas não leva registo',
                ['Num curso de prova experimentam-se muitas amostras. No fim, o aluno não tem um registo '
                 'claro do que provou.',
                 'Com uma aplicação de prova, cada sessão fica guardada e o aluno pode rever a evolução '
                 'durante o curso.'])
        + destacado('O que já existe', 'A base da aplicação de prova', YA_PT)
        + lista('O que se pode planear', 'Uma aplicação de prova para os vossos cursos',
                'Cada curso estuda-se à parte.',
                [fcard('lista', 'Histórico do aluno', 'O histórico de cada aluno durante o curso.', k='app'),
                 fcard('doc', 'A vossa ficha', 'A ficha da escola, não uma genérica.', k='ficha'),
                 fcard('nariz', 'Perfil sensorial', 'Perfil organolético de cada amostra.', k='copas'),
                 fcard('birrete', 'Acompanhamento', 'A forma de seguimento estuda-se segundo o curso.',
                       k='escuelas')])
        + pasos('Como começamos', 'Do pedido à proposta', [
            ('Conta-nos o curso', 'Quantos alunos, que produto e com que frequência.'),
            ('Vemos o que encaixa', 'Com a base de software que já existe.'),
            ('Enviamos a proposta', 'Mais informação e condições.')])
        + contacto('Dá cursos de prova?',
                   'Conte-nos como trabalham agora e o que querem registar. Respondemos com mais informação.',
                   lang='pt')
    )
    ld = geo.grafo(geo.org(), geo.sw('pt'),
                   geo.web('/pt/escolas-de-prova/', 'Cataris para escolas de prova',
                           'Aplicação de prova para escolas e cursos.',
                           [('Início', '/pt/'), ('Escolas', '/pt/escolas-de-prova/')], 'pt'))
    return page('/pt/escolas-de-prova/', 'Cataris para escolas e cursos de prova | Cataris',
                'Aplicação de prova para escolas e cursos: histórico por aluno, ficha própria e notas de prova.',
                body, ld, '/img/og/escuelas.jpg', lang='pt')


def pt_precos():
    body = (
        cab([('Condições', None)], 'Condições',
            'Mais informação e condições',
            'Cada caso estuda-se à parte. Se procura software, serviço presencial ou apoio técnico, '
            'explicamos como o encarar e em que condições.',
            cta=('#contacto', 'Pedir informação'), k='copas',
            home=('Início', '/pt/'))
        + intro('Antes de falar de preço', 'Não publicamos tarifas fechadas',
                ['Não faz sentido dar um preço sem conhecer o caso. Uma aula de dez alunos e um certame '
                 'de vários dias não se parecem em nada.',
                 'Por isso cada proposta prepara-se a partir do que nos conta.'])
        + destacado('O que precisamos de saber', 'Com isto orientamo-lo', [
            ('Produto.', 'Vinho, azeite, bebidas espirituosas ou outro produto.'),
            ('Volume.', 'Número aproximado de amostras e de provadores.'),
            ('Frequência e local.', 'Se é pontual ou contínuo, e onde se faz.'),
        ])
        + lista('O que fazemos', 'Três formas de trabalhar com o Cataris',
                'Pode pedir uma só ou combiná-las.',
                [fcard('tablet', 'Software de prova', 'A aplicação de prova com a vossa ficha.',
                       ('/app-para-cata-de-vinos/', 'Ver a app'), 'app'),
                 fcard('diamante', 'Cataris Suite 360', 'Sistema presencial para certames de vários dias.',
                       ('/cataris-suite-360/', 'Ver Suite 360'), 'sala'),
                 fcard('llave', 'Serviços para concursos', 'Inscrições, fotografia, cartazaria e web.',
                       ('/servicios-concursos-de-cata/', 'Ver serviços'), 'muestras')])
        + pasos('Como começamos', 'Do pedido à proposta', [
            ('Conta-nos a prova', 'Tipo de prova, produto e volume aproximado.'),
            ('Vemos o que encaixa', 'Com a base de software que já existe.'),
            ('Enviamos a proposta', 'Mais informação e condições.')])
        + contacto('Conte-nos o seu caso',
                   'Respondemos com mais informação e condições segundo o que precisa.', lang='pt')
    )
    ld = geo.grafo(geo.org(),
                   geo.web('/pt/precos/', 'Mais informação e condições',
                           'Informação e condições do Cataris segundo cada caso.',
                           [('Início', '/pt/'), ('Condições', '/pt/precos/')], 'pt'))
    return page('/pt/precos/', 'Mais informação e condições | Cataris',
                'Informação geral e condições do Cataris segundo o caso. Sem tarifas fechadas.',
                body, ld, '/img/og/copas.jpg', lang='pt')
