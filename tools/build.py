#!/usr/bin/env python3
"""Generates the static pages. Run from the repo root: python3 tools/build.py
Shared header, menu and footer live here so every page stays identical."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://salty-code-studio.github.io/wicked-cars/'
WA = 'https://wa.me/31352031033'
WA_RENT = WA + '?text=Hoi%20Wickedcars%2C%20ik%20wil%20graag%20iets%20huren%3A%20'
WA_STICKER = WA + '?text=Hoi%20Wickedcars%2C%20ik%20heb%20jullie%20sticker%20gespot%3A%20'
IG = 'https://www.instagram.com/wickedcars_nl/'
FB = 'https://www.facebook.com/wickedcars.nl/'

# key, folder, label
import hashlib as _h
ASSET_V = _h.md5(b''.join(open(os.path.join(ROOT, 'assets', f), 'rb').read() for f in ('site.css', 'site.js'))).hexdigest()[:8]

PAGES = [
    ('home', '', 'Home'),
    ('driftdagen', 'driftdagen/', 'Driftdagen'),
    ('leren', 'leren-driften/', 'Leren driften'),
    ('verhuur', 'verhuur/', 'Verhuur'),
    ('onderhoud', 'onderhoud-reparatie/', 'Onderhoud &amp; Reparatie'),
    ('webshop', 'webshop/', 'Webshop'),
    ('fotos', 'fotos-videos/', 'Foto\'s &amp; Video\'s'),
    ('team', 'team/', 'Team'),
    ('builds', 'builds/', 'Builds'),
    ('contact', 'contact/', 'Contact'),
]
FOLDER = {k: f for k, f, _ in PAGES}
LABEL = {k: l for k, _, l in PAGES}


def nav_html(key, R):
    def a(k, cls=''):
        cur = ' aria-current="page"' if k == key else ''
        c = f' class="{cls}"' if cls else ''
        return f'<a href="{R}{FOLDER[k]}"{c}{cur}>{LABEL[k]}</a>'
    parent = 'parent' if key == 'leren' else ''
    items = [
        f'<li>{a("home")}</li>',
        f'<li>{a("driftdagen", parent)}<ul class="sub"><li>{a("leren")}</li></ul></li>',
    ] + [f'<li>{a(k)}</li>' for k in ('verhuur', 'onderhoud', 'webshop', 'fotos', 'team', 'builds', 'contact')]
    menu = ''.join(
        a(k, 'sub-link' if k == 'leren' else '') for k in
        ('home', 'driftdagen', 'leren', 'verhuur', 'onderhoud', 'webshop', 'fotos', 'team', 'builds', 'contact'))
    return f'''<header class="nav" id="nav">
  <div class="wrap">
    <a class="logo" href="{R or './'}" aria-label="Wickedcars, naar de homepage"><img src="{R}assets/img/logo-word.png" alt="Wickedcars" width="91" height="22"></a>
    <ul>
      {chr(10).join("      " + i for i in items).strip()}
    </ul>
    <a class="btn btn-o" href="{WA}" target="_blank" rel="noopener">App ons</a>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="menu">Menu</button>
  </div>
</header>
<nav class="menu" id="menu" aria-label="Menu">
  {menu}
  <a href="{WA}" target="_blank" rel="noopener">App ons op 035 203 1033</a>
</nav>'''


def footer_html(R):
    links = ''.join(f'<a href="{R}{f}">{l}</a>' for k, f, l in PAGES if k not in ('home', 'leren'))
    return f'''<footer>
  <div class="wrap">
    <img src="{R}assets/img/logo-word.png" alt="Wickedcars" width="74" height="18">
    <span>KvK 68758294, BTW NL002262189B90</span>
    <nav aria-label="Voetnavigatie">{links}<a href="https://www.wickedcars.nl/algemene-voorwaarden/">Algemene voorwaarden</a><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a></nav>
    <span>Circuitfoto's door Sell Pictures</span>
  </div>
</footer>'''


OG_IMG = {'home': 'hero-wall.jpg', 'driftdagen': 'three-cars.jpg', 'leren': 'tandem.jpg', 'verhuur': 'rental-compact.jpg',
          'onderhoud': 'yard.jpg', 'webshop': 'pan-black.jpg', 'fotos': 'panorama.jpg', 'team': 'smoke.jpg', 'builds': 'harness.jpg', 'contact': 'wall-pair.jpg'}

BUSINESS = {
    '@type': 'AutoRepair', '@id': SITE + '#bedrijf', 'name': 'Wickedcars', 'url': SITE,
    'image': SITE + 'assets/img/hero-wall.jpg', 'logo': SITE + 'assets/img/logo-word.png',
    'description': 'BMW-specialist in Hilversum voor onderhoud, motorswaps en reparatie. Drifttraining op Midland Circuit Lelystad en gebruikte BMW-onderdelen.',
    'telephone': '+31352031033', 'email': 'info@wickedcars.nl', 'vatID': 'NL002262189B90',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Franciscusweg 349-A', 'postalCode': '1216 SL',
                'addressLocality': 'Hilversum', 'addressCountry': 'NL'},
    'geo': {'@type': 'GeoCoordinates', 'latitude': 52.2123, 'longitude': 5.1462},
    'areaServed': 'Nederland', 'brand': {'@type': 'Brand', 'name': 'BMW'},
    'sameAs': [FB, IG],
}

EXTRA_LD = {
    'team': {'@type': 'Person', '@id': SITE + 'team/#frank', 'name': 'Frank Voorderhake', 'jobTitle': 'Eigenaar',
             'worksFor': {'@id': SITE + '#bedrijf'}, 'url': SITE + 'team/',
             'award': ['Dutch Drift League kampioen 2021 en 2022', 'NDC-rijder 2023, 2024 en 2025',
                       'Winnaar Driftmadness 2023']},
    'leren': {'@type': 'Service', 'name': 'Drifttraining', 'serviceType': 'Drifttraining',
              'provider': {'@id': SITE + '#bedrijf'}, 'areaServed': 'Midland Circuit, Lelystad',
              'offers': {'@type': 'Offer', 'price': '240', 'priceCurrency': 'EUR',
                         'description': 'Per persoon, van 11:30 tot 16:30, in een BMW 325i E46 of je eigen auto. Vanaf 18 jaar met rijbewijs B.'}},
    'verhuur': {'@type': 'OfferCatalog', 'name': 'Verhuur', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n}, 'seller': {'@id': SITE + '#bedrijf'},
         'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': pr, 'priceCurrency': 'EUR'}}
        for n, pr in (('Driftauto', 500), ('Tracktools', 500), ('Oprijwagen', 100), ('Trailer', 40))]},
}


def ld_json(key, title):
    import json
    url = SITE + FOLDER[key]
    graph = [BUSINESS, {'@type': 'WebPage', '@id': url, 'url': url, 'name': title, 'inLanguage': 'nl-NL',
                        'about': {'@id': SITE + '#bedrijf'}}]
    if key != 'home':
        crumbs = [('Home', SITE)]
        if key == 'leren':
            crumbs.append(('Driftdagen', SITE + FOLDER['driftdagen']))
        crumbs.append((LABEL[key].replace('&amp;', '&'), url))
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]})
    if key in EXTRA_LD:
        graph.append(EXTRA_LD[key])
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>'


def page(key, title, desc, body, scripts=(), og=None):
    R = '' if key == 'home' else '../'
    scripts_html = '\n'.join(f'<script src="{R}assets/{s}"></script>' for s in scripts)
    url = SITE + FOLDER[key]
    html = f'''<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0E0E0F">
<meta property="og:site_name" content="Wickedcars">
<meta property="og:locale" content="nl_NL">
<meta property="og:title" content="{og or title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}assets/img/{OG_IMG[key]}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
{ld_json(key, title)}
<link rel="icon" href="{R}assets/img/favicon.jpg">
{('<link rel="preload" as="image" href="' + R + 'assets/video/poster.jpg">') if key == 'home' else ''}
<link href="{R}fonts/archivo-big-shoulders-display-1551d5.css" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/site.css?v={ASSET_V}">
</head>
<body>

{nav_html(key, R)}

<main id="top">
{body.replace('{R}', R)}
</main>

{footer_html(R)}

<script src="{R}assets/site.js?v={ASSET_V}"></script>
{scripts_html}
</body>
</html>
'''
    out_dir = os.path.join(ROOT, FOLDER[key])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'index.html'), 'w') as f:
        f.write(html)


# ---------- shared blocks ----------
TRAIN = '''<section class="train {extra}">
  <div class="wrap">
    <div class="band rv">
      <div class="price"><b>€240</b><span>per persoon<br>van 11:30 tot 16:30</span></div>
      <div>
        <h3>Drifttraining</h3>
        <ul>
          <li>Midland Circuit Lelystad</li>
          <li>Geprepareerde BMW 325i E46</li>
          <li>Of rij in je eigen auto</li>
          <li>Vanaf 18 jaar met rijbewijs B</li>
        </ul>
      </div>
      <div class="when">
        <h4>Volgende data</h4>
        <div id="slots"></div>
        <p class="next-hint" id="bookHint">Kies een datum. Je boekt je plek op wickedcars.nl.</p>
        <a class="btn btn-o book" id="bookBtn" href="https://www.wickedcars.nl/product/driften/" target="_blank" rel="noopener">Boek je trainingsdag</a>
      </div>
    </div>
  </div>
</section>'''

CAUSE = '''<section class="cause">
  <img src="{R}assets/img/winactie.jpg" alt="Het Wickedcars-team bij de auto's in Hilversum" loading="lazy">
  <div class="wrap">
    <div class="txt rv">
      <h2>Win een BMW&nbsp;1&nbsp;Serie.</h2>
      <p>Een winactie voor het Diabetes Fonds. Selma van Sell Designs kreeg een jaar geleden de diagnose diabetes type 1. Met deze actie zetten we daar samen iets positiefs tegenover.</p>
      <div class="figs"><div><b>€2,50</b><span>per lot</span></div><div><b>100%</b><span>gaat naar het Diabetes Fonds</span></div></div>
      <p class="next-hint">Je bestelt de loten op wickedcars.nl.</p>
      <a class="btn btn-o" href="https://www.wickedcars.nl/product/lootje/" target="_blank" rel="noopener">Koop loten voor het Diabetes Fonds</a>
    </div>
  </div>
</section>'''

GROUPS = '''<div class="groups rv">
        <div><h3>Onderhoud</h3><ul><li>Periodiek onderhoud</li><li>Banden wisselen</li><li>Uitlijnen</li><li>Rem-upgrades</li></ul></div>
        <div><h3>Motor en techniek</h3><ul><li>Motorswaps</li><li>Diverse ombouwen</li><li>Laswerkzaamheden</li></ul></div>
        <div><h3>Elektronica</h3><ul><li>Uitlezen</li><li>Programmeren</li><li>EWS uitschrijven</li></ul></div>
        <div><h3>Alle merken</h3><ul><li>BMW is ons vak</li><li>Maar elk merk is welkom</li></ul></div>
      </div>'''

PRICES = f'''<ul class="prices rv">
      <li><b>Driftauto</b><span>Voor een driftdag of trackday</span><em><small>vanaf</small>€500</em></li>
      <li><b>Tracktools</b><span>Alles om je auto circuitklaar te maken</span><em><small>vanaf</small>€500</em></li>
      <li><b>Oprijwagen</b><span>Je auto veilig naar het circuit</span><em><small>vanaf</small>€100</em></li>
      <li><b>Trailer</b><span>Voor onderdelen, banden of een project</span><em><small>vanaf</small>€40</em></li>
    </ul>'''

LINES = f'''<div class="lines {{cls}}">
        <div>Adres<span>Franciscusweg 349-A<br>1216 SL Hilversum</span></div>
        <div>Bellen of WhatsApp<a href="tel:+31352031033">035 203 1033</a></div>
        <div>Mail<a href="mailto:info@wickedcars.nl">info@wickedcars.nl</a></div>
        <div>Instagram<a href="{IG}" target="_blank" rel="noopener">@wickedcars_nl</a></div>
        <div>Facebook<a href="{FB}" target="_blank" rel="noopener">wickedcars.nl</a></div>
      </div>'''


def g(src, alt, cls, wm=True, pos=None):
    style = f' style="object-position:{pos}"' if pos else ''
    return f'<figure class="{cls}{" wm" if wm else ""}"><img src="{{R}}assets/img/{src}" alt="{alt}" loading="lazy"{style}></figure>'


TITLES = '''<ul class="prices titles rv">
      <li><b>Dutch Drift League kampioen</b><em>2021 en 2022</em></li>
      <li><b>NDC-rijder</b><em>2023, 2024 en 2025</em></li>
      <li><b>Winnaar Driftmadness</b><em>2023</em></li>
    </ul>'''


def champ(cta):
    return f'''<section class="champ">
  <div class="wrap">
    <div>
      <h2 class="rv">Leer driften van een tweevoudig kampioen.</h2>
      <p class="rv">Frank Voorderhake won de Dutch Drift League in 2021 en 2022. Hij rijdt de wedstrijden. Op Midland Circuit Lelystad geven we drifttraining.</p>
      <p class="rv">{cta}</p>
    </div>
    {TITLES}
  </div>
</section>'''


CHAMP_HOME = champ('Wil je meer weten over Frank? <a class="next-link" href="team/">Lees hoe hij rijdt en bouwt.</a>')
CHAMP_LEREN = champ('Wil je meer weten over Frank? <a class="next-link" href="../team/">Lees hoe hij rijdt en bouwt.</a>')

IGROW = f'''<section class="igrow">
  <div class="wrap">
    <div class="top">
      <h2 class="rv">Op Instagram.</h2>
      <p class="credit" style="margin:0"><a class="next-link" href="{IG}" target="_blank" rel="noopener">Volg @wickedcars_nl op Instagram.</a></p>
    </div>
    <div class="row rv">
      <a class="wm" href="{IG}" target="_blank" rel="noopener"><img src="assets/img/smoke.jpg" alt="Zwarte BMW driftend in een wolk rook" loading="lazy"></a>
      <a class="wm" href="{IG}" target="_blank" rel="noopener"><img src="assets/img/stripe-wet.jpg" alt="BMW met oranje streep op nat asfalt" loading="lazy"></a>
      <a class="wm" href="{IG}" target="_blank" rel="noopener"><img src="assets/img/wet-pair.jpg" alt="Groene en grijze BMW in een natte bocht" loading="lazy"></a>
      <a class="wm" href="{IG}" target="_blank" rel="noopener"><img src="assets/img/pair-golden.jpg" alt="Twee BMW's van Wickedcars Rental naast elkaar" loading="lazy"></a>
    </div>
    <p class="credit">Foto's uit ons archief. Op Instagram vind je de nieuwste.</p>
  </div>
</section>'''


# ---------- HOME ----------
home = f'''
<section class="hero">
  <div class="hero-bg" role="img" aria-label="Driftende BMW's van Wickedcars op het circuit">
    <video id="heroVideo" muted loop playsinline preload="metadata" poster="assets/video/poster.jpg" aria-hidden="true" data-portrait="assets/video/hero-1080x1350.mp4" data-webm="assets/video/hero-1920x1080.webm" data-mp4="assets/video/hero-1920x1080.mp4"></video>
  </div>
  <div class="wrap">
    <div class="hero-in">
      <h1><span>We fixen je</span><span class="o">wicked car.</span></h1>
      <p>BMW-specialist in Hilversum. Onderhoud, motorswaps en reparatie. Andere merken zijn ook welkom.</p>
      <p class="next-hint">Vul je kenteken in. Je bericht opent in WhatsApp, dan kun je het nog aanpassen.</p>
      <div class="ctas">
        <a class="btn btn-o" href="onderhoud-reparatie/#afspraak">Plan je beurt via WhatsApp</a>
      </div>
    </div>
  </div>
</section>

{CHAMP_HOME}

<section class="intro">
  <div class="wrap">
    <div class="rv">
      <p class="statement">We sleutelen aan BMW's, we bouwen driftauto's en we rijden er zelf mee. <em>Daarom weten we wat een auto aankan.</em></p>
      <p>Kom je voor een beurt, dan krijg je dezelfde aandacht als onze eigen wagens. Gaat er iets mis, dan hoor je eerlijk wat het kost voordat we beginnen.</p>
    </div>
    <figure class="rv">
      <img src="assets/img/intro-pair.jpg" alt="Twee driftauto's van Wickedcars, een groene en een roze BMW E36, naast elkaar langs de muur" loading="lazy" width="1600" height="853">
    </figure>
  </div>
</section>

<section class="shop">
  <div class="wrap">
    <div>
      <h2 class="rv">Motorische problemen?</h2>
      <p class="lead rv">Wij lossen ze graag voor je op. Andere garages vragen vaak de hoofdprijs. Bij ons ben je voordeliger uit.</p>
      {GROUPS}
      <p class="rv" style="margin-top:34px">Benieuwd wat we allemaal doen? <a class="next-link" href="onderhoud-reparatie/">Bekijk onderhoud en reparatie.</a></p>
    </div>
    <figure class="rv teaser-photo"><img src="assets/img/cage.jpg" alt="Interieur van een driftauto met oranje rolkooi en kuipstoelen" loading="lazy" width="1400" height="788"></figure>
  </div>
</section>

<section class="rent rev">
  <div class="ph wm"><img src="assets/img/tandem.jpg" alt="Twee BMW's driften zij aan zij door een bocht" loading="lazy"></div>
  <div class="bd">
    <h2 class="rv">Leer driften.</h2>
    <div class="big">€240</div>
    <p>Per persoon, van 11:30 tot 16:30 op Midland Circuit in Lelystad. Je begint bij nul en gaat naar huis met een volle ronde dwars.</p>
    <p class="next-hint">Bekijk hoe de dag gaat en kies een datum.</p>
    <div class="links"><a class="btn btn-o" href="leren-driften/#boeken">Boek je trainingsdag</a></div>
    <p class="next-after">Liever eerst kijken? <a class="next-link" href="driftdagen/">Bekijk de driftagenda.</a></p>
  </div>
</section>

<section class="rates">
  <div class="wrap">
    <div>
      <h2 class="rv">Te huur.</h2>
      <p class="next-hint">Stuur wat je wilt huren en voor welke datum.</p>
      <a class="btn btn-o" href="{WA_RENT}" target="_blank" rel="noopener">Vraag beschikbaarheid via WhatsApp</a>
      <p class="next-after">Eerst de details? <a class="next-link" href="verhuur/">Bekijk de verhuur.</a></p>
    </div>
    <ul class="rv">
      <li><b>Driftauto</b><em><small>vanaf</small>€500</em></li>
      <li><b>Tracktools</b><em><small>vanaf</small>€500</em></li>
      <li><b>Oprijwagen</b><em><small>vanaf</small>€100</em></li>
      <li><b>Trailer</b><em><small>vanaf</small>€40</em></li>
    </ul>
  </div>
</section>

<section class="shop-teaser">
  <div class="wrap">
    <div class="parts-top">
      <h2 class="rv">Onderdelen op voorraad.</h2>
      <p class="rv">Gebruikte en nieuwe onderdelen, vooral voor de oudere BMW. Staat het er niet tussen? Vraag het, vaak hebben we het nog liggen.</p>
    </div>
    <div class="grid" id="teaserGrid" aria-live="polite"></div>
    <div class="grid-foot"><p class="next-hint">Zoek op chassis of motorcode. Staat het er niet tussen, vraag het ons.</p><a class="btn btn-o" href="webshop/">Zoek je onderdeel</a></div>
  </div>
</section>

<section class="fotos-teaser">
  <div class="mosaic">
    <figure class="m-main wm"><img src="assets/img/hero-wall.jpg" alt="Grijze BMW E36 met oranje streep in een natte bocht" loading="lazy"></figure>
    <div class="m-text"><h2>Foto's en video's.</h2><p><a class="next-link" href="fotos-videos/">Bekijk alle foto's en video's.</a></p></div>
    <figure class="wm"><img src="assets/img/compact-track.jpg" alt="BMW Compact met Wickedcars-beletttering in een bocht" loading="lazy"></figure>
    <figure class="wm"><img src="assets/img/green-pink.jpg" alt="Groene en roze BMW E36 langs de muur" loading="lazy"></figure>
  </div>
</section>

{IGROW}

<section class="mail-cta">
  <div class="wrap">
    <div><h2>Spot de sticker.</h2><p>Zie je onze sticker op een auto? Stuur ons de foto via WhatsApp.</p></div>
    <div class="links"><a class="btn btn-o" href="{WA_STICKER}" target="_blank" rel="noopener">Stuur je foto via WhatsApp</a></div>
  </div>
</section>

{CAUSE}

<section class="strip">
  <div class="wrap">
    <h2>Kom langs.</h2>
    <div class="lines"><a href="tel:+31352031033">035 203 1033</a><a href="mailto:info@wickedcars.nl">info@wickedcars.nl</a><span>Franciscusweg 349-A, Hilversum</span></div>
    <p class="next-after" style="margin:0">Weten hoe je er komt? <a class="next-link" href="contact/">Bekijk de route.</a></p>
  </div>
</section>
'''.replace('beletttering', 'belettering')
page('home', 'BMW-specialist en drifttraining in Hilversum | Wickedcars',
     'BMW-onderhoud en motorswaps in Hilversum. Leer driften van een tweevoudig Dutch Drift League kampioen op Midland Circuit Lelystad.',
     home, ['data/products.js', 'parts.js'], og='Wickedcars | We fixen je wicked car')

# ---------- ONDERHOUD ----------
ond = f'''
<section class="page-head">
  <div class="wrap">
    <h1>Motorische problemen?</h1>
    <div>
      <p>Wij lossen ze graag voor je op. Andere garages vragen vaak de hoofdprijs. Bij ons ben je voordeliger uit.</p>
      <p style="margin-top:22px">Klaar om te plannen? <a class="next-link" href="#afspraak">Vul je kenteken in.</a></p>
    </div>
  </div>
</section>

<section class="jobs">
  <div class="wrap">
    <div class="job">
      <div class="ph rv"><img src="{{R}}assets/img/yard.jpg" alt="Auto's en een bestelbus op het terrein van Wickedcars" loading="lazy"></div>
      <div class="rv">
        <h2>Onderhoud.</h2>
        <p>Kom je voor een beurt, dan krijg je dezelfde aandacht als onze eigen wagens. Gaat er iets mis, dan hoor je eerlijk wat het kost voordat we beginnen.</p>
        <ul><li>Periodiek onderhoud</li><li>Banden wisselen</li><li>Uitlijnen</li><li>Rem-upgrades</li></ul>
      </div>
    </div>
    <div class="job rev">
      <div class="ph rv"><img src="{{R}}assets/img/cage.jpg" alt="Interieur van een driftauto met oranje rolkooi en kuipstoelen" loading="lazy"></div>
      <div class="rv">
        <h2>Motorswaps en ombouw.</h2>
        <p>We sleutelen aan BMW's, we bouwen driftauto's en we rijden er zelf mee. Daarom weten we wat een auto aankan.</p>
        <ul><li>Motorswaps</li><li>Diverse ombouwen</li><li>Laswerkzaamheden</li></ul>
      </div>
    </div>
    <div class="job">
      <div class="ph rv"><img src="{{R}}assets/img/interior-seats.jpg" alt="Interieur van een BMW met kuipstoelen" loading="lazy"></div>
      <div class="rv">
        <h2>Uitlezen en programmeren.</h2>
        <p>Ook voor de elektronica kun je bij ons terecht.</p>
        <ul><li>Uitlezen</li><li>Programmeren</li><li>EWS uitschrijven</li></ul>
      </div>
    </div>
    <div class="notes rv">
      <div><h2>Alle merken.</h2><p>BMW is ons vak. Maar elk merk is welkom.</p></div>
      <div><h2>Eerlijk over de prijs.</h2><p>Gaat er iets mis, dan hoor je eerlijk wat het kost voordat we beginnen.</p></div>
    </div>
  </div>
</section>

<section class="book" id="afspraak">
  <div class="wrap">
    <div>
      <h2 class="rv">Afspraak maken.</h2>
      <p class="lead rv">Vul in wat je weet. Je bericht opent in WhatsApp, dan kun je het nog aanpassen voor je het verstuurt.</p>
      <p class="lead rv" style="margin-top:14px">Liever bellen? <a class="more" href="tel:+31352031033">035 203 1033</a></p>
    </div>
    <div class="form-box rv">
      <form class="form" id="bookForm" novalidate>
        <div class="field"><label for="f-plate">Kenteken</label><input class="plate" id="f-plate" name="plate" placeholder="XX-123-X" autocomplete="off" maxlength="10"></div>
        <div class="field"><label for="f-car">Merk en model</label><input id="f-car" name="car" placeholder="BMW E46 320i"></div>
        <div class="field full"><label for="f-job">Wat moet er gebeuren?</label>
          <select id="f-job" name="job"><option>Onderhoud</option><option>Motorswap</option><option>Reparatie of storing</option><option>Uitlezen of programmeren</option><option>Uitlijnen of banden</option><option>Iets anders</option></select></div>
        <div class="field full"><label for="f-note">Toelichting</label><textarea id="f-note" name="note" rows="3" placeholder="Bijvoorbeeld: motorlampje brandt sinds gisteren"></textarea><small>Niet verplicht, maar zo kunnen we je meteen goed antwoorden.</small></div>
        <p class="next-hint">Je bericht opent in WhatsApp. Daar druk je zelf op verzenden.</p>
        <button class="btn btn-o" type="submit">Verder in WhatsApp</button>
        <p class="alt">Of mail <a href="mailto:info@wickedcars.nl">info@wickedcars.nl</a></p>
      </form>
    </div>
  </div>
</section>
'''
page('onderhoud', 'BMW onderhoud en reparatie in Hilversum | Wickedcars',
     'Onderhoud, motorswaps, ombouwen, uitlezen en programmeren bij Wickedcars in Hilversum. BMW is ons vak, elk merk is welkom. Maak een afspraak met je kenteken.',
     ond, ['book.js'])

# ---------- DRIFTDAGEN ----------
drift = f'''
<section class="page-head">
  <div class="wrap">
    <h1>Driftdagen.</h1>
    <p>Hier rijden we dit seizoen.</p>
  </div>
</section>

<section class="agenda" id="agenda" style="padding-top:clamp(40px,5vw,70px)">
  <div class="wrap">
    <div class="side">
      <h2 class="rv">Agenda.</h2>
    </div>
    <div class="board rv" id="board" data-img="{{R}}assets/img/headon-stripe.jpg"></div>
  </div>
</section>

{TRAIN.format(extra='alone')}

<section class="mail-cta">
  <div class="wrap">
    <div><h2>Organiseer je een driftevent?</h2><p>Mail ons en we zetten het erbij. <a class="next-link" href="mailto:info@wickedcars.nl?subject=Driftevent">Mail je event naar info@wickedcars.nl.</a></p></div>
  </div>
</section>
'''
page('driftdagen', 'Driftdagen en drift events | Wickedcars',
     'Agenda met driftdagen en events, en de drifttraining van Wickedcars op Midland Circuit Lelystad voor 240 euro per persoon.',
     drift, ['dates.js'])

# ---------- LEREN DRIFTEN ----------
leren = f'''
<section class="page-head">
  <div class="wrap">
    <h1>Zo gaat een trainingsdag.</h1>
    <p>Op de mid-oval van Midland Circuit in Lelystad. Je begint bij nul en gaat naar huis met een volle ronde dwars.</p>
  </div>
</section>

{CHAMP_LEREN}

<section class="story" id="driften">
  <div class="pin" style="margin-top:0">
    <div class="stage">
      <div class="stage-copy">
        <div class="step on"><img src="{{R}}assets/img/three-cars-m.jpg" alt="Drie BMW's op Midland Circuit" loading="lazy"><h3>Aankomen op Midland.</h3><p>Om 11:30 uitleg van onze instructeurs. Zij driften zelf al jaren en leggen het rustig uit.</p></div>
        <div class="step"><img src="{{R}}assets/img/headon-stripe-m.jpg" alt="BMW met oranje streep in een bocht" loading="lazy"><h3>Gas, stuur, tegensturen.</h3><p>Eerst oefen je één bocht tot hij goed voelt. Veilig en gecontroleerd.</p></div>
        <div class="step"><img src="{{R}}assets/img/tandem-m.jpg" alt="Twee BMW's driften naast elkaar" loading="lazy"><h3>Een volle ronde.</h3><p>Dan de rest. Bocht voor bocht bouw je het op, tot je de hele ronde zijwaarts rijdt.</p></div>
        <div class="step"><img src="{{R}}assets/img/harness.jpg" alt="Kuipstoel met oranje zespuntsgordels" loading="lazy"><h3>BMW 325i E46.</h3><p>Speciaal gebouwd om te driften: kuipstoelen, zespuntsgordels, lockkit en een hydraulische handrem. Je eigen auto mag ook.</p></div>
      </div>
      <div class="stage-media" aria-hidden="true">
        <div class="frame wm on"><img src="{{R}}assets/img/three-cars.jpg" alt="Drie BMW driftauto's van Wickedcars op Midland Circuit"></div>
        <div class="frame wm"><img src="{{R}}assets/img/headon-stripe.jpg" alt="BMW van Wickedcars dwars in de bocht" loading="lazy"></div>
        <div class="frame wm"><img src="{{R}}assets/img/tandem.jpg" alt="Twee BMW's van Wickedcars driften zij aan zij" loading="lazy"></div>
        <div class="frame"><img src="{{R}}assets/img/harness.jpg" alt="Interieur van de BMW 325i E46 met kuipstoelen en gordels" loading="lazy"></div>
      </div>
    </div>
    <div class="sentinels" aria-hidden="true"><div data-i="0"></div><div data-i="1"></div><div data-i="2"></div><div data-i="3"></div></div>
  </div>
</section>

<div id="boeken"></div>
{TRAIN.format(extra='')}

<section class="mail-cta">
  <div class="wrap">
    <div><h2>Wanneer rijden we?</h2><p>In de agenda staan de volgende driftdagen en events.</p></div>
    <p class="next-after">Liever eerst kijken? <a class="next-link" href="{{R}}driftdagen/">Bekijk de driftagenda.</a></p>
  </div>
</section>
'''
page('leren', 'Leren driften op Midland Circuit Lelystad | Wickedcars',
     'Leer driften van een tweevoudig Dutch Drift League kampioen. Op Midland Circuit Lelystad, 240 euro per persoon, van 11:30 tot 16:30.',
     leren, ['story.js', 'dates.js'])

# ---------- VERHUUR ----------
verhuur = f'''
<section class="page-head">
  <div class="wrap">
    <h1>Te huur.</h1>
    <p>Alles voor een driftdag of trackday, en om je auto er veilig naartoe te brengen.</p>
  </div>
</section>

<section class="rent">
  <div class="ph"><img src="{{R}}assets/img/rental-compact.jpg" alt="Zwarte BMW Compact met Wickedcars Rental-belettering" loading="lazy"></div>
  <div class="bd">
    {PRICES}
    <p class="next-hint">Stuur wat je wilt huren en voor welke datum.</p>
    <div><a class="btn btn-o" href="{WA_RENT}" target="_blank" rel="noopener">Vraag beschikbaarheid via WhatsApp</a></div>
  </div>
</section>

<section class="gal">
  <div class="wrap">
    <div class="g">
      {g('pair-golden.jpg', 'Twee BMW\'s van Wickedcars Rental naast elkaar, een donkere met oranje velgen en een zilveren', 'c4r2')}
      {g('pan-black.jpg', 'Zwarte BMW met oranje velgen in een bocht, meegetrokken foto', 'c2r1')}
      {g('pan-silver.jpg', 'Zilveren BMW in een bocht, meegetrokken foto', 'c2r1')}
    </div>
  </div>
</section>
'''
page('verhuur', 'Driftauto, oprijwagen en trailer huren | Wickedcars',
     'Huur een driftauto, tracktools, een oprijwagen of een trailer bij Wickedcars in Hilversum. Prijzen vanaf 40 euro.',
     verhuur)

# ---------- WEBSHOP ----------
web = f'''
<section class="shop-top">
  <div class="wrap">
    <div class="parts-top">
      <h1 class="rv">Op voorraad.</h1>
      <p class="rv">Gebruikte en nieuwe onderdelen, vooral voor de oudere BMW. Kies je chassis of zoek op motorcode. Staat het er niet tussen? Vraag het, vaak hebben we het nog liggen. Bestellen doe je in <a href="https://www.wickedcars.nl/shop/" target="_blank" rel="noopener">onze webshop</a>.</p>
    </div>
  </div>
</section>

<section class="parts inner" id="onderdelen">
  <div class="wrap">
    <div class="tabs" id="tabs" role="tablist" aria-label="Chassis"></div>
    <div class="finder">
      <div><label class="sr" for="q">Zoek een onderdeel</label><input id="q" type="search" placeholder="Zoek op onderdeel of motorcode, bijvoorbeeld M52 of draagarm"></div>
      <div><label class="sr" for="cat">Categorie</label><select id="cat"></select></div>
    </div>
    <div class="grid" id="grid" aria-live="polite"></div>
    <div class="grid-foot">
      <p id="info"></p>
      <div class="foot-next">
        <button class="next-link" id="more" type="button">Toon meer onderdelen</button>
        <p class="next-hint">Gevonden wat je zoekt? Je bestelt in de webshop op wickedcars.nl.</p>
        <a class="btn btn-o" href="https://www.wickedcars.nl/shop/" target="_blank" rel="noopener">Bestel in de webshop</a>
      </div>
    </div>
  </div>
</section>
'''
page('webshop', 'Gebruikte BMW-onderdelen voor E30 tot E46 | Wickedcars',
     'Zoek gebruikte en nieuwe BMW-onderdelen voor E30, E36, E39 en E46 uit de voorraad van Wickedcars. Bestel in de webshop of vraag het via WhatsApp.',
     web, ['data/products.js', 'parts.js'])

# ---------- FOTO'S EN VIDEO'S ----------
fotos = f'''
<section class="page-head">
  <div class="wrap">
    <h1>Foto's en video's.</h1>
    <p>Onze auto's op het circuit en ernaast.</p>
  </div>
</section>

<section class="gal">
  <div class="wrap">
    <div class="g" style="grid-auto-flow:dense">
      {g('hero-wall.jpg', 'Grijze BMW E36 met oranje streep in een natte bocht', 'c4r2')}
      {g('cage.jpg', 'Oranje rolkooi en kuipstoelen in een driftauto', 'c2r1', False)}
      {g('smoke.jpg', 'Zwarte BMW driftend in een wolk rook', 'c2r1')}
      {g('harness.jpg', 'Stuur, dashboard en oranje rolkooi van een driftauto', 'c2r2', False)}
      {g('green-pink.jpg', 'Groene en roze BMW E36 langs de muur', 'c4r2')}
      {g('three-cars.jpg', 'Drie BMW\'s driften naast elkaar op Midland Circuit', 'c6r2', True, '50% 55%')}
      {g('tandem.jpg', 'Twee BMW\'s driften zij aan zij', 'c3r2')}
      {g('wet-pair.jpg', 'Groene en grijze BMW in een natte bocht', 'c3r2')}
      {g('interior-seats.jpg', 'Interieur van een BMW met kuipstoelen', 'c2r2', False)}
      {g('stripe-wet.jpg', 'BMW met oranje streep op nat asfalt', 'c2r2')}
      {g('compact-track.jpg', 'BMW Compact met Wickedcars-belettering in een bocht', 'c2r1')}
      {g('compact-wet.jpg', 'BMW Compact in een natte bocht', 'c2r1')}
      {g('pan-black.jpg', 'Zwarte BMW met oranje velgen, meegetrokken foto', 'c3r1')}
      {g('pan-silver.jpg', 'Zilveren BMW, meegetrokken foto', 'c3r1')}
      {g('yard.jpg', 'Auto\'s en een bestelbus op het terrein van Wickedcars', 'c4r2', False)}
      {g('wall-pair.jpg', 'Twee BMW\'s langs de betonnen muur', 'c2r1', False)}
      {g('pair-golden.jpg', 'Twee BMW\'s van Wickedcars Rental naast elkaar', 'c2r1')}
      {g('headon-stripe.jpg', 'BMW met oranje streep dwars door een bocht', 'c3r2')}
      {g('rental-compact.jpg', 'Zwarte BMW Compact met Wickedcars Rental-belettering', 'c3r2', False)}
    </div>
    <p class="credit">Circuitfoto's door Sell Pictures.</p>
  </div>
</section>

<section class="sticker" id="sticker">
  <div class="wrap">
    <div class="side">
      <h2 class="rv">Spot de sticker.</h2>
      <ul class="rv"><li>Zie je een Wickedcars-sticker op een auto?</li><li>Maak een foto.</li><li>Stuur hem via WhatsApp.</li></ul>
      <a class="btn btn-o" href="{WA_STICKER}" target="_blank" rel="noopener">Stuur je foto via WhatsApp</a>
    </div>
    <div class="wall rv">
      <span></span><span></span><span></span>
      <p>De muur is nog leeg. Stuur de eerste foto.</p>
    </div>
  </div>
</section>

<section class="film">
  <div class="wrap">
    <video controls muted loop playsinline preload="none" poster="{{R}}assets/video/poster.jpg"><source src="{{R}}assets/video/hero-1920x1080.webm" type="video/webm"><source src="{{R}}assets/video/hero-1920x1080.mp4" type="video/mp4"></video>
  </div>
</section>

<section class="social">
  <div class="wrap">
    <a href="{IG}" target="_blank" rel="noopener"><b>Instagram</b><span>@wickedcars_nl</span></a>
    <a href="{FB}" target="_blank" rel="noopener"><b>Facebook</b><span>wickedcars.nl</span></a>
  </div>
</section>
'''
page('fotos', 'Foto\'s en video\'s van onze driftauto\'s | Wickedcars',
     'Foto\'s en video van de driftauto\'s van Wickedcars op het circuit. Volg ons op Instagram en Facebook voor meer.',
     fotos)

# ---------- CONTACT ----------
contact = f'''
<section class="contact inner" id="contact">
  <div class="wrap">
    <div>
      <h1 class="rv" style="margin-bottom:26px">Kom langs.</h1>
      {LINES.format(cls='big-lines')}
      <p class="next-hint">Stuur je vraag via WhatsApp. Of bel 035 203 1033.</p>
      <div class="actions"><a class="btn btn-o" href="{WA}" target="_blank" rel="noopener">Stuur je vraag via WhatsApp</a></div>
      <p class="next-after">Liever mailen? <a class="next-link" href="mailto:info@wickedcars.nl">Mail info@wickedcars.nl.</a></p>
    </div>
    <div class="map">
      <iframe title="Kaart van Wickedcars aan de Franciscusweg in Hilversum" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox=5.1361%2C52.2073%2C5.1561%2C52.2173&amp;layer=mapnik&amp;marker=52.2123%2C5.1462"></iframe>
    </div>
  </div>
</section>
'''
page('contact', 'Contact en route | Wickedcars Hilversum',
     'Wickedcars, Franciscusweg 349-A in Hilversum. Bel of app 035 203 1033, of mail info@wickedcars.nl.',
     contact)
# ---------- TEAM ----------
team = f'''
<section class="page-head">
  <div class="wrap">
    <h1>Frank Voorderhake.</h1>
    <p>Eigenaar en coureur van Wickedcars.</p>
  </div>
</section>

<section class="rent">
  <div class="ph wm"><img src="{{R}}assets/img/three-cars.jpg" alt="Drie BMW driftauto's van Wickedcars op Midland Circuit" loading="lazy" style="object-position:50% 55%"></div>
  <div class="bd">
    <p>Frank runt de werkplaats in Hilversum. Hij rijdt zelf de wedstrijdauto's. Op Midland Circuit Lelystad geven we drifttraining.</p>
    {TITLES}
    <p class="next-hint">Rij mee op Midland Circuit Lelystad. Kies een datum.</p>
    <div class="links"><a class="btn btn-o" href="{{R}}leren-driften/#boeken">Boek je trainingsdag</a></div>
    <p class="next-after">Benieuwd wat we bouwen? <a class="next-link" href="{{R}}builds/">Bekijk onze builds.</a></p>
  </div>
</section>

<section class="social">
  <div class="wrap">
    <h2 class="rv">Samenwerkingen.</h2>
    <a href="https://www.instagram.com/selldesigns_/" target="_blank" rel="noopener"><b>Sell Designs</b><span>@selldesigns_ op Instagram</span></a>
    <a href="https://www.instagram.com/ecocarcleaners/" target="_blank" rel="noopener"><b>Eco Car Cleaners</b><span>@ecocarcleaners op Instagram</span></a>
  </div>
</section>
'''
page('team', 'Frank Voorderhake, eigenaar en coureur | Wickedcars',
     'Frank Voorderhake is eigenaar van Wickedcars en Dutch Drift League kampioen 2021 en 2022. NDC-rijder in 2023, 2024 en 2025.',
     team)

# ---------- BUILDS ----------
builds = f'''
<section class="page-head">
  <div class="wrap">
    <h1>Builds.</h1>
    <p>Volg de opbouw op Instagram.</p>
  </div>
</section>

<section class="rent rev build">
  <div class="ph"><img src="{{R}}assets/img/harness.jpg" alt="Interieur van een BMW 325i E46 met kuipstoel en oranje gordels. Dit is onze driftauto, niet de build zelf." loading="lazy"></div>
  <div class="bd">
    <h2 class="rv">BMW 318i E46 met M54&#8209;swap.</h2>
    <ul class="specs rv">
      <li><b>Auto</b><span>BMW 318i E46</span></li>
      <li><b>Motor</b><span>M54</span></li>
      <li><b>Donor</b><span>BMW X3 3.0i</span></li>
      <li><b>Gebouwd op</b><span>Bonaire</span></li>
      <li><b>Status</b><span>In opbouw</span></li>
    </ul>
    <p>Dit is een buildserie. De opbouw wordt gefilmd. <a class="next-link" href="{IG}" target="_blank" rel="noopener">Volg hem op Instagram.</a> Onderdelen voor je eigen build vind je in <a class="next-link" href="{{R}}webshop/">de webshop</a>.</p>
    <p class="credit">De foto toont onze driftauto, niet deze build.</p>
  </div>
</section>

<section class="mail-cta">
  <div class="wrap">
    <div><h2>Een swap laten doen?</h2><p>Motorswaps zijn ons vak. Vul je kenteken en wat je wilt laten doen in. Je bericht opent in WhatsApp.</p></div>
    <div class="links"><a class="btn btn-o" href="{{R}}onderhoud-reparatie/#afspraak">Plan je swap via WhatsApp</a></div>
  </div>
</section>
'''
page('builds', 'Builds: BMW 318i E46 met M54-swap | Wickedcars',
     'Volg de opbouw van een BMW 318i E46 met M54-swap uit een X3 3.0i, gebouwd op Bonaire. De opbouw wordt gefilmd.',
     builds)

with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for k, fo, _ in PAGES:
        f.write(f'  <url><loc>{SITE}{fo}</loc></url>\n')
    f.write('</urlset>\n')
print('ok')
