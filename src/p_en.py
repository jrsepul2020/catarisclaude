# -*- coding: utf-8 -*-
"""Página en inglés. Una sola, deliberadamente: visibilidad y credibilidad,
   no captación de concursos que no se pueden atender."""
from base import *
import geo, json

U = '/en/'

PROCESO = [('lista','Sample<br>registration'),('gente','Judges invited<br>by QR or link'),
           ('movil','Blind scoring<br>in real time'),('calc','Automatic<br>score calculation'),
           ('medalla','Ranking<br>and medals'),('desc','Results<br>export')]

FAQ = [
 ('What is Cataris?',
  'Cataris is a Spanish software platform for running blind tasting competitions and sensory panels. Judges '
  'score from a phone or a tablet using the competition’s own tasting sheet, the organisers follow every '
  'table in real time, and the ranking with its medals is ready when the last flight closes. It runs in the '
  'browser, with nothing to install, and it also works with no internet connection at the venue.'),
 ('Which products can be judged with it?',
  'Wine is the main one: still, sparkling, fortified and sweet, scored on the 100-point sheet used by '
  'international competitions or on a 20-point scale. It is also used for extra virgin olive oil, with its positive '
  'attributes and defects, and for spirits and liqueurs. Any product with a structured sensory sheet can be '
  'configured.'),
 ('Can it follow our own competition rules?',
  'Yes. The criteria, their scales and their weights are configured to match the competition regulations, and '
  'so are the medal thresholds. A cap on the share of samples that may be awarded — for instance the 30 % '
  'limit per category that several international competitions apply — is a setting, not a custom build.'),
 ('What happens if the venue has no reliable internet?',
  'This is the normal case at a competition venue, and it is planned for. For on-site events a local server is '
  'installed in the tasting room and the devices work against it, independently of the outside network. Scores '
  'are stored on the device before they are sent, so a dropped connection never loses a sheet.'),
 ('Do the judges have to install an app?',
  'No. They scan a QR code or open a link on their own phone, type their name and start scoring. No account, '
  'no password, no download. Competitions that prefer to hand out their own tablets can do that instead.'),
 ('Is every score traceable?',
  'Yes. Each score is stored with its judge, its table and its timestamp, and incidents — a re-tasted '
  'sample, a postponed one, a disqualification — are logged with whoever resolved them. If a producer '
  'challenges a result, there is a record to answer with.'),
 ('What does it cost?',
  'Competitions are priced by number of samples, never by number of judges: 149 € up to 25 samples, '
  '349 € up to 75, 690 € up to 200, and a quotation above 200. Tastings of up to 10 samples and 5 '
  'judges are free. Organisations that taste all year round use an annual licence with unlimited sessions, '
  'from 390 €. Prices exclude VAT.'),
 ('Can Cataris staff run our competition on site?',
  'Within Spain and Portugal, yes: the full on-site service includes equipment, a local server and our presence '
  'during the judging days. Further afield we licence the software and support your team remotely, in English '
  'or Spanish, rather than promising an on-site crew we could not honestly staff.'),
]

def ld_faq():
    return {"@type":"FAQPage","mainEntity":[
      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}

def nav_en():
    return ('<header><div class="wrap"><nav class="nav" id="nav" aria-label="Main">'
      '<a class="brand" href="/en/"><svg class="mk" viewBox="0 0 100 100" aria-hidden="true">%s</svg>'
      '<span><b>CATARIS</b><small>TASTING SOFTWARE</small></span></a>'
      '<ul class="menu">'
      '<li><a href="#what">What it is</a></li>'
      '<li><a href="#how">How it works</a></li>'
      '<li><a href="#schools">For schools</a></li>'
      '<li><a href="#virtus">Case study</a></li>'
      '<li><a href="#pricing">Pricing</a></li>'
      '<li><a href="/demo/">Try the demo</a></li>'
      '<li><a href="/" class="lang">ES</a></li>'
      '</ul>'
      '<a class="btn btn-p btn-sm" href="#contact">Request a demo &rarr;</a>'
      '<button class="burger" id="burger" type="button" aria-label="Menu" aria-expanded="false">'
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
      '<path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
      '</nav></div></header>') % MARK

def footer_en():
    return ('<footer><div class="wrap"><div class="fcols">'
     '<div class="fbrand"><a class="brand" href="/en/">'
     '<svg class="mk" viewBox="0 0 100 100" aria-hidden="true">%s</svg>'
     '<span><b>CATARIS</b><small>TASTING SOFTWARE</small></span></a>'
     '<p style="margin:0">Software for wine, olive oil and spirits tasting competitions. '
     'Built and proven in the judging room.</p></div>'
     '<div><h4>Cataris</h4><ul>'
     '<li><a href="#what">What it is</a></li><li><a href="#how">How it works</a></li>'
     '<li><a href="#schools">For schools</a></li><li><a href="#virtus">Case study</a></li>'
     '<li><a href="#pricing">Pricing</a></li>'
     '<li><a href="/demo/">Try the demo</a></li></ul></div>'
     '<div><h4>En español</h4><ul>'
     '<li><a href="/">Inicio</a></li><li><a href="/cata-de-vinos/">Cata de vinos</a></li>'
     '<li><a href="/cata-de-aceite/">Cata de aceite</a></li>'
     '<li><a href="/precios/">Precios</a></li></ul></div>'
     '<div><h4>Contact</h4><ul><li><a href="mailto:%s">%s</a></li>'
     '<li><a href="tel:%s">+34 %s</a></li>'
     '<li><a href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp</a></li>'
     '<li>Seville, Spain</li></ul></div></div>'
     '<div class="fbot"><span>&copy; <span id="y">2026</span> Cataris</span>'
     '<span><a href="/aviso-legal.html">Legal notice</a><a href="/privacidad.html">Privacy</a></span>'
     '</div></div></footer>'
     '<a class="wa" href="https://wa.me/%s?text=%s" target="_blank" rel="noopener" aria-label="WhatsApp">%s</a>'
     ) % (MARK, MAIL, MAIL, TELR, TEL, WA, WA,
          'Hello%2C%20I%20am%20interested%20in%20Cataris.', __import__('layout').WGL)


TITLE = 'Wine tasting competition software | Cataris'
DESC  = ('Software for wine, olive oil and spirits tasting competitions. Judges score blind from a phone or '
         'tablet on your own tasting sheet; rankings and medals are ready when the last flight closes. '
         'Works offline. From 149 € per competition.')

def build():
    proc = ''.join('<div>%s<b>%s</b></div>' % (I[ic], t) for ic, t in PROCESO)
    faq  = ''.join('<details%s><summary>%s</summary><p>%s</p></details>'
                   % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(FAQ))
    datos = [
     ('What it is', 'Software for running blind tasting competitions and sensory panels, in the browser.'),
     ('Products', 'Wine, extra virgin olive oil, spirits and any product with a structured sensory sheet.'),
     ('Tasting sheets', 'The 100-point and 20-point structures used by international competitions, olive oil attributes, or your own.'),
     ('Who uses it', 'Wine competitions, regional wine boards, tasting panels, wine schools and producers.'),
     ('Scale', 'From 10 samples to over 500. Up to 10 samples and 5 judges, free.'),
     ('Pricing', 'From 149 € per competition, judges always unlimited. Annual licences from 390 €.'),
     ('Devices', 'Phone, tablet and desktop. Judges open a link; nothing to install, no account to create.'),
     ('Offline', 'Yes. A local server is installed in the tasting room for on-site competitions.'),
     ('Support', 'In Spanish and English, by email and WhatsApp. Live support in CET business hours.'),
     ('Based in', 'Seville, Spain. Data hosted in the European Union.'),
    ]
    dl = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in datos)

    body = (
    # ── HERO ──
    '<div class="hero"><div class="wrap"><div class="hero-grid">'
    '<div>'
      '<p class="eyebrow" style="color:var(--brand-l)">Tasting competition software</p>'
      '<h1>Software for<br><em>wine tasting competitions</em></h1>'
      '<p class="sub"><b>Your competition, your rules.</b> Judges score blind from a phone or a tablet on '
      'your own tasting sheet. You follow every table as it happens. The ranking and its medals are ready '
      'when the last flight closes — no spreadsheet in between.</p>'
      '<p class="sub" style="font-size:.95rem">Wine, extra virgin olive oil and spirits. Built over four '
      'years inside a working international competition.</p>'
      '<div class="hero-cta"><a class="btn btn-p" href="#contact">Request a demo &rarr;</a>'
      '<a class="btn btn-gh" href="/demo/">Try the demo &rarr;</a></div>'
      '<div class="hero-feats">'
      '<div>%s<b>Phone, tablet<br>and desktop</b><span>Nothing to install</span></div>'
      '<div>%s<b>Works online<br>and offline</b><span>Local server on site</span></div>'
      '<div>%s<b>Traceable<br>results</b><span>Every score logged</span></div>'
      '</div>'
    '</div>'
    '<div><img class="hero-shot" src="/img/ficha.webp" width="1004" height="904" fetchpriority="high" '
      'alt="The Cataris tasting sheet on a tablet, showing appearance, nose, palate and overall judgement '
      'with the running total score"></div>'
    '</div></div></div>' % (I['movil'], I['wifi'], I['escudo'])

    # ── DEFINICIÓN ──
    + '<section class="def" id="what"><div class="wrap narrow">'
      '<h2 class="sr">What Cataris is</h2>'
      '<p class="deftx"><b>Cataris is software for tasting competitions and sensory panels.</b> It handles '
      'the part of a competition that usually goes wrong: not the tasting itself, which the jury knows how '
      'to do, but everything around it — blind sample codes, tables and flights, collecting the scores, '
      'applying the weightings, ranking by category and issuing the medals. It was not written from a '
      'specification. It was written over four years inside International Awards Virtus, a competition for '
      'wine, spirits and extra virgin olive oil, and rewritten every year according to what broke in the '
      'room.</p></div></section>'

    # ── PROCESO ──
    + ('<section class="center" id="how"><div class="wrap">'
       '<p class="eyebrow">End to end</p>'
       '<h2>The whole competition,<br>on one platform</h2>'
       '<div class="proc">%s</div></div></section>' % proc)

    # ── FICHA ──
    + '<section class="alt"><div class="wrap split"><div class="tx">'
      '<p class="eyebrow">For the judges</p><h2>A sheet built for tasting</h2>'
      '<p class="lead">Not a comment box with a number beside it. Your sheet, with your criteria, your '
      'scales and your weightings, and all of it on a single screen.</p>'
      '<ul class="chk">'
      '<li>100-point or 20-point structures, or your own</li>'
      '<li>Criteria, scales and weightings all configurable</li>'
      '<li>Running total and provisional medal, if your rules allow it</li>'
      '<li>Completion indicator: nobody submits a half-filled sheet</li>'
      '<li>Genuinely blind: the judge sees a sample code and nothing else</li>'
      '</ul></div>'
      '<img src="/img/ficha-detalle.webp" width="1000" height="1017" loading="lazy" '
      'alt="Detail of the scoring grid, with the appearance, nose, palate and overall blocks and their scales">'
      '</div></section>'

    # ── PANEL ──
    + '<section><div class="wrap split rev"><div class="tx">'
      '<p class="eyebrow">For the organisers</p><h2>Every table under control</h2>'
      '<p class="lead">The control panel shows the real progress of the competition and lets the head table '
      'resolve anything without leaving their seat.</p>'
      '<ul class="chk">'
      '<li>Live progress of every table and every flight</li>'
      '<li>Opening and closing flights, re-tastings and disqualifications</li>'
      '<li>Incident log and an audit of inconsistent scores</li>'
      '<li>Medal thresholds and award caps taken from your regulations</li>'
      '<li>Rankings, minutes and per-sample reports exported on closing</li>'
      '</ul></div>'
      '<img src="/img/panel.webp" width="953" height="659" loading="lazy" '
      'alt="The Cataris control panel showing the live status of each judging table">'
      '</div></section>'

    # ── ESCUELAS ──
    + '<section id="schools"><div class="wrap split"><div class="tx">'
      '<p class="eyebrow">Wherever you teach</p><h2>For tasting schools,<br>anywhere in the world</h2>'
      '<p class="lead">A competition needs us in the room. A tasting class does not. The annual licence is '
      'self-service from the first minute: you create the session, your students scan a QR code and score '
      'from their own phones, and when the session closes each of them sees their score against the group '
      'average, criterion by criterion. That is where a palate learns to calibrate.</p>'
      '<ul class="chk">'
      '<li>Unlimited sessions for a flat yearly fee, from 390 \u20AC</li>'
      '<li>Students need no account, no app and no password</li>'
      '<li>Per-student history across the whole course</li>'
      '<li>Wine and olive oil sheets built in, or load your own</li>'
      '<li>Certificates carrying your school\u2019s logo</li>'
      '<li>Nothing to ship, nobody to fly in \u2014 it is software</li>'
      '</ul></div>'
      '<img src="/img/movil.webp" width="1024" height="1536" loading="lazy" '
      'style="max-width:330px;margin:0 auto" '
      'alt="A tasting session running on a phone, as a student would see it in class">'
      '</div></section>'

    # ── CASO ──
    + '<section id="virtus" class="alt"><div class="wrap"><div class="caso">'
      '<div class="ph" style="background-image:url(\'/img/hero.webp\')"><div class="tx">'
      '<p class="eyebrow" style="color:rgba(255,255,255,.62)">Case study</p>'
      '<h2>International<br>Awards Virtus</h2>'
      '<p>Four years running an international competition for wine, spirits and extra virgin olive oil, with '
      'juries from several countries. Three of its editions were held in Lisbon.</p>'
      '<div class="nums"><div><b>560+</b><span>Samples</span></div><div><b>35+</b><span>Judges</span></div>'
      '<div><b>25</b><span>Tablets</span></div><div><b>3</b><span>Days</span></div></div>'
      '</div></div>'
      '<div class="rt"><h3>What it had to survive</h3><ul class="chk">'
      '<li>Hundreds of samples judged across three days without a paper sheet</li>'
      '<li>Full traceability: every score with its judge, its table and its time</li>'
      '<li>Head-table control over re-tasting, postponing or voiding a sample</li>'
      '<li>A venue whose wi-fi could not be relied on</li>'
      '<li>Rankings and per-sample reports issued the same day</li>'
      '</ul></div></div></div></section>'

    # ── DATOS ──
    + ('<section><div class="wrap narrow">'
       '<h2 class="center" style="margin-bottom:34px">Cataris at a glance</h2>'
       '<dl class="datos">%s</dl></div></section>' % dl)

    # ── OTROS PRODUCTOS ──
    + '<section class="wine"><div class="wrap center">'
      '<p class="eyebrow">Beyond wine</p><h2>Olive oil and spirits too</h2>'
      '<p class="lead">Extra virgin olive oil panels work to their own protocol: positive attributes, defects, '
      'median of the defect and of the fruitiness, and the agreement between panellists before the session is '
      'signed off. Spirits competitions get a separate sheet for each category, so a 20 % liqueur never '
      'competes against a 43 % whisky. The product is a configuration, not a different programme.</p>'
      '</div></section>'

    # ── PRECIOS ──
    + '<section id="pricing"><div class="wrap"><div class="center">'
      '<p class="eyebrow">Pricing</p><h2>Priced by samples,<br>never by judges</h2>'
      '<p class="lead">Bring as many judges as the competition needs. What sets the price is the number of '
      'samples.</p></div>'
      '<table class="tbl pr" style="margin-top:42px"><thead><tr><th>Competition</th><th>Samples</th>'
      '<th>Judges</th><th>Price</th></tr></thead><tbody>'
      '<tr class="free"><td data-l="Competition">Trial</td><td data-l="Samples">Up to 10</td>'
      '<td data-l="Judges">Up to 5</td><td data-l="Price">Free</td></tr>'
      '<tr><td data-l="Competition">Small</td><td data-l="Samples">Up to 25</td>'
      '<td data-l="Judges">Unlimited</td><td data-l="Price">149 €</td></tr>'
      '<tr><td data-l="Competition">Medium</td><td data-l="Samples">Up to 75</td>'
      '<td data-l="Judges">Unlimited</td><td data-l="Price">349 €</td></tr>'
      '<tr><td data-l="Competition">Large</td><td data-l="Samples">Up to 200</td>'
      '<td data-l="Judges">Unlimited</td><td data-l="Price">690 €</td></tr>'
      '<tr><td data-l="Competition">Over 200 samples</td><td data-l="Samples">Unlimited</td>'
      '<td data-l="Judges">Unlimited</td><td data-l="Price">On quotation</td></tr>'
      '</tbody></table>'
      '<p class="center" style="margin-top:20px;font-size:.86rem;color:var(--muted)">Per competition, no '
      'monthly fee. VAT not included. Annual licences with unlimited sessions from 390 € for schools and '
      'standing panels.</p></div></section>'

    # ── ALCANCE HONESTO ──
    + '<section class="dark"><div class="wrap narrow center">'
      '<p class="eyebrow">How we work outside Spain</p>'
      '<h2>Straight about what we can and cannot staff</h2>'
      '<p class="lead">Two different things, and we would rather separate them than blur them. <b>The '
      'software ships anywhere.</b> School and panel licences, and competitions you run yourself, work '
      'from any country, with nothing to install and nobody to fly in. <b>The on-site service does not.</b> '
      'Equipment, a local server in the room and our people during the judging days: that we can only '
      'honestly commit to in Spain and Portugal. Elsewhere we licence the software and support your team '
      'remotely, rather than promise a crew in a city we cannot reach.</p>'
      '<p style="margin-top:28px"><a class="btn btn-p" href="#contact">Talk to us &rarr;</a></p>'
      '</div></section>'

    # ── FAQ ──
    + ('<section class="alt"><div class="wrap narrow"><div class="center">'
       '<p class="eyebrow">Questions</p><h2>Frequently asked</h2></div>'
       '<div style="margin-top:34px">%s</div></div></section>' % faq)

    # ── CONTACTO ──
    + ('<section id="contact" class="dark"><div class="wrap cform">'
      '<div><p class="eyebrow">Get in touch</p><h2>Tell us about your competition</h2>'
      '<p class="lead">How many samples, how many judges and when. We will tell you which setup fits and what '
      'it costs, or show you the system working in a fifteen-minute call.</p>'
      '<div class="cdir" style="margin-top:30px">'
      '<p><b>Email</b><a href="mailto:%s">%s</a></p>'
      '<p><b>Phone</b><a href="tel:%s">+34 %s</a></p>'
      '<p><b>WhatsApp</b><a href="https://wa.me/%s?text=%s" target="_blank" rel="noopener">Message us</a></p>'
      '</div></div>'
      '<form id="f"><div class="f2">'
      '<div><label for="n">Name</label><input id="n" name="nombre" autocomplete="name" required></div>'
      '<div><label for="o">Competition or organisation</label><input id="o" name="organizacion" '
      'autocomplete="organization"></div></div>'
      '<div class="f2">'
      '<div><label for="m">Samples</label><input id="m" name="muestras" type="number" min="1" '
      'placeholder="e.g. 150"></div>'
      '<div><label for="c">Judges</label><input id="c" name="catadores" type="number" min="1" '
      'placeholder="e.g. 20"></div></div>'
      '<div class="f2">'
      '<div><label for="e">Email</label><input id="e" name="correo" type="email" autocomplete="email" '
      'required></div>'
      '<div><label for="t">Phone</label><input id="t" name="telefono" type="tel" autocomplete="tel"></div>'
      '</div>'
      '<label for="mo">What you need</label><select id="mo" name="interes">'
      '<option>Software licence for our competition</option>'
      '<option>Annual licence for a standing panel or school</option>'
      '<option>Full on-site service (Spain and Portugal)</option>'
      '<option>Not sure yet</option></select>'
      '<label for="d">Tell us more</label>'
      '<textarea id="d" name="mensaje" placeholder="Product, dates, venue, number of judging days…"></textarea>'
      '<label class="consent"><input type="checkbox" id="ok" required> I have read and accept the '
      '<a href="/privacidad.html" target="_blank">privacy policy</a>.</label>'
      '<button class="btn btn-p" type="submit" style="width:100%%">Send enquiry &rarr;</button>'
      '<p id="fmsg" class="form-msg" hidden></p></form>'
      '</div></section>' % (MAIL, MAIL, TELR, TEL, WA, 'Hello%2C%20I%20am%20interested%20in%20Cataris.'))
    )

    ld = geo.grafo(
      geo.org(), geo.sw(),
      {"@type":"WebPage","@id":D+U+"#page","url":D+U,"name":TITLE,"description":DESC,
       "inLanguage":"en","isPartOf":{"@id":D+"/#web"},"about":{"@id":D+"/#software"},
       "publisher":{"@id":D+"/#org"}},
      geo.service('Tasting competition software',
        'Software licensing and support for wine, olive oil and spirits tasting competitions and sensory '
        'panels, with on-site service available in Spain and Portugal.', U),
      ld_faq())

    head_extra = hreflang(U)

    return ('<!DOCTYPE html>\n<html lang="en"><head>\n'
     '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
     '<title>%s</title>\n<meta name="description" content="%s">\n'
     '<link rel="canonical" href="%s%s">\n'
     '<link rel="icon" href="data:image/svg+xml;base64,%s">\n'
     '<meta name="theme-color" content="#14141A">\n%s\n'
     '<meta property="og:type" content="website"><meta property="og:url" content="%s%s">\n'
     '<meta property="og:site_name" content="Cataris"><meta property="og:locale" content="en_GB">\n'
     '<meta property="og:locale:alternate" content="es_ES">\n'
     '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'
     '<meta property="og:image" content="%s/img/og.jpg">\n'
     '<meta name="twitter:card" content="summary_large_image">\n'
     '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
     '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
     '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n'
     '<link rel="stylesheet" href="/css/cataris.css">\n'
     '<script type="application/ld+json">%s</script>\n'
     '</head><body>\n<a class="skip" href="#main">Skip to content</a>\n'
     '%s\n<main id="main">\n%s\n</main>\n%s\n'
     '<script src="/js/cataris.js" defer></script>\n</body></html>\n'
     ) % (TITLE, DESC, D, U, FAV, head_extra, D, U, TITLE, DESC, D,
          json.dumps(ld, ensure_ascii=False), nav_en(), body, footer_en())
