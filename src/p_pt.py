# -*- coding: utf-8 -*-
"""Versão portuguesa. Português europeu e vocabulário do sector em Portugal:
   prova, provadores, escanções, amostras, séries, ficha de prova."""
import json
from base import *
import geo
from layout import WGL, CAR

PAGS_PT = [('Início', '/pt/'), ('Concursos de vinhos', '/pt/concursos-de-vinhos/'),
           ('Escolas de prova', '/pt/escolas-de-prova/'), ('Preços', '/pt/precos/')]

def brand_pt(h='/pt/'):
    return ('<a class="brand" href="%s"><svg class="mk" viewBox="0 0 100 100" aria-hidden="true">%s</svg>'
            '<span><b>CATARIS</b><small>SOFTWARE DE PROVA</small></span></a>') % (h, MARK)

def nav_pt(cur):
    def mk(u): return ' aria-current="page"' if u == cur else ''
    li = ''.join('<li><a href="%s"%s>%s</a></li>' % (u, mk(u), n) for n, u in PAGS_PT)
    return ('<header><div class="wrap"><nav class="nav" id="nav" aria-label="Principal">%s'
      '<ul class="menu">%s'
      '<li><a href="/demo/">Experimentar</a></li>'
      '<li><a href="/" class="lang" lang="es">ES</a></li>'
      '<li><a href="/en/" class="lang" lang="en">EN</a></li>'
      '</ul>'
      '<a class="btn btn-p btn-sm" href="#contacto">Pedir uma demonstração &rarr;</a>'
      '<button class="burger" id="burger" type="button" aria-label="Menu" aria-expanded="false">'
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
      '<path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
      '</nav></div></header>') % (brand_pt(), li)

def footer_pt():
    li = ''.join('<li><a href="%s">%s</a></li>' % (u, n) for n, u in PAGS_PT)
    return ('<footer><div class="wrap"><div class="fcols">'
     '<div class="fbrand">%s<p style="margin:0">Software para concursos e painéis de prova de vinho, '
     'azeite virgem extra e bebidas espirituosas.</p></div>'
     '<div><h4>Cataris</h4><ul>%s<li><a href="/demo/">Experimentar</a></li></ul></div>'
     '<div><h4>Outros idiomas</h4><ul><li><a href="/">Español</a></li>'
     '<li><a href="/en/">English</a></li></ul></div>'
     '<div><h4>Contacto</h4><ul><li><a href="mailto:%s">%s</a></li>'
     '<li><a href="tel:%s">+34 %s</a></li>'
     '<li><a href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp</a></li>'
     '<li>Sevilha, Espanha</li></ul></div></div>'
     '<div class="fbot"><span>&copy; <span id="y">2026</span> Cataris</span>'
     '<span><a href="/aviso-legal.html">Aviso legal</a><a href="/privacidad.html">Privacidade</a></span>'
     '</div></div></footer>'
     '<a class="wa" href="https://wa.me/%s?text=%s" target="_blank" rel="noopener" aria-label="WhatsApp">%s</a>'
     ) % (brand_pt(), li, MAIL, MAIL, TELR, TEL, WA, WA,
          'Ol%C3%A1%2C%20tenho%20interesse%20no%20Cataris.', WGL)

def contacto_pt(titulo, lead, opcoes):
    ops = ''.join('<option>%s</option>' % o for o in opcoes)
    return ('<section id="contacto" class="dark"><div class="wrap cform">'
     '<div><p class="eyebrow">Falemos</p><h2>%s</h2><p class="lead">%s</p>'
     '<div class="cdir" style="margin-top:30px">'
     '<p><b>Correio</b><a href="mailto:%s">%s</a></p>'
     '<p><b>Telefone</b><a href="tel:%s">+34 %s</a></p>'
     '<p><b>WhatsApp</b><a href="https://wa.me/%s?text=%s" target="_blank" rel="noopener">'
     'Escreva-nos por WhatsApp</a></p></div></div>'
     '<form id="f"><div class="f2">'
     '<div><label for="n">Nome</label><input id="n" name="nombre" autocomplete="name" required></div>'
     '<div><label for="o">Concurso ou organização</label><input id="o" name="organizacion" '
     'autocomplete="organization"></div></div>'
     '<div class="f2">'
     '<div><label for="m">Amostras previstas</label><input id="m" name="muestras" type="number" min="1" '
     'placeholder="Ex. 150"></div>'
     '<div><label for="c">Provadores</label><input id="c" name="catadores" type="number" min="1" '
     'placeholder="Ex. 20"></div></div>'
     '<div class="f2">'
     '<div><label for="e">Correio eletrónico</label><input id="e" name="correo" type="email" '
     'autocomplete="email" required></div>'
     '<div><label for="t">Telefone</label><input id="t" name="telefono" type="tel" autocomplete="tel"></div>'
     '</div>'
     '<label for="mo">O que precisa</label><select id="mo" name="interes">%s</select>'
     '<label for="d">Conte-nos mais</label>'
     '<textarea id="d" name="mensaje" placeholder="Produto, datas, local, número de dias de prova…">'
     '</textarea>'
     '<label class="consent"><input type="checkbox" id="ok" required> Li e aceito a '
     '<a href="/privacidad.html" target="_blank">política de privacidade</a>.</label>'
     '<button class="btn btn-p" type="submit" style="width:100%%">Enviar pedido &rarr;</button>'
     '<p id="fmsg" class="form-msg" hidden></p></form>'
     '</div></section>') % (titulo, lead, MAIL, MAIL, TELR, TEL, WA,
                            'Ol%C3%A1%2C%20tenho%20interesse%20no%20Cataris.', ops)

def cta_pt(t, s):
    return ('<section class="wine center" style="padding:62px 0"><div class="wrap">'
      '<h2 style="margin-bottom:.3em">%s</h2><p class="lead center" style="margin-bottom:26px">%s</p>'
      '<a class="btn btn-w" href="#contacto">Pedir uma demonstração &rarr;</a></div></section>') % (t, s)

def faq_pt(items, titulo='Perguntas frequentes'):
    d = ''.join('<details%s><summary>%s</summary><p>%s</p></details>'
                % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(items))
    return ('<section class="alt"><div class="wrap narrow"><div class="center">'
      '<p class="eyebrow">Dúvidas</p><h2>%s</h2></div>'
      '<div style="margin-top:34px">%s</div></div></section>') % (titulo, d)

def ld_faq_pt(items):
    return {"@type": "FAQPage", "mainEntity": [
      {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def page_pt(url, title, desc, body, jsonld=None):
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)) if jsonld else ''
    return ('<!DOCTYPE html>\n<html lang="pt-PT"><head>\n'
     '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
     '<title>%s</title>\n<meta name="description" content="%s">\n'
     '<link rel="canonical" href="%s%s">\n%s'
     '<link rel="icon" href="data:image/svg+xml;base64,%s">\n'
     '<meta name="theme-color" content="#14141A">\n'
     '<meta property="og:type" content="website"><meta property="og:url" content="%s%s">\n'
     '<meta property="og:site_name" content="Cataris"><meta property="og:locale" content="pt_PT">\n'
     '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'
     '<meta property="og:image" content="%s/img/og.jpg">\n'
     '<meta name="twitter:card" content="summary_large_image">\n'
     '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
     '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
     '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n'
     '<link rel="stylesheet" href="/css/cataris.css">\n%s\n'
     '</head><body>\n<a class="skip" href="#main">Saltar para o conteúdo</a>\n'
     '%s\n<main id="main">\n%s\n</main>\n%s\n'
     '<script src="/js/cataris.js" defer></script>\n</body></html>\n'
     ) % (title, desc, D, url, hreflang(url), FAV, D, url, title, desc, D, ld,
          nav_pt(url), body, footer_pt())


PROC_PT = [('lista','Registo de amostras<br>e categorias'),('gente','Convite aos provadores<br>por QR ou link'),
           ('movil','Prova cega<br>em tempo real'),('calc','Cálculo<br>das pontuações'),
           ('medalla','Classificação<br>e medalhas'),('desc','Exportação<br>dos resultados')]

def proc_pt():
    return ''.join('<div>%s<b>%s</b></div>' % (I[ic], t) for ic, t in PROC_PT)

PRECOS = [('free','Demonstração','Até 10','Até 5','Grátis'),
          ('','Pequeno','Até 25','Sem limite','149 €'),
          ('','Médio','Até 75','Sem limite','349 €'),
          ('','Grande','Até 200','Sem limite','690 €'),
          ('','Mais de 200 amostras','Sem limite','Sem limite','Sob orçamento')]

def tabela_precos():
    return ('<table class="tbl pr"><thead><tr><th>Concurso</th><th>Amostras</th><th>Provadores</th>'
      '<th>Preço</th></tr></thead><tbody>%s</tbody></table>'
      % ''.join('<tr%s><td data-l="Concurso">%s</td><td data-l="Amostras">%s</td>'
                '<td data-l="Provadores">%s</td><td data-l="Preço">%s</td></tr>'
                % (' class="free"' if f else '', a, b, c, d) for f, a, b, c, d in PRECOS))

# ══════════════════════════════════════════════════════════════ HOME
FAQ_HOME = [
 ('O que é o Cataris?',
  'O Cataris é um software para organizar concursos e sessões de prova cega de vinho, azeite virgem extra e '
  'bebidas espirituosas. O júri pontua a partir do telemóvel ou do tablet com a ficha de prova do regulamento, '
  'a organização acompanha cada mesa em tempo real e a classificação com as medalhas fica pronta ao fechar a '
  'última série. Funciona no navegador, sem instalar nada, e também sem ligação à internet.'),
 ('Serve para um concurso reconhecido pelo IVV?',
  'Sim. A metodologia é a habitual nos concursos certificados: prova cega, mesas com presidente, fichas por '
  'critérios ponderados e limiares de medalha definidos no regulamento. Cada pontuação fica registada com o '
  'seu provador, a sua mesa e a sua hora, pelo que o resultado é auditável se for pedido.'),
 ('Quanto custa?',
  'Um concurso até 25 amostras custa 149 €; até 75 amostras, 349 €; até 200 amostras, 690 €. Acima de 200 '
  'amostras é sob orçamento. As provas até 10 amostras e 5 provadores são gratuitas. Os provadores nunca '
  'pagam e não há limite de provadores em nenhum plano. Para quem prova todo o ano há licenças anuais a '
  'partir de 390 €. Preços sem IVA.'),
 ('Os provadores têm de instalar alguma aplicação?',
  'Não. Lêem um código QR ou abrem um link no seu próprio telemóvel, escrevem o nome e começam a pontuar. '
  'Sem conta, sem palavra-passe e sem descarregar nada. Os concursos que preferem distribuir tablets próprios '
  'também o podem fazer.'),
 ('E se a sala não tiver internet fiável?',
  'É o caso mais comum e está previsto. Nos concursos presenciais instalamos um servidor local na sala e os '
  'dispositivos trabalham contra ele. As pontuações ficam guardadas no dispositivo antes de serem enviadas, '
  'por isso uma quebra de rede não faz perder nenhuma ficha.'),
 ('Vão a Portugal?',
  'Vamos. O serviço presencial completo — equipamento, servidor local na sala e a nossa presença durante os '
  'dias de prova — prestamo-lo em Espanha e em Portugal. O Virtus, o concurso internacional para o qual '
  'trabalhamos há quatro anos, teve três edições em Lisboa.'),
 ('Podemos usar a nossa própria ficha de prova?',
  'Sim. Os critérios, as escalas, as ponderações e os limiares de medalha configuram-se segundo o regulamento '
  'de cada concurso. Vem preparada a ficha OIV de 100 pontos, que é a referência dos concursos internacionais, '
  'e a escala de 20 pontos.'),
]

def home():
    datos = [
     ('O que é', 'Software para organizar concursos e sessões de prova cega, no navegador.'),
     ('Produtos', 'Vinho, azeite virgem extra, bebidas espirituosas e qualquer produto com ficha sensorial.'),
     ('Para quem', 'Concursos, comissões vitivinícolas regionais, painéis de prova, escolas e produtores.'),
     ('Dimensão', 'A partir de 10 amostras e 5 provadores, grátis. Uma prova de 20 a 40 amostras é o caso '
                  'mais habitual.'),
     ('Preço', 'Desde 149 € por concurso, com provadores ilimitados. Licenças anuais desde 390 €.'),
     ('Dispositivos', 'Telemóvel, tablet e computador. O provador abre um link; não instala nada.'),
     ('Sem internet', 'Sim. Nos concursos presenciais instala-se um servidor local na sala.'),
     ('Presencial em', 'Espanha e Portugal, com equipamento e equipa no local.'),
     ('Apoio', 'Em português e espanhol, por correio e WhatsApp.'),
     ('Experiência', 'Quatro anos no International Awards Virtus: mais de 560 amostras, 35 provadores e 25 '
                     'tablets por edição, com três edições realizadas em Lisboa.'),
    ]
    dl = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in datos)
    body = (
    '<div class="hero"><div class="wrap"><div class="hero-grid">'
    '<div>'
      '<p class="eyebrow" style="color:var(--brand-l)">Software de prova profissional</p>'
      '<h1>Software para<br><em>concursos de vinhos</em></h1>'
      '<p class="sub"><b>O seu concurso, as suas regras.</b> Digitalize a pontuação do júri, acompanhe cada '
      'mesa em tempo real e passe das notas às medalhas sem uma única folha de cálculo.</p>'
      '<p class="sub" style="font-size:.95rem">Vinho, azeite virgem extra e bebidas espirituosas. De uma '
      'prova de vinte amostras a um certame de vários dias.</p>'
      '<div class="hero-cta"><a class="btn btn-p" href="#contacto">Pedir uma demonstração &rarr;</a>'
      '<a class="btn btn-gh" href="/demo/">Experimentar agora &rarr;</a></div>'
      '<div class="hero-feats">'
      '<div>%s<b>Telemóvel, tablet<br>e computador</b><span>Sem instalar nada</span></div>'
      '<div>%s<b>Com e sem<br>ligação à internet</b><span>Servidor local na sala</span></div>'
      '<div>%s<b>Resultados<br>auditáveis</b><span>Cada nota registada</span></div>'
      '</div>'
    '</div>'
    '<div><img class="hero-shot" src="/img/ficha.webp" width="1004" height="904" fetchpriority="high" '
      'alt="Ficha de prova do Cataris num tablet, com os critérios de vista, aroma, boca e apreciação global '
      'e a pontuação total"></div>'
    '</div></div></div>' % (I['movil'], I['wifi'], I['escudo'])

    + '<section class="def"><div class="wrap narrow"><h2 class="sr">O que é o Cataris</h2>'
      '<p class="deftx"><b>O Cataris é um software para concursos e painéis de prova</b> de vinho, azeite '
      'virgem extra e bebidas espirituosas. O júri pontua às cegas a partir do telemóvel ou do tablet com a '
      'ficha do regulamento, a organização acompanha cada mesa em tempo real e a classificação com as '
      'medalhas fica pronta ao fechar a última série, sem passar por uma folha de cálculo. É usado por '
      'concursos, comissões vitivinícolas, escolas de prova, adegas e lagares.</p></div></section>'

    + ('<section class="center"><div class="wrap"><p class="eyebrow">Do princípio ao fim</p>'
       '<h2>Todo o processo da prova,<br>numa só plataforma</h2>'
       '<div class="proc">%s</div></div></section>' % proc_pt())

    + '<section class="wine"><div class="wrap"><div class="esc-grid">'
      '<div><p class="eyebrow">Versões de utilização</p><h2>Uma ferramenta,<br>vários cenários</h2>'
      '<p class="lead">O Cataris adapta-se ao tipo de prova, à dimensão do evento e a quem o organiza. '
      'O mesmo sistema, configurado de outra maneira.</p></div>'
      '<div class="esc-cards">'
      '<a class="esc" href="/pt/concursos-de-vinhos/">%s<h3>Concursos de vinhos</h3>'
      '<p>Comissões vitivinícolas regionais, denominações de origem, associações e certames nacionais.</p>'
      '<span class="go">&rarr;</span></a>'
      '<a class="esc" href="/pt/escolas-de-prova/">%s<h3>Escolas de prova</h3>'
      '<p>Escolas de escanções, cursos, painéis em formação e associações que provam todo o ano.</p>'
      '<span class="go">&rarr;</span></a>'
      '<a class="esc" href="/pt/precos/">%s<h3>Provas privadas</h3>'
      '<p>Adegas, lagares, distribuidores e garrafeiras que avaliam as suas amostras.</p>'
      '<span class="go">&rarr;</span></a>'
      '</div></div></div></section>' % (I['trofeo'], I['birrete'], I['privado'])

    + '<section><div class="wrap split"><div class="tx">'
      '<p class="eyebrow">Para os provadores</p><h2>Uma ficha pensada para provar</h2>'
      '<p class="lead">Não é uma caixa de texto com uma nota ao lado. É a sua ficha, com os seus critérios, '
      'as suas escalas e as suas ponderações, e cabe toda num único ecrã.</p>'
      '<ul class="chk">'
      '<li>Ficha OIV de 100 pontos, escala de 20 pontos ou a sua</li>'
      '<li>Critérios, escalas e ponderações configuráveis</li>'
      '<li>Pontuação total e medalha provisória, se o regulamento o permitir</li>'
      '<li>Indicador de critérios por preencher: ninguém envia uma ficha a meio</li>'
      '<li>Prova cega a sério: o provador vê o código da amostra e mais nada</li>'
      '</ul></div>'
      '<img src="/img/ficha-detalle.webp" width="1000" height="1017" loading="lazy" '
      'alt="Pormenor da grelha de pontuação, com os blocos de vista, aroma, boca e apreciação global">'
      '</div></section>'

    + '<section class="alt"><div class="wrap split rev"><div class="tx">'
      '<p class="eyebrow">Para a organização</p><h2>Cada mesa sob controlo</h2>'
      '<p class="lead">O painel mostra o avanço real do concurso e permite resolver qualquer incidência sem '
      'sair da mesa de direção. O mesmo a partir do telemóvel, enquanto percorre a sala.</p>'
      '<ul class="chk">'
      '<li>Estado e progresso de cada mesa em tempo real</li>'
      '<li>Abertura e fecho de séries, repetições e desclassificações</li>'
      '<li>Registo de incidências e auditoria de pontuações incoerentes</li>'
      '<li>Servidor local na sala quando o local não tem cobertura</li>'
      '</ul></div>'
      '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
      'alt="Painel de gestão do Cataris com o estado em direto das mesas">'
      '</div></section>'

    + '<section class="alt" style="padding-top:0"><div class="wrap"><div class="caso">'
      '<div class="ph" style="background-image:url(\'/img/hero.webp\')"><div class="tx">'
      '<p class="eyebrow" style="color:rgba(255,255,255,.62)">Caso de sucesso</p>'
      '<h2>International<br>Awards Virtus</h2>'
      '<p>Quatro anos a digitalizar um concurso internacional de vinhos, bebidas espirituosas e azeite '
      'virgem extra, com júris de vários países. Três das suas edições realizaram-se em Lisboa.</p>'
      '<div class="nums"><div><b>560+</b><span>Amostras</span></div>'
      '<div><b>35+</b><span>Provadores</span></div><div><b>25</b><span>Tablets</span></div>'
      '<div><b>3</b><span>Dias</span></div></div>'
      '</div></div>'
      '<div class="rt"><h3>Resultados que dão confiança</h3><ul class="chk">'
      '<li>Rastreabilidade completa: cada pontuação com o seu provador, mesa e hora</li>'
      '<li>Controlo total do processo pelo presidente de mesa</li>'
      '<li>Gestão de incidências: repetir, adiar ou anular uma amostra</li>'
      '<li>Relatórios e exportação imediata ao fechar a sessão</li>'
      '<li>Testado em condições reais de sala, com a rede contra</li>'
      '</ul></div></div></div></section>'

    + ('<section><div class="wrap narrow"><h2 class="center" style="margin-bottom:34px">'
       'O Cataris num relance</h2><dl class="datos">%s</dl></div></section>' % dl)

    + ('<section class="alt"><div class="wrap"><div class="center">'
       '<p class="eyebrow">Preços</p><h2>Paga por amostras,<br>não por provadores</h2>'
       '<p class="lead">Um concurso de 30 amostras não custa o mesmo que um de 300. Os provadores nunca '
       'pagam: o cliente é quem organiza.</p></div>'
       '<div style="margin-top:42px">%s</div>'
       '<p class="center" style="margin-top:22px"><a class="btn btn-o" href="/pt/precos/">'
       'Licenças anuais e serviço presencial &rarr;</a></p></div></section>' % tabela_precos())

    + faq_pt(FAQ_HOME)
    + cta_pt('Quer ver o Cataris a funcionar?',
             'Mostramos-lhe como se adapta à sua prova, à sua escola ou ao seu concurso.')
    + contacto_pt('O seu próximo concurso pode ser muito mais simples',
        'Diga-nos quantas amostras e quantos provadores espera e propomos-lhe a configuração que encaixa. '
        'Se preferir, mostramos-lhe o sistema a funcionar numa demonstração de quinze minutos.',
        ['Concurso pontual', 'Licença anual para escola ou painel', 'Provas privadas na nossa empresa',
         'Serviço presencial com equipamento', 'Ainda não sei'])
    )
    ld = geo.grafo(geo.org(), geo.sw(),
      {"@type":"WebPage","@id":D+"/pt/#page","url":D+"/pt/","name":"Software para concursos de vinhos",
       "description":"Software para concursos e painéis de prova de vinho, azeite e bebidas espirituosas.",
       "inLanguage":"pt-PT","isPartOf":{"@id":D+"/#web"},"about":{"@id":D+"/#software"},
       "publisher":{"@id":D+"/#org"}},
      geo.howto(), ld_faq_pt(FAQ_HOME))
    return page_pt('/pt/', 'Software para concursos de vinhos | Cataris',
      'Software para concursos e painéis de prova de vinho, azeite virgem extra e bebidas espirituosas. '
      'Prova cega a partir do telemóvel, classificação e medalhas ao fechar a última série. Desde 149 €.',
      body, ld)


def hero_pt(url, eyebrow, h1, lead, crumb):
    return ('<div class="hero"><div class="wrap hero-s">'
      '<p class="crumb"><a href="/pt/">Início</a> &rsaquo; %s</p>'
      '<p class="eyebrow" style="color:var(--brand-l)">%s</p><h1>%s</h1>'
      '<p class="lead" style="margin-top:14px">%s</p>'
      '<div class="hero-cta"><a class="btn btn-p" href="#contacto">Pedir uma demonstração &rarr;</a>'
      '<a class="btn btn-gh" href="/pt/precos/">Ver preços</a></div>'
      '</div></div>') % (crumb, eyebrow, h1, lead)

def cards_pt(items):
    return '<div class="g3" style="margin-top:42px">%s</div>' % ''.join(
      '<div class="card">%s<h3>%s</h3><p>%s</p></div>' % (I[ic], t, d) for ic, t, d in items)

# ═══════════════════════════════════════════════════════ CONCURSOS
def concursos():
    faq = [
     ('Que software existe para organizar um concurso de vinhos em Portugal?',
      'O Cataris é um software para organizadores de concursos de prova. Cobre o registo das amostras, as '
      'mesas e as séries com presidente de mesa, a prova cega com códigos, o cálculo das pontuações, a '
      'classificação com medalhas segundo o regulamento e a exportação das atas. Presta-se também o serviço '
      'presencial em Portugal, com equipamento e servidor local na sala. Desde 149 € por concurso.'),
     ('Organizamos um concurso de 80 amostras. Serve?',
      'É precisamente a dimensão para a qual está pensado. Não é preciso infraestrutura: os provadores usam '
      'o seu próprio telemóvel e a organização cria a sessão em dois minutos. Um concurso até 75 amostras '
      'custa 349 €, com provadores ilimitados.'),
     ('Funciona com a ficha OIV de 100 pontos?',
      'Sim, vem preparada de origem, tal como a escala de 20 pontos. Os regulamentos dos concursos '
      'portugueses remetem com frequência, a título supletivo, para a norma da OIV sobre concursos '
      'internacionais de vinhos e bebidas espirituosas, e é essa a estrutura que o Cataris traz.'),
     ('Podemos limitar a percentagem de amostras premiadas?',
      'Sim. O limite de medalhas por categoria é um parâmetro de configuração, não um desenvolvimento à '
      'medida. Vários concursos internacionais aplicam um teto de 30 % por categoria principal e o sistema '
      'suporta-o.'),
     ('E se a sala não tiver rede?',
      'Instalamos um servidor local na sala e os dispositivos trabalham contra ele, independentemente da rede '
      'exterior. As pontuações guardam-se no dispositivo antes de serem enviadas, por isso nenhuma ficha se '
      'perde.'),
     ('Os resultados são auditáveis?',
      'Cada pontuação fica registada com o seu provador, a sua mesa e a sua hora, e as incidências ficam '
      'anotadas com quem as resolveu. Se um produtor reclamar, há com que responder.'),
    ]
    body = (
     hero_pt('/pt/concursos-de-vinhos/', 'Concursos', 'Software para concursos de vinhos',
       'Mesas e séries, prova cega, medalhas segundo o vosso regulamento e a classificação pronta ao fechar '
       'a última série. Com serviço presencial em Portugal.', 'Concursos de vinhos')
     + '<section class="def"><div class="wrap narrow"><h2 class="sr">Como funciona</h2>'
       '<p class="deftx"><b>Organizar um concurso de vinhos com o Cataris</b> consiste em registar as '
       'amostras, distribuí-las por mesas e séries e convidar o júri com um link. Cada provador pontua às '
       'cegas no seu telemóvel ou num tablet do evento; o presidente de mesa abre e fecha as séries e '
       'resolve as incidências; e ao fechar a última série já estão calculadas a classificação e as '
       'medalhas, com cada pontuação registada com o seu provador, a sua mesa e a sua hora.</p>'
       '</div></section>'
     + '<section><div class="wrap center">'
       '<p class="eyebrow">O que resolve</p><h2>O concurso corre bem; a contagem, assim-assim</h2>'
       '<p class="lead">A prova está resolvida: o júri sabe provar. O que encrava é sempre o que vem depois, '
       'e é justamente o que decide se a ata sai hoje ou daqui a três semanas.</p>'
       + cards_pt([
         ('doc','Fichas em papel','Alguém tem de as digitar depois, uma a uma, e é aí que aparecem os erros '
          'que ninguém deteta até a ata estar publicada.'),
         ('calc','Folhas de cálculo','Uma fórmula mal arrastada troca um ouro por uma prata. E não fica '
          'rasto de quem lhe mexeu.'),
         ('reloj','Resultados tarde','Entre digitar, conferir e rever, a classificação chega quando os '
          'produtores já perderam o momento.'),
         ('escudo','Sem rastreabilidade','Se um produtor reclamar, é preciso poder mostrar quem pontuou o '
          'quê, em que mesa e a que horas.'),
         ('trofeo','Medalhas pelo regulamento','Limiares de Grande Ouro, Ouro e Prata configuráveis, com '
          'teto de percentagem premiada se o regulamento o exigir.'),
         ('desc','Exportação imediata','Classificações, atas e fichas individuais de cada amostra em PDF e '
          'em folha de cálculo.')])
       + '</div></section>'
     + '<section class="alt"><div class="wrap split"><div class="tx">'
       '<p class="eyebrow">Como fica</p><h2>A ata sai ao fechar a última série</h2>'
       '<p class="lead">Não há passo intermédio. Quando o último provador envia a ficha, a classificação já '
       'está calculada e as medalhas atribuídas segundo os limiares do vosso regulamento.</p>'
       '<ul class="chk"><li>Classificação geral e por categoria</li>'
       '<li>Ficha individual de cada amostra, para enviar ao produtor</li>'
       '<li>Exportação em PDF e em folha de cálculo</li>'
       '<li>Registo completo de quem pontuou o quê e quando</li></ul></div>'
       '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
       'alt="Painel de direção do concurso com o estado das mesas e o progresso de cada série">'
       '</div></section>'
     + '<section class="dark"><div class="wrap center">'
       '<p class="eyebrow">Três modalidades</p><h2>Conforme a dimensão do certame</h2>'
       + cards_pt([
         ('globo','Online','Monta-o a organização, os provadores usam o telemóvel ou os vossos tablets e '
          'nós não aparecemos. É a modalidade da maioria dos concursos.'),
         ('llave','À medida','Ficha adaptada ao vosso regulamento, mesas e séries, marca branca e módulo de '
          'inscrições. Configuramos nós; dirigem vocês.'),
         ('rayo','Presencial','Vamos ao concurso com o equipamento, montamos servidor local na sala e '
          'ficamos durante os dias de prova. Em Portugal e em Espanha.')])
       + '</div></section>'
     + ('<section class="alt"><div class="wrap"><div class="center">'
        '<p class="eyebrow">Preços</p><h2>Paga por amostras, não por provadores</h2>'
        '<p class="lead">Ponham os provadores que forem precisos. O que marca o preço é o número de '
        'amostras.</p></div><div style="margin-top:40px">%s</div>'
        '<p class="center" style="margin-top:22px"><a class="btn btn-o" href="/pt/precos/">'
        'Ver todos os preços &rarr;</a></p></div></section>' % tabela_precos())
     + faq_pt(faq, 'Perguntas de organizadores')
     + cta_pt('Têm concurso este ano?',
              'Diga-nos as datas e o número de amostras e dizemos-lhe o que encaixa.')
     + contacto_pt('Falemos do vosso certame',
        'Datas, local, número de amostras e de provadores. Com isso propomos a modalidade e o orçamento, e '
        'se quiserem mostramos o sistema a funcionar.',
        ['Concurso online, montamo-lo nós', 'Concurso à medida com a nossa ficha',
         'Serviço presencial com equipamento', 'Inscrições e gestão de amostras', 'Ainda não sei'])
    )
    ld = geo.grafo(geo.org(), geo.sw(),
      {"@type":"WebPage","@id":D+"/pt/concursos-de-vinhos/#page","url":D+"/pt/concursos-de-vinhos/",
       "name":"Software para concursos de vinhos","inLanguage":"pt-PT",
       "description":"Mesas e séries, prova cega, medalhas segundo o regulamento e ata ao fechar a última série.",
       "isPartOf":{"@id":D+"/#web"},"about":{"@id":D+"/#software"},"publisher":{"@id":D+"/#org"},
       "breadcrumb":geo.breadcrumb([('Início','/pt/'),('Concursos de vinhos','/pt/concursos-de-vinhos/')])},
      geo.service('Software para concursos de prova',
        'Digitalização completa de um concurso de prova de vinhos: registo de amostras, mesas e séries, '
        'prova cega, classificação com medalhas e exportação de atas, com serviço presencial em Portugal.',
        '/pt/concursos-de-vinhos/'),
      ld_faq_pt(faq))
    return page_pt('/pt/concursos-de-vinhos/', 'Software para concursos de vinhos | Cataris',
      'Software para organizadores de concursos de vinhos: mesas e séries, prova cega, medalhas segundo o '
      'regulamento, rastreabilidade e ata ao fechar a última série. Serviço presencial em Portugal.',
      body, ld)


# ═════════════════════════════════════════════════════════ ESCOLAS
def escolas():
    faq = [
     ('Que software podem usar as escolas de prova nas aulas?',
      'O Cataris tem uma licença anual para escolas e formadores com sessões ilimitadas. Os alunos pontuam '
      'no seu próprio telemóvel abrindo um link ou um QR, sem instalar nada nem criar conta, e ao fechar a '
      'sessão cada aluno compara a sua pontuação com a média do grupo, critério a critério. Inclui histórico '
      'por aluno e diplomas com o logótipo da escola. Desde 390 € por ano.'),
     ('Podemos contratá-la a partir de Portugal?',
      'Sim, e de qualquer outro país. A licença para escolas é software e mais nada: não há equipamento para '
      'enviar nem presença nossa para organizar. A ficha OIV e o método do COI são os mesmos em todo o lado.'),
     ('Os alunos conseguem comparar a sua nota com a do grupo?',
      'Sim, e é o que mais prende. Ao fechar a sessão cada aluno vê a sua pontuação ao lado da média do '
      'grupo, critério a critério, e percebe onde se desvia. Pode ocultar-se se preferir comentá-lo você.'),
     ('Quantas sessões entram na licença?',
      'As que fizer. A licença Formador são 390 € por ano com sessões ilimitadas até 30 amostras, e a '
      'licença Aula, 690 € por ano, com vários formadores, várias salas e até 100 amostras por sessão.'),
     ('Serve para formar um painel de prova?',
      'Serve, e é um dos usos habituais: repetir amostras às cegas, ver a dispersão do grupo e seguir a '
      'evolução de cada provador ao longo do curso.'),
    ]
    body = (
     hero_pt('/pt/escolas-de-prova/', 'Escolas', 'Software de prova para escolas e cursos',
       'Os alunos pontuam no telemóvel, comparam a sua nota com a média do grupo e percebem onde se '
       'desviam. Licença anual com sessões ilimitadas, não pagamento por evento.', 'Escolas de prova')
     + '<section class="def"><div class="wrap narrow"><h2 class="sr">Para que serve na aula</h2>'
       '<p class="deftx"><b>Numa escola de prova, o Cataris transforma a sessão em algo que o aluno pode '
       'ler.</b> O formador cria a prova em dois minutos e projeta o QR; os alunos pontuam no seu próprio '
       'telemóvel sem instalar nada; e ao fechar a sessão cada um vê a sua pontuação ao lado da média do '
       'grupo, critério a critério, que é onde se aprende a calibrar o palato. A licença anual inclui '
       'sessões ilimitadas: 390 € para um formador individual e 690 € para uma escola com vários formadores '
       'e salas.</p></div></section>'
     + '<section><div class="wrap center">'
       '<p class="eyebrow">O que muda na aula</p><h2>Provar e, logo a seguir, perceber porquê</h2>'
       '<p class="lead">A parte que ensina não é pontuar: é ver a sua nota ao lado da do resto e descobrir '
       'que aquilo a que chamava intenso, o grupo chamava médio.</p>'
       + cards_pt([
         ('grafico','Comparação com o grupo','Cada aluno vê a sua pontuação ao lado da média, critério a '
          'critério. É aí que aprende.'),
         ('birrete','Evolução do aluno','O histórico das suas sessões mostra se está a calibrar-se ou se '
          'continua a pontuar sempre alto.'),
         ('rayo','Monta a sessão na aula','Três campos e o QR projetado. Não é preciso prepará-lo na '
          'véspera.'),
         ('gente','Formação de painéis','Repetição de amostras às cegas e dispersão do grupo, que é como se '
          'calibra um painel a sério.'),
         ('doc','Diplomas com a vossa marca','Com o logótipo da escola, em PDF ao fechar o curso. Incluído '
          'na licença Aula.'),
         ('euro','Licença anual','Sessões ilimitadas por uma quota ao ano. Se prova todas as semanas, é o '
          'que faz sentido.')])
       + '</div></section>'
     + '<section class="dark"><div class="wrap narrow center">'
       '<p class="eyebrow">A partir de qualquer país</p><h2>Tanto faz onde esteja a escola</h2>'
       '<p class="lead">Um concurso presencial precisa de nós na sala. Uma aula de prova, não. A licença é '
       'autosserviço do princípio ao fim: cria a sessão, projeta o QR e os alunos pontuam com o telemóvel. '
       'Não há nada para enviar nem ninguém para deslocar. O apoio é em português e espanhol, em direto em '
       'horário peninsular e por correio ou WhatsApp fora dele.</p>'
       '<p style="margin-top:28px"><a class="btn btn-p" href="#contacto">Pedir uma demonstração &rarr;</a></p>'
       '</div></section>'
     + ('<section><div class="wrap"><div class="center"><p class="eyebrow">Licenças</p>'
        '<h2>Pensadas para quem prova todo o ano</h2>'
        '<p class="lead">A partir de três ou quatro sessões por ano compensa mais a licença do que pagar '
        'por evento.</p></div><div class="g2" style="margin-top:44px;max-width:780px;margin-left:auto;'
        'margin-right:auto">'
        '<div class="plan"><h3>Cataris Formador</h3><p class="who">Profissional individual</p>'
        '<p class="pr">390 €<small>por ano</small></p><ul>'
        '<li>Sessões ilimitadas</li><li>Até 30 amostras por sessão</li><li>Ficha configurável</li>'
        '<li>Comparação com a média do grupo</li><li>Relatórios em PDF com o seu nome</li></ul>'
        '<a class="btn btn-o" href="#contacto">Tenho interesse</a></div>'
        '<div class="plan feat"><span class="tag">Escolas e painéis</span><h3>Cataris Aula</h3>'
        '<p class="who">Escolas e associações</p><p class="pr">690 €<small>por ano</small></p><ul>'
        '<li>Tudo o da Formador</li><li>Vários formadores e salas</li><li>Até 100 amostras por sessão</li>'
        '<li>Diplomas com o vosso logótipo</li><li>A vossa marca na experiência</li></ul>'
        '<a class="btn btn-p" href="#contacto">Pedir demonstração</a></div>'
        '</div></div></section>')
     + faq_pt(faq, 'Perguntas de escolas e formadores')
     + cta_pt('Dá cursos de prova?', 'Montamos-lhe uma sessão de ensaio com as suas próprias amostras.')
     + contacto_pt('A sua próxima aula, no telemóvel do aluno',
        'Diga-nos quantos alunos tem por sessão e quantas sessões faz por ano. Com isso dizemos-lhe se lhe '
        'encaixa melhor a licença Formador ou a Aula.',
        ['Escola de prova', 'Formador ou escanção', 'Painel em formação', 'Associação de provadores',
         'Ainda não sei'])
    )
    ld = geo.grafo(geo.org(), geo.sw(),
      {"@type":"WebPage","@id":D+"/pt/escolas-de-prova/#page","url":D+"/pt/escolas-de-prova/",
       "name":"Software de prova para escolas e cursos","inLanguage":"pt-PT",
       "description":"Licença anual com sessões ilimitadas para escolas de prova e formadores.",
       "isPartOf":{"@id":D+"/#web"},"about":{"@id":D+"/#software"},"publisher":{"@id":D+"/#org"},
       "breadcrumb":geo.breadcrumb([('Início','/pt/'),('Escolas de prova','/pt/escolas-de-prova/')])},
      geo.service('Software de prova para escolas',
        'Licença anual com sessões ilimitadas para escolas de prova, formadores e painéis em formação, com '
        'comparação face à média do grupo, histórico por aluno e diplomas.', '/pt/escolas-de-prova/'),
      ld_faq_pt(faq))
    return page_pt('/pt/escolas-de-prova/', 'Software de prova para escolas e cursos | Cataris',
      'Software de prova para escolas e cursos: os alunos pontuam no telemóvel, comparam a sua nota com a '
      'média do grupo e recebem diplomas. Licença anual desde 390 € com sessões ilimitadas.',
      body, ld)


# ══════════════════════════════════════════════════════════ PREÇOS
def precos():
    faq = [
     ('Quanto custa o Cataris?',
      'Por concurso: até 25 amostras, 149 €; até 75 amostras, 349 €; até 200 amostras, 690 €. Acima de 200 '
      'amostras, sob orçamento. Até 10 amostras e 5 provadores é grátis. Os provadores nunca pagam e não há '
      'limite de provadores em nenhum plano. Licenças anuais com sessões ilimitadas: Formador 390 € por ano '
      'e Aula 690 € por ano. O serviço presencial é sob orçamento. Preços sem IVA.'),
     ('Os provadores pagam alguma coisa?',
      'Nunca. O cliente é quem organiza a prova. Os provadores entram por um link e pontuam; não criam conta '
      'nem pagam.'),
     ('Há mensalidade?',
      'Nos concursos não: paga esse concurso e pronto. As licenças anuais são uma quota, mas ao ano e com '
      'sessões ilimitadas.'),
     ('E se passarmos do número de amostras?',
      'Sobe-se ao escalão seguinte e paga-se a diferença. O concurso não se bloqueia a meio da prova.'),
     ('O que inclui o serviço presencial?',
      'A nossa presença durante os dias de prova, o equipamento (tablets e rede), um servidor local na sala '
      'para não dependerem da rede do local e a configuração da ficha à medida do vosso regulamento. '
      'Orçamenta-se conforme o número de dias e o local. Prestamo-lo em Portugal e em Espanha.'),
     ('Emitem fatura?',
      'Sim, com os dados fiscais da vossa organização. Para clientes em Portugal, emite-se fatura '
      'intracomunitária com o NIF da entidade.'),
     ('Dá para experimentar antes de pagar?',
      'Dá. Até 10 amostras e 5 provadores é grátis, sem cartão e sem falar com ninguém. É uma prova real, '
      'não uma demonstração cortada.'),
    ]
    comp = [('Ficha de prova configurável','Sim','Sim','Sim'),
            ('Prova cega com códigos','Sim','Sim','Sim'),
            ('Etiquetas das amostras em PDF','Sim','Sim','Sim'),
            ('Classificação e medalhas','Sim','Sim','Sim'),
            ('Exportação PDF e folha de cálculo','Sim','Sim','Sim'),
            ('Mesas, séries e presidente de mesa','—','Sim','Sim'),
            ('Ficha à medida do regulamento','—','Sim','Sim'),
            ('Marca branca','—','Sim','Sim'),
            ('Módulo de inscrições','—','Opcional','Sim'),
            ('Servidor local na sala','—','—','Sim'),
            ('Tablets e equipamento','—','—','Sim'),
            ('A nossa presença nos dias de prova','—','—','Sim')]
    th = ''.join('<th>%s</th>' % c for c in ['', 'Padrão', 'Pro', 'Presencial'])
    tb = ''.join('<tr><td data-l="Função">%s</td><td data-l="Padrão">%s</td><td data-l="Pro">%s</td>'
                 '<td data-l="Presencial">%s</td></tr>' % r for r in comp)
    body = (
     hero_pt('/pt/precos/', 'Preços', 'Preços do Cataris',
       'Paga por amostras, não por provadores. Sem mensalidades nos concursos e com licença anual para quem '
       'prova todo o ano.', 'Preços')
     + '<section class="def"><div class="wrap narrow"><h2 class="sr">Resumo de preços</h2>'
       '<p class="deftx"><b>O Cataris paga-se por amostras, não por provadores.</b> Um concurso pontual '
       'custa 149 € até 25 amostras, 349 € até 75 e 690 € até 200, sempre com provadores ilimitados e sem '
       'mensalidade. As provas até 10 amostras e 5 provadores são gratuitas. Quem prova durante todo o ano '
       '— uma escola, um painel, uma associação — usa licença anual com sessões ilimitadas: 390 € a licença '
       'Formador e 690 € a licença Aula. O serviço presencial, com equipamento e equipa na sala, é sob '
       'orçamento. Todos os preços são sem IVA.</p></div></section>'
     + ('<section><div class="wrap"><div class="center">'
        '<p class="eyebrow">Por concurso</p><h2>Um concurso, um pagamento</h2>'
        '<p class="lead">Ponham os provadores que forem precisos: o que marca o preço é o número de '
        'amostras.</p></div><div style="margin-top:42px">%s</div>'
        '<p class="center" style="margin-top:20px;font-size:.86rem;color:var(--muted)">IVA não incluído. '
        'Fatura com os vossos dados fiscais.</p></div></section>' % tabela_precos())
     + ('<section class="alt"><div class="wrap"><div class="center">'
        '<p class="eyebrow">Licenças anuais</p><h2>Organiza provas todo o ano?</h2>'
        '<p class="lead">A partir de três ou quatro sessões por ano compensa mais uma licença. Pensada para '
        'escolas, painéis de prova e associações.</p></div>'
        '<div class="g3" style="margin-top:44px">'
        '<div class="plan"><h3>Cataris Formador</h3><p class="who">Profissional individual</p>'
        '<p class="pr">390 €<small>por ano</small></p><ul>'
        '<li>Sessões ilimitadas</li><li>Até 30 amostras por sessão</li><li>Ficha configurável</li>'
        '<li>Comparação com a média do grupo</li><li>Relatórios em PDF com o seu nome</li></ul>'
        '<a class="btn btn-o" href="#contacto">Tenho interesse</a></div>'
        '<div class="plan feat"><span class="tag">Escolas e painéis</span><h3>Cataris Aula</h3>'
        '<p class="who">Escolas e associações</p><p class="pr">690 €<small>por ano</small></p><ul>'
        '<li>Tudo o da Formador</li><li>Vários formadores e salas</li><li>Até 100 amostras por sessão</li>'
        '<li>Diplomas com o vosso logótipo</li><li>A vossa marca na experiência</li></ul>'
        '<a class="btn btn-p" href="#contacto">Pedir demonstração</a></div>'
        '<div class="plan"><h3>À medida</h3><p class="who">Concursos e serviço presencial</p>'
        '<p class="pr">Orçamento<small>conforme o âmbito</small></p><ul>'
        '<li>Ficha à medida do vosso regulamento</li><li>Mesas, séries e presidentes</li>'
        '<li>Inscrições e gestão de amostras</li><li>Equipamento e apoio presencial</li>'
        '<li>Dados alojados na União Europeia</li></ul>'
        '<a class="btn btn-o" href="#contacto">Falemos</a></div>'
        '</div></div></section>')
     + ('<section><div class="wrap"><div class="center">'
        '<p class="eyebrow">Comparação</p><h2>O que leva cada versão</h2>'
        '<p class="lead">É o mesmo software com opções diferentes ativadas. Não há três programas, há três '
        'configurações.</p></div>'
        '<div style="margin-top:42px"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody>'
        '</table></div></div></section>' % (th, tb))
     + '<section class="dark"><div class="wrap center">'
       '<p class="eyebrow">Incluído sempre</p><h2>Sem letras pequenas</h2>'
       + cards_pt([
         ('gente','Provadores sem limite','Em todos os planos de concurso. Nunca se paga por pessoa.'),
         ('globo','Dados na União Europeia','Alojamento europeu e os dados dos provadores sob o RGPD.'),
         ('desc','Os dados são vossos','Exportam tudo quando quiserem, em PDF e em folha de cálculo. '
          'Também se decidirem deixar de o usar.')])
       + '</div></section>'
     + faq_pt(faq, 'Perguntas sobre preços')
     + cta_pt('Não sabe que plano lhe encaixa?',
              'Diga-nos quantas amostras e com que frequência prova, e dizemos-lhe nós.')
     + contacto_pt('Dizemos-lhe o que lhe encaixa',
        'Não tem de o decidir sozinho. Conte-nos a dimensão da prova e a frequência e propomos-lhe o plano, '
        'com o seu preço, sem compromisso.',
        ['Concurso pontual', 'Licença anual', 'Serviço presencial com equipamento', 'Ainda não sei'])
    )
    ld = geo.grafo(geo.org(), geo.sw(),
      {"@type":"WebPage","@id":D+"/pt/precos/#page","url":D+"/pt/precos/","name":"Preços do Cataris",
       "inLanguage":"pt-PT","description":"Preços por concurso e licenças anuais.",
       "isPartOf":{"@id":D+"/#web"},"about":{"@id":D+"/#software"},"publisher":{"@id":D+"/#org"},
       "breadcrumb":geo.breadcrumb([('Início','/pt/'),('Preços','/pt/precos/')])},
      {"@type":"Product","name":"Cataris","url":D+"/pt/precos/",
       "description":"Software para concursos e painéis de prova de vinho, azeite virgem extra e bebidas "
                     "espirituosas.","brand":{"@type":"Brand","name":"Cataris"},
       "offers":[
        {"@type":"Offer","name":"Demonstração · até 10 amostras","price":"0","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Concurso pequeno · até 25 amostras","price":"149","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Concurso médio · até 75 amostras","price":"349","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Concurso grande · até 200 amostras","price":"690","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Licença anual Formador","price":"390","priceCurrency":"EUR"},
        {"@type":"Offer","name":"Licença anual Aula","price":"690","priceCurrency":"EUR"}]},
      ld_faq_pt(faq))
    return page_pt('/pt/precos/', 'Preços | Cataris · Software de prova',
      'Preços do Cataris: desde 149 € por concurso com provadores ilimitados, licenças anuais desde 390 € '
      'para escolas e painéis, e serviço presencial sob orçamento. Até 10 amostras, grátis.',
      body, ld)
