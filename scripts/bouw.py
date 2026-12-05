#!/usr/bin/env python3
"""Bouwt de statische pagina's van matchcheck.nl (header/footer gedeeld). Draai: python3 scripts/bouw.py"""
import json, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://matchcheck.nl"
TODAY = datetime.date.today().isoformat()

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#0f1b2d"/>'
        '<circle cx="12.5" cy="16" r="6.5" fill="none" stroke="#5be07a" stroke-width="2.6"/>'
        '<circle cx="19.5" cy="16" r="6.5" fill="none" stroke="#fff" stroke-width="2.6"/>'
        '<path d="M13.6 16.2l2.1 2.1 3.9-4.3" fill="none" stroke="#5be07a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
FAVICON = "data:image/svg+xml," + LOGO.replace('<svg ', "<svg xmlns='http://www.w3.org/2000/svg' ").replace('"', "'").replace("#", "%23").replace("<", "%3C").replace(">", "%3E")

SITES = {
 "wonen": ("Wonen en energie", "🏠", "#fff4e0", "Lagere energierekening, een comfortabel huis en de juiste subsidie. Wij vergelijken installaties, kosten en terugverdientijd.", [
   ("WarmtepompenMatch", "https://warmtepompenmatch.nl/", "Warmtepomp kiezen: hybride of volledig, kosten, ISDE-subsidie en offertes vergelijken."),
   ("ThuisaccuMatch", "https://thuisaccumatch.nl/", "Thuisbatterij kiezen en uitrekenen of hij loont nu de salderingsregeling stopt."),
   ("VerduurzaamMatch", "https://verduurzaammatch.nl/", "Isolatie, zonnepanelen en besparen: wat levert het op en wie doet het goed?")]),
 "ondernemen": ("Ondernemen", "💼", "#e8f1ff", "Software die past bij jouw bedrijf, zonder uren zoeken. Eerlijk vergeleken op prijs, functies en gemak.", [
   ("BoekhoudMatch", "https://boekhoudmatch.nl/", "Boekhoudprogramma vergelijken voor zzp en mkb: prijzen, functies en bankkoppeling."),
   ("ShopMatch", "https://shopmatch.nl/", "Webshopplatform kiezen: Shopify, Wix, WooCommerce en meer naast elkaar."),
   ("KassaMatch", "https://kassamatch.nl/", "Kassasysteem en pinautomaat kiezen voor winkel, horeca of salon."),
   ("ToolMatch", "https://toolmatch.nl/", "De (AI-)tools die je als ondernemer echt nodig hebt, op prijs en privacy gekozen.")]),
 "ai": ("AI op maat", "✨", "#f1ebff", "Een eigen AI-tool voor offertes, klantvragen of administratie. Eerst een gratis demo, daarna een vaste prijs.", [
   ("AI Tool Match", "https://aitoolmatch.nl/", "AI-tools en chatbots op maat voor het mkb, met een gratis werkende demo vooraf.")]),
 "simracing": ("Simracing", "🏁", "#ffeaea", "Van eerste stuurtje tot complete rig, en een community om samen te racen.", [
   ("SimracingMatch", "https://simracingmatch.com/", "Wheelbases, pedalen en rigs vergeleken (Engelstalig, voor heel Europa)."),
   ("Goodfellas Simracing", "https://www.goodfellassimracing.nl/", "Nederlandse iRacing-community met setups, raceverslagen en handige tools.")]),
}

NAV = [("/#themas", "sites"), ("/adverteren-en-samenwerken/", "adverteren"), ("/over-matchcheck/", "over ons")]

def head(title, desc, path, schema):
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:locale" content="nl_NL">
<meta name="theme-color" content="#0f1b2d">
<link rel="preload" href="/fonts/inter-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=5">
<link rel="icon" href="{FAVICON}">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Naar de inhoud</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/">{LOGO}Matchcheck</a>
  <nav>{''.join(f'<a href="{h}">{t}</a>' for h,t in NAV)}</nav>
</div></header>
<main id="main">
"""

def foot():
    cols = "".join(f'<div><h4>{v[0]}</h4>' + "".join(f'<a href="{u}">{n}</a>' for n,u,_ in v[4]) + '</div>' for v in SITES.values())
    return f"""</main>
<footer><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="/">{LOGO}Matchcheck</a><p>Wij helpen je de juiste keuze maken.</p></div>
    {cols}
    <div><h4>Matchcheck</h4><a href="/over-matchcheck/">Over Matchcheck</a><a href="/adverteren-en-samenwerken/">Adverteren en samenwerken</a><a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a><a href="/privacy/">Privacy</a></div>
  </div>
  <div class="legal">© 2026 Matchcheck · Uit Nederland · KvK 42213411</div>
</div></footer>
</body>
</html>
"""

ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": "Matchcheck", "url": BASE + "/", "email": "partners@matchcheck.nl",
       "address": {"@type": "PostalAddress", "addressCountry": "NL"},
       "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": "42213411"},
       "sameAs": [u for v in SITES.values() for _, u, _ in v[4]]}

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'
def faq_schema(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def write(path, html):
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(html)

# ---------- home ----------
HOME_FAQ = [
 ("Wat is Matchcheck?", "Matchcheck is het bedrijf achter tien vergelijkings- en kennissites, van warmtepompen en thuisbatterijen tot boekhoudsoftware en simracing. Elke site helpt je in een paar minuten de keuze te maken die bij jouw situatie past."),
 ("Kost het iets om de sites te gebruiken?", "Nee. Vergelijken, de keuzehulpen en alle uitleg zijn gratis. Wij verdienen soms een vergoeding als je via een link iets afneemt of een offerte aanvraagt. Jij betaalt daar niets extra voor."),
 ("Zijn de vergelijkingen onafhankelijk?", "De uitslag van een keuzehulp is altijd eerlijk en hangt alleen af van jouw antwoorden. Partners die ons betalen herken je aan het label Official Partner. Een vergoeding koopt nooit een betere beoordeling."),
 ("Welke sites horen bij Matchcheck?", "WarmtepompenMatch, ThuisaccuMatch, VerduurzaamMatch, BoekhoudMatch, ShopMatch, KassaMatch, ToolMatch, AI Tool Match, SimracingMatch en Goodfellas Simracing."),
 ("Ik ben een bedrijf. Kan ik adverteren of samenwerken?", "Ja. Je kunt een gesponsord artikel plaatsen, Official Partner worden of offerteaanvragen ontvangen. Mail naar partners@matchcheck.nl of lees de pagina Adverteren en samenwerken."),
 ("Kan ik een offerte aanvragen via Matchcheck?", "Dat doe je op de site van het onderwerp. Op WarmtepompenMatch, VerduurzaamMatch en ThuisaccuMatch vraag je gratis offertes aan bij installateurs bij jou in de buurt."),
]
COL = {"wonen": "#f58a1f", "ondernemen": "#2f7df6", "ai": "#7a4be0", "simracing": "#e5383b"}
tiles = ""
for key, (name, ic, col, intro, sites) in SITES.items():
    cards = "".join(f'<a class="tile" style="background:{COL[key]}" href="{u}"><strong>{n}</strong><span>{d}</span><em>Bekijk →</em></a>' for n, u, d in sites)
    tiles += f'<h3 class="th" id="thema-{key}"><span aria-hidden="true">{ic}</span> {name}</h3><div class="tiles n{len(sites)}">{cards}</div>'
SLIDES = [
 "Wij helpen je de <b>juiste keuze</b> maken: eerlijk vergeleken, in een paar minuten",
 "Warmtepomp, thuisbatterij of isolatie? Zie wat het kost, wat het oplevert en welke subsidie je krijgt",
 "Boekhoudprogramma, webshop, kassa of AI-tool: software die past bij jouw bedrijf",
 "Bedrijf of merk? Adverteer bij mensen die op het punt staan te kiezen",
]
slides = "".join(f'<p class="slide{" on" if i == 0 else ""}">{t}</p>' for i, t in enumerate(SLIDES))
dots = "".join(f'<button type="button" aria-label="Dia {i+1}"{" class=on" if i == 0 else ""}></button>' for i in range(len(SLIDES)))
home_schema = {"@context": "https://schema.org", "@graph": [ORG,
   {"@type": "WebSite", "name": "Matchcheck", "url": BASE + "/", "inLanguage": "nl-NL", "publisher": {"@id": BASE + "/#org"}},
   faq_schema(HOME_FAQ)]}
home = head("Matchcheck | Vergelijk en kies wat bij je past", "Matchcheck helpt je de juiste keuze maken: van warmtepomp en thuisbatterij tot boekhoudprogramma, kassasysteem en AI-tool. Tien gratis sites onder één dak.", "/", home_schema) + f"""
<div class="wrap">
<h1 class="sr">Matchcheck: vergelijk en kies wat bij je past</h1>
<div class="slider" aria-roledescription="carousel">
  <button type="button" class="arr prev" aria-label="Vorige">◀</button>
  {slides}
  <button type="button" class="arr next" aria-label="Volgende">▶</button>
  <div class="dots">{dots}</div>
</div>

<section id="themas">
  <h2>Vind jouw match</h2>
  {tiles}
</section>

<section class="duo">
  <div class="say"><p>Tien sites die je helpen kiezen. Gratis, eerlijk en zonder verkooppraatje.</p><a class="btn" href="#themas">Vind jouw match</a></div>
  <div class="pic" aria-hidden="true">{LOGO}</div>
</section>

<p class="band">Samenwerken? Mail <a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a></p>

<section class="duo dark">
  <div class="pic big" aria-hidden="true">📣</div>
  <div class="say"><h2>Adverteren en samenwerken</h2><p>Bereik mensen op het moment dat ze een warmtepomp, boekhoudprogramma of simrig kiezen. Met een gesponsord artikel, een plek als Official Partner of offerteaanvragen uit jouw regio.</p><a class="btn" href="/adverteren-en-samenwerken/">Bekijk de mogelijkheden</a></div>
</section>

<section class="duo">
  <div class="say"><h2>Over Matchcheck</h2><p>Een Nederlands bedrijf. We zetten prijzen, subsidies en functies op een rij, zodat jij met vertrouwen kiest. De uitslag van een keuzehulp hangt alleen af van jouw antwoorden.</p><a class="btn" href="/over-matchcheck/">Lees meer</a></div>
  <div class="pic big" aria-hidden="true">🤝</div>
</section>

<section>
  <h2>Veelgestelde vragen</h2>
  {faq_html(HOME_FAQ)}
</section>
</div>
<script>
(function(){{var s=[].slice.call(document.querySelectorAll('.slide')),d=[].slice.call(document.querySelectorAll('.dots button')),i=0,t;
function go(n){{i=(n+s.length)%s.length;s.forEach(function(e,k){{e.classList.toggle('on',k===i)}});d.forEach(function(e,k){{e.classList.toggle('on',k===i)}});clearInterval(t);t=setInterval(function(){{go(i+1)}},6000)}}
document.querySelector('.prev').onclick=function(){{go(i-1)}};document.querySelector('.next').onclick=function(){{go(i+1)}};
d.forEach(function(e,k){{e.onclick=function(){{go(k)}}}});go(0)}})();
</script>
""" + foot()
write("/", home)

# ---------- adverteren ----------
ADV_FAQ = [
 ("Wat kost adverteren bij Matchcheck?", "Dat hangt af van de vorm en de site. Een gesponsord artikel is een vast bedrag per jaar, leads en affiliate werken op basis van resultaat. Mail ons en je krijgt binnen twee werkdagen een voorstel op maat."),
 ("Op welke sites kan ik adverteren?", "Op WarmtepompenMatch, ThuisaccuMatch, VerduurzaamMatch, BoekhoudMatch, ShopMatch, KassaMatch, ToolMatch, SimracingMatch en Goodfellas Simracing. We kijken samen welke site het best bij jouw product past."),
 ("Wordt een gesponsord artikel als advertentie aangeduid?", "Ja. Een gesponsord artikel is herkenbaar als samenwerking. Dat is eerlijk naar lezers en het houdt het vertrouwen hoog, en daar profiteer jij als adverteerder ook van."),
 ("Kan ik betalen voor een hogere score?", "Nee. Official Partners staan bovenaan in productoverzichten met een herkenbaar label, maar de uitslag van een keuzehulp blijft altijd eerlijk en hangt alleen af van de antwoorden van de bezoeker."),
 ("Werken jullie via affiliatenetwerken?", "Ja, we zijn aangesloten bij onder meer Daisycon, Awin, TradeTracker en Impact. Heb je daar al een programma, dan kunnen we snel starten."),
 ("Hoe snel staat een samenwerking live?", "Een gesponsord artikel staat meestal binnen een week online. Een partnerplaatsing of affiliatelink vaak binnen een paar dagen na goedkeuring."),
]
adv_schema = {"@context": "https://schema.org", "@graph": [ORG,
   {"@type": "Service", "name": "Adverteren en samenwerken op de Matchcheck-sites", "provider": {"@id": BASE + "/#org"}, "areaServed": "NL",
    "serviceType": "Online adverteren, gesponsorde artikelen en leadgeneratie"}, faq_schema(ADV_FAQ)]}
mail = "mailto:partners@matchcheck.nl?subject=Samenwerken%20met%20Matchcheck"
adv = head("Adverteren en samenwerken | Matchcheck", "Adverteer op de sites van Matchcheck: gesponsorde artikelen, Official Partner-plaatsing en offerteaanvragen. Bereik kopers op het moment dat ze kiezen.", "/adverteren-en-samenwerken/", adv_schema) + f"""
<div class="page-hero"><div class="wrap narrow">
  <span class="eyebrow">Voor bedrijven</span>
  <h1>Adverteren en samenwerken</h1>
  <p class="lead">Bereik mensen op het moment dat ze een warmtepomp, thuisbatterij, boekhoudprogramma of simrig kiezen. Eén aanspreekpunt voor tien sites.</p>
  <a class="btn" href="{mail}">Mail partners@matchcheck.nl →</a>
</div></div>
<section><div class="wrap">
  <div class="head"><h2>Vier manieren om samen te werken</h2><p>Kies wat bij je doel past, of combineer ze.</p></div>
  <div class="grid3">
    <div class="card"><div class="num">1</div><h3>Gesponsord artikel</h3><p>Een inhoudelijk artikel over jouw product of dienst op de site die past, een jaar lang online en vindbaar in Google. Bijvoorbeeld een artikel over het geluid van een warmtepomp op WarmtepompenMatch.</p></div>
    <div class="card"><div class="num">2</div><h3>Official Partner</h3><p>Je staat bovenaan in de productoverzichten met het label Official Partner, met een directe link naar de juiste productpagina. Zo kom je in beeld bij bezoekers die al aan het vergelijken zijn.</p></div>
    <div class="card"><div class="num">3</div><h3>Offerteaanvragen</h3><p>Installateurs en vakbedrijven ontvangen aanvragen van huiseigenaren uit hun regio, voor warmtepompen, isolatie, zonnepanelen en thuisbatterijen.</p></div>
    <div class="card"><div class="num">4</div><h3>Affiliate</h3><p>Je betaalt per verkoop of aanvraag via je eigen affiliateprogramma. We werken met Daisycon, Awin, TradeTracker, Impact en directe programma's.</p></div>
  </div>
</div></section>
<section><div class="wrap narrow prose">
  <h2>Waarom adverteren op een vergelijkingssite?</h2>
  <p>Wie een vergelijkingssite bezoekt, heeft al besloten dat er iets moet gebeuren. De cv-ketel is aan vervanging toe, de salderingsregeling stopt of de oude boekhouding kost te veel tijd. Die bezoeker zoekt nog maar één ding: welke oplossing past.</p>
  <p>Daarom werkt adverteren op onze sites anders dan een banner op een nieuwssite. Je bereikt een kleine maar zeer gerichte groep, die klaar is om een offerte aan te vragen of te kopen.</p>
  <h2>Voor wie is het geschikt?</h2>
  <ul>
    <li><strong>Fabrikanten en merken</strong> van warmtepompen, thuisbatterijen, zonnepanelen en isolatiemateriaal.</li>
    <li><strong>Installateurs en vakbedrijven</strong> die meer aanvragen uit hun regio willen.</li>
    <li><strong>Energieleveranciers</strong> met dynamische of groene contracten.</li>
    <li><strong>Softwareleveranciers</strong> van boekhoud-, kassa-, webshop- en AI-software voor ondernemers.</li>
    <li><strong>Simracingmerken en webshops</strong> die Nederlandse en Europese simracers willen bereiken.</li>
  </ul>
  <h2>Hoe gaat het in zijn werk?</h2>
  <ul>
    <li>Je mailt naar partners@matchcheck.nl met je product en je doel.</li>
    <li>Binnen twee werkdagen krijg je een voorstel met de site, de vorm en de prijs.</li>
    <li>Na akkoord maken wij de inhoud. Jij keurt hem goed voordat hij live gaat.</li>
    <li>Je ontvangt een factuur van Matchcheck en de samenwerking gaat van start.</li>
  </ul>
  <h2>Veelgestelde vragen</h2>
  {faq_html(ADV_FAQ)}
  <div class="cta-band"><h2>Klaar om in beeld te komen?</h2><a class="btn" href="{mail}">Mail ons →</a></div>
</div></section>
""" + foot()
write("/adverteren-en-samenwerken/", adv)

# ---------- over ----------
over_schema = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "AboutPage", "name": "Over Matchcheck", "url": BASE + "/over-matchcheck/", "about": {"@id": BASE + "/#org"}}]}
over = head("Over Matchcheck | Onafhankelijk vergelijken uit Nederland", "Matchcheck is een Nederlands bedrijf achter tien vergelijkingssites. Lees hoe we werken, hoe we geld verdienen en hoe je ons bereikt.", "/over-matchcheck/", over_schema) + f"""
<div class="page-hero"><div class="wrap narrow">
  <span class="eyebrow">Over ons</span>
  <h1>Over Matchcheck</h1>
  <p class="lead">Wij maken lastige keuzes simpel. Met eerlijke vergelijkingen, actuele cijfers en keuzehulpen die rekening houden met jouw situatie.</p>
  <a class="btn" href="/#themas">Bekijk onze sites →</a>
</div></div>
<section><div class="wrap narrow prose">
  <h2>Wie zijn we?</h2>
  <p>Matchcheck is een Nederlands bedrijf. We bouwen en onderhouden tien sites die mensen helpen kiezen: van een warmtepomp of thuisbatterij tot een boekhoudprogramma, kassasysteem of simracingrig. Daarnaast maken we met AI Tool Match AI-tools op maat voor het mkb.</p>
  <h2>Waarom we dit doen</h2>
  <p>Wie een warmtepomp, een kassasysteem of een boekhoudpakket zoekt, verdrinkt in aanbiedingen, kortingen en verkooppraatjes. Wij zetten de feiten op een rij: wat kost het, wat levert het op, welke subsidie krijg je en wat past bij jouw huis of bedrijf. Zo kies je met vertrouwen.</p>
  <h2>Hoe we geld verdienen</h2>
  <p>Onze sites zijn gratis. We verdienen een vergoeding als je via een link iets koopt of een offerte aanvraagt, en via gesponsorde artikelen. Daar betaal jij niets extra voor.</p>
  <p>Een vergoeding koopt nooit een betere uitslag. Partners die betalen staan herkenbaar met het label Official Partner in de overzichten, maar de uitkomst van een keuzehulp hangt alleen af van jouw antwoorden.</p>
  <h2>Onze werkwijze</h2>
  <ul>
    <li>We controleren prijzen, subsidies en regels regelmatig, en passen pagina's aan zodra er iets verandert.</li>
    <li>We linken direct naar de productpagina, zodat je niet hoeft te zoeken.</li>
    <li>We schrijven in gewone taal en leggen uit waarom iets wel of niet bij je past.</li>
  </ul>
  <h2>Bedrijfsgegevens</h2>
  <dl class="facts">
    <dt>Bedrijf</dt><dd>Matchcheck</dd>
    <dt>Vestiging</dt><dd>Nederland</dd>
    <dt>KvK</dt><dd>42213411</dd>
    <dt>Samenwerken</dt><dd><a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a></dd>
  </dl>
  <p style="margin-top:16px">Een vraag over een specifieke site? Mail dan naar het info@-adres van die site, bijvoorbeeld info@warmtepompenmatch.nl.</p>
  <div class="cta-band"><h2>Samenwerken met Matchcheck?</h2><a class="btn" href="/adverteren-en-samenwerken/">Bekijk de mogelijkheden →</a></div>
</div></section>
""" + foot()
write("/over-matchcheck/", over)

# ---------- privacy ----------
priv = head("Privacy | Matchcheck", "Privacyverklaring van matchcheck.nl: we plaatsen geen trackingcookies en verzamelen geen persoonsgegevens op deze site.", "/privacy/", {"@context": "https://schema.org", "@graph": [ORG]}) + """
<div class="page-hero"><div class="wrap narrow"><h1>Privacy</h1><p class="lead">Kort en duidelijk: deze site volgt je niet.</p></div></div>
<section><div class="wrap narrow prose">
  <h2>Welke gegevens verzamelen we?</h2>
  <p>Op matchcheck.nl plaatsen we geen trackingcookies en gebruiken we geen analysesoftware. Onze hostingpartij bewaart, zoals elke webserver, tijdelijk technische logbestanden voor beveiliging.</p>
  <h2>Als je ons mailt</h2>
  <p>Mail je naar partners@matchcheck.nl, dan gebruiken we je gegevens alleen om je vraag te beantwoorden en een eventuele samenwerking af te handelen. We delen ze niet met anderen.</p>
  <h2>Onze andere sites</h2>
  <p>Elke site van Matchcheck heeft een eigen privacyverklaring. Die vind je onderaan de betreffende site.</p>
  <h2>Contact</h2>
  <p>Vragen over privacy? Mail naar <a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a>. Matchcheck, KvK 42213411.</p>
</div></section>
""" + foot()
write("/privacy/", priv)

# ---------- 404 ----------
nf = head("Pagina niet gevonden | Matchcheck", "Deze pagina bestaat niet (meer).", "/404.html", {"@context": "https://schema.org", "@graph": [ORG]}).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">') + """
<div class="page-hero"><div class="wrap narrow"><h1>Deze pagina bestaat niet</h1><p class="lead">Misschien is hij verhuisd. Kies hieronder waar je hulp bij zoekt.</p><a class="btn" href="/#themas">Naar onze sites →</a></div></div>
""" + foot()
with open(os.path.join(ROOT, "404.html"), "w") as f:
    f.write(nf)

# ---------- sitemap / robots ----------
urls = ["/", "/adverteren-en-samenwerken/", "/over-matchcheck/", "/privacy/"]
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print("klaar")

# ---------- proefversie (flashy, niet in sitemap, noindex) ----------
PCOL = {"wonen": "#00e06a", "ondernemen": "#ffffff", "ai": "#00e06a", "simracing": "#ffffff"}
panels = ""
n = 0
for key, (name, ic, col, intro, sites) in SITES.items():
    for sn, u, d in sites:
        n += 1
        panels += f'<a class="pan" href="{u}"><span class="nr">{n:02d}</span><span class="pill">{name}</span><strong>{sn}</strong><p>{d}</p><em>Bekijk de site →</em></a>'
marq = " · ".join(sn for v in SITES.values() for sn, _, _ in v[4])
proef = f"""<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Matchcheck | proefversie</title>
<link rel="icon" href="{FAVICON}">
<style>
@font-face{{font-family:Inter;src:url(/fonts/inter-400.woff2) format("woff2");font-weight:400;font-display:swap}}
@font-face{{font-family:Inter;src:url(/fonts/inter-800.woff2) format("woff2");font-weight:800;font-display:swap}}
:root{{--blue:#1400ff;--green:#00e06a}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{background:#000;color:#fff;font:400 17px/1.55 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
a{{color:inherit}}
h1,h2,strong{{font-weight:800;letter-spacing:-.035em;line-height:1.02}}
.logo{{position:fixed;top:22px;left:24px;z-index:20;border:3px solid #fff;padding:10px 14px;font-weight:800;font-size:19px;line-height:1.05;text-decoration:none;text-align:right}}
.logo b{{display:block;font-size:24px}}
.menu{{position:fixed;top:30px;right:24px;z-index:20;display:flex;gap:20px;font-weight:800}}
.menu a{{text-decoration:none}}
.hero{{position:relative;min-height:100vh;display:flex;flex-direction:column;justify-content:center;padding:120px 24px 60px;overflow:hidden;isolation:isolate}}
.hero:before,.hero:after{{content:"";position:absolute;z-index:-1;border-radius:50%;filter:blur(70px)}}
.hero:before{{width:70vmax;height:70vmax;left:-20vmax;top:-25vmax;background:var(--blue);animation:drift 14s ease-in-out infinite alternate}}
.hero:after{{width:55vmax;height:55vmax;right:-18vmax;bottom:-25vmax;background:var(--green);opacity:.55;animation:drift 18s ease-in-out infinite alternate-reverse}}
@keyframes drift{{to{{transform:translate(12vmax,10vmax) scale(1.2)}}}}
.hero h1{{font-size:clamp(46px,10.5vw,150px);max-width:12ch}}
.hero h1 span{{display:block;overflow:hidden}}
.hero h1 i{{display:block;font-style:normal;transform:translateY(110%);animation:up .9s cubic-bezier(.2,.8,.2,1) forwards}}
.hero h1 span:nth-child(2) i{{animation-delay:.12s}}.hero h1 span:nth-child(3) i{{animation-delay:.24s;color:var(--green)}}
@keyframes up{{to{{transform:none}}}}
.hero p{{margin:26px 0 30px;max-width:520px;font-size:19px}}
.btn{{display:inline-block;background:#fff;color:var(--blue);font-weight:800;text-decoration:none;border-radius:999px;padding:16px 30px;border:3px solid var(--blue);transition:transform .2s,background .2s,color .2s}}
.btn:hover{{transform:scale(1.06);background:var(--green);color:#000}}
.marq{{overflow:hidden;white-space:nowrap;border-block:1px solid #222;padding:18px 0;font-weight:800;font-size:clamp(22px,4vw,44px);color:transparent;-webkit-text-stroke:1px #fff}}
.marq div{{display:inline-block;animation:mq 30s linear infinite}}
@keyframes mq{{to{{transform:translateX(-50%)}}}}
.state{{min-height:80vh;display:grid;place-items:center;text-align:center;padding:60px 24px}}
.state h2{{font-size:clamp(30px,5.6vw,72px);max-width:18ch}}
.state h2 b{{color:var(--green)}}
.rev{{opacity:0;transform:translateY(40px);transition:opacity .8s,transform .8s}}.rev.in{{opacity:1;transform:none}}
.hwrap{{background:var(--blue);position:relative}}
.sticky{{position:sticky;top:0;height:100vh;overflow:hidden;display:flex;flex-direction:column;justify-content:center}}
.sticky>h2{{padding:0 24px;font-size:clamp(28px,4.4vw,56px);color:var(--green);margin-bottom:28px}}
.sticky>h2 span{{display:inline-block;background:#fff;color:var(--blue);border-radius:999px;padding:0 .35em;transform:rotate(-4deg)}}
.track{{display:flex;gap:22px;padding:0 24px;will-change:transform}}
.pan{{flex:0 0 min(78vw,400px);min-height:330px;border:2px solid #fff;border-radius:28px;padding:26px;text-decoration:none;display:flex;flex-direction:column;gap:12px;transition:background .25s,color .25s,transform .25s}}
.pan:hover{{background:#fff;color:var(--blue);transform:translateY(-8px)}}
.pan .nr{{font-weight:800;font-size:54px;line-height:1;color:var(--green)}}
.pan:hover .nr{{color:var(--blue)}}
.pill{{align-self:flex-start;border:1.5px solid currentColor;border-radius:999px;padding:3px 12px;font-size:13px}}
.pan strong{{font-size:30px}}
.pan p{{font-size:15.5px;opacity:.9}}
.pan em{{font-style:normal;font-weight:800;margin-top:auto}}
.bar{{position:absolute;left:24px;right:24px;bottom:28px;height:4px;background:rgba(255,255,255,.25);border-radius:4px}}
.bar i{{display:block;height:100%;width:0;background:var(--green);border-radius:4px}}
.two{{display:grid;grid-template-columns:1fr 1fr}}
.two>div{{padding:90px 24px;min-height:70vh;display:flex;flex-direction:column;justify-content:center;gap:20px;align-items:flex-start}}
.two>div:first-child{{background:var(--green);color:#000}}
.two h2{{font-size:clamp(30px,4.6vw,60px)}}
.two p{{max-width:44ch}}
.two .btn{{border-color:#000;color:#000}}
.two>div:last-child .btn{{border-color:#fff}}
@media(max-width:760px){{.two{{grid-template-columns:1fr}}.two>div{{min-height:0;padding:64px 24px}}.menu{{gap:14px;font-size:15px}}}}
footer{{padding:40px 24px;border-top:1px solid #222;color:#999;font-size:14px;display:flex;flex-wrap:wrap;gap:8px 24px;justify-content:space-between}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.hero h1 i{{transform:none}}.rev{{opacity:1;transform:none}}}}
</style></head><body>
<a class="logo" href="/proef/">match<b>check</b></a>
<nav class="menu"><a href="#sites">sites</a><a href="#bedrijven">adverteren</a><a href="#over">over ons</a></nav>
<header class="hero">
  <h1><span><i>Kies wat</i></span><span><i>écht bij</i></span><span><i>je past.</i></span></h1>
  <p>Tien sites die eerlijk vergelijken. Van warmtepomp en thuisbatterij tot boekhoudprogramma, AI-tool en simrig.</p>
  <div><a class="btn" href="#sites">Vind jouw match</a></div>
</header>
<div class="marq" aria-hidden="true"><div>{marq} · {marq} · </div></div>
<section class="state"><h2 class="rev">Een grote keuze verdient <b>eerlijke</b> cijfers. Geen verkooppraatje.</h2></section>
<section class="hwrap" id="sites">
  <div class="sticky">
    <h2>Klaar voor jouw <span>match</span>?</h2>
    <div class="track">{panels}</div>
    <div class="bar"><i></i></div>
  </div>
</section>
<section class="two">
  <div id="bedrijven"><h2 class="rev">Adverteer waar mensen kiezen.</h2><p>Gesponsorde artikelen, een plek als Official Partner en offerteaanvragen uit jouw regio. Eén aanspreekpunt voor tien sites.</p><a class="btn" href="/adverteren-en-samenwerken/">Bekijk de mogelijkheden</a></div>
  <div id="over"><h2 class="rev">Onafhankelijk, uit Nederland.</h2><p>De uitslag van een keuzehulp hangt alleen af van jouw antwoorden. Partners herken je aan het label Official Partner.</p><a class="btn" href="/over-matchcheck/">Over Matchcheck</a></div>
</section>
<footer><span>© 2026 Matchcheck · Uit Nederland · KvK 42213411</span><a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a></footer>
<script>
(function(){{
var w=document.querySelector('.hwrap'),t=w.querySelector('.track'),b=w.querySelector('.bar i'),dist=0;
function size(){{dist=Math.max(0,t.scrollWidth-innerWidth);w.style.height=(innerHeight+dist)+'px';move()}}
function move(){{var r=w.getBoundingClientRect(),p=dist?Math.min(1,Math.max(0,-r.top/dist)):0;t.style.transform='translate3d('+(-p*dist)+'px,0,0)';b.style.width=(p*100)+'%'}}
addEventListener('scroll',move,{{passive:true}});addEventListener('resize',size);size();
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)e.target.classList.add('in')}})}},{{threshold:.3}});
document.querySelectorAll('.rev').forEach(function(e){{io.observe(e)}});
}})();
</script>
</body></html>
"""
write("/proef/", proef)

# ---------- proef 2/3/4: drie extra stijlen (noindex) ----------
ALLS = [(sn, u, d, v[0]) for v in SITES.values() for sn, u, d in v[4]]
PHEAD = lambda t, css: f"""<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Matchcheck | {t}</title><link rel="icon" href="{FAVICON}">
<style>
@font-face{{font-family:Inter;src:url(/fonts/inter-400.woff2) format("woff2");font-weight:400;font-display:swap}}
@font-face{{font-family:Inter;src:url(/fonts/inter-800.woff2) format("woff2");font-weight:800;font-display:swap}}
@font-face{{font-family:Fredoka;src:url(/fonts/fredoka-600.woff2) format("woff2");font-weight:600;font-display:swap}}
@font-face{{font-family:Oswald;src:url(/fonts/oswald-400.woff2) format("woff2");font-weight:400;font-display:swap}}
@font-face{{font-family:Oswald;src:url(/fonts/oswald-700.woff2) format("woff2");font-weight:700;font-display:swap}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}a{{color:inherit}}
.rev{{opacity:0;transform:translateY(36px);transition:opacity .8s,transform .8s}}.rev.in{{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.rev{{opacity:1;transform:none}}}}
{css}
</style></head><body>"""
PFOOT = """<script>var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)e.target.classList.add('in')})},{threshold:.2});document.querySelectorAll('.rev').forEach(function(e){io.observe(e)});</script></body></html>"""
LEGAL = "© 2026 Matchcheck · Uit Nederland · KvK 42213411"

# --- proef 2: geïllustreerd, pastel ---
def cube(x, y, w, h, top, left, right, extra=""):
    # isometrische blok: (x,y) = onderste punt
    dx, dy = w, w / 2
    return (f'<g>'
            f'<polygon points="{x},{y} {x-dx},{y-dy} {x-dx},{y-dy-h} {x},{y-h}" fill="{left}"/>'
            f'<polygon points="{x},{y} {x+dx},{y-dy} {x+dx},{y-dy-h} {x},{y-h}" fill="{right}"/>'
            f'<polygon points="{x},{y-h} {x-dx},{y-dy-h} {x},{y-2*dy-h} {x+dx},{y-dy-h}" fill="{top}"/>{extra}</g>')
def wins(x, y, w, h, n, col="#fff"):
    out = ""
    for r in range(n):
        for c in range(2):
            wx = x + 8 + c * (w / 2 - 4); wy = y - 14 - r * 22 - (c * (w / 4 - 2) + 4)
            out += f'<polygon points="{wx},{wy} {wx+10},{wy-5} {wx+10},{wy-17} {wx},{wy-12}" fill="{col}" opacity=".85"/>'
    return out
B = [  # x, y, w, h, top, left, right
 (300, 250, 44, 120, "#bff0ee", "#0e9c99", "#12b5b1"), (390, 300, 40, 70, "#ffe9a8", "#f0a93a", "#f8c04e"),
 (210, 300, 40, 90, "#ffd0cc", "#e2574c", "#f0766b"), (300, 350, 46, 54, "#ffffff", "#d9e7ea", "#eef6f7"),
 (480, 350, 38, 100, "#d9d2ff", "#7a63d8", "#917cf0"), (120, 350, 38, 60, "#c9f3d6", "#2fa866", "#48c682"),
 (390, 400, 42, 44, "#ffd9ec", "#e0569a", "#f277b3"), (210, 400, 42, 76, "#cfe6ff", "#3d86e0", "#5aa0f2"),
 (300, 450, 40, 40, "#ffe9a8", "#f0a93a", "#f8c04e"), (480, 440, 34, 50, "#bff0ee", "#0e9c99", "#12b5b1"),
]
town = "".join(cube(x, y, w, h, t, l, r, wins(x, y, w, h, max(1, int(h // 26)))) for x, y, w, h, t, l, r in sorted(B, key=lambda b: b[1]))
ILLU = f'''<svg viewBox="0 0 600 520" role="img" aria-label="Illustratie van een stadje met tien gebouwen">
<circle cx="300" cy="270" r="250" fill="#c9ecec"/><circle cx="440" cy="120" r="78" fill="#fbe24a"/>
<polygon points="110,300 230,90 350,300" fill="#9fe3e3"/><polygon points="200,143 230,90 260,143 245,133 230,150 215,133" fill="#fff"/>
<polygon points="330,300 430,150 530,300" fill="#7fd6d6"/><polygon points="408,183 430,150 452,183 440,176 430,188 420,176" fill="#fff"/>
<g class="fl"><rect x="20" y="210" width="150" height="16" rx="8" fill="#fff"/><rect x="50" y="232" width="170" height="16" rx="8" fill="#fff"/></g>
<g class="fl f2"><rect x="430" y="250" width="150" height="16" rx="8" fill="#fff"/><rect x="400" y="272" width="130" height="16" rx="8" fill="#fff"/></g>
{town}
<g class="bal"><line x1="150" y1="150" x2="150" y2="196" stroke="#e2574c"/><circle cx="150" cy="138" r="13" fill="#e2574c"/></g>
<g class="bal b2"><line x1="520" y1="180" x2="520" y2="226" stroke="#2fa866"/><circle cx="520" cy="168" r="13" fill="#48c682"/></g>
<circle cx="300" cy="118" r="26" fill="#0e9c99"/><path d="M288 119l9 9 17-19" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''
PC = ["#12b5b1", "#f8c04e", "#f0766b", "#917cf0", "#48c682", "#5aa0f2", "#f277b3", "#12b5b1", "#f8c04e", "#f0766b"]
rounds = "".join(f'<a class="ro rev" href="{u}"><span class="ci" style="background:{PC[i]}33"><b style="background:{PC[i]}">{i+1}</b><i>→</i></span><strong>{sn}</strong><p>{d}</p></a>' for i, (sn, u, d, th) in enumerate(ALLS))
p2 = PHEAD("proef 2", """
body{background:#dff0ef;color:#35585a;font:400 17px/1.6 Inter,system-ui,sans-serif;overflow-x:hidden}
h1,h2,strong,.lg,.vn a,.bt{font-family:Fredoka,Inter,sans-serif;font-weight:600;color:#12a7a4}
.lg{position:absolute;top:28px;left:32px;font-size:30px;line-height:.95;text-decoration:none;z-index:3}
.hero{position:relative;min-height:100vh;display:grid;grid-template-columns:minmax(300px,1fr) 1.5fr;align-items:center;gap:20px;padding:110px 32px 40px;max-width:1400px;margin:0 auto}
h1{font-size:clamp(44px,6.4vw,92px);line-height:1.12}
h1 span{display:block;width:max-content;max-width:100%;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='8'%3E%3Cpath d='M0 4q10-6 20 0t20 0' fill='none' stroke='%2312a7a4' stroke-width='2.5'/%3E%3C/svg%3E") repeat-x bottom;padding-bottom:10px}
.vn{display:flex;gap:18px;margin-top:34px;flex-wrap:wrap}.vn a{text-decoration:none;font-size:18px;border-bottom:2px dotted #12a7a4}
.bt{display:inline-block;margin-top:30px;background:#12a7a4;color:#fff!important;text-decoration:none;border-radius:999px;padding:14px 30px;font-size:19px;transition:transform .2s}.bt:hover{transform:translateY(-3px) rotate(-2deg)}
.hero svg{width:100%;height:auto;max-height:86vh}
.fl{animation:fl 9s ease-in-out infinite alternate}.f2{animation-duration:12s;animation-direction:alternate-reverse}@keyframes fl{to{transform:translateX(34px)}}
.bal{animation:bal 5s ease-in-out infinite alternate}.b2{animation-duration:7s}@keyframes bal{to{transform:translateY(-16px)}}
section{max-width:1100px;margin:0 auto;padding:70px 32px}
h2{font-size:clamp(28px,4vw,46px);line-height:1.2;margin-bottom:10px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:34px 26px;margin-top:40px}
.ro{text-decoration:none;text-align:center;display:block}
.ci{display:grid;place-items:center;aspect-ratio:1;border-radius:50%;position:relative;margin-bottom:14px;transition:transform .25s}
.ro:hover .ci{transform:scale(1.06) rotate(3deg)}
.ci b{width:44%;aspect-ratio:1;border-radius:28%;display:grid;place-items:center;color:#fff;font:600 34px Fredoka,sans-serif;transform:rotate(-8deg)}
.ci i{position:absolute;right:6%;bottom:6%;width:40px;height:40px;border-radius:50%;background:#0b5f5d;color:#fbe24a;display:grid;place-items:center;font-style:normal;font-weight:800}
.ro strong{font-size:21px;display:block}.ro p{font-size:14.5px;margin-top:4px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:26px}@media(max-width:800px){.hero{grid-template-columns:1fr;padding-top:120px}.duo{grid-template-columns:1fr}}
.duo>div{background:#fff;border-radius:36px;padding:36px}
footer{text-align:center;padding:36px 20px;font-size:14px}
""") + f"""<a class="lg" href="/proef-2/">match<br>check</a>
<header class="hero"><div><h1><span>Kies wat</span><span>écht bij</span><span>je past.</span></h1>
<p style="margin-top:22px;max-width:36ch">Tien sites die eerlijk vergelijken, van warmtepomp tot boekhoudprogramma en simrig.</p>
<a class="bt" href="#sites">Vind jouw match</a>
<nav class="vn"><a href="#sites">sites</a><a href="#bedrijven">adverteren</a><a href="#bedrijven">over ons</a></nav></div>{ILLU}</header>
<section id="sites"><h2 class="rev">Tien sites, één dorp vol keuzehulp.</h2><p>Kies een onderwerp en ga direct naar de site die je verder helpt.</p><div class="grid">{rounds}</div></section>
<section id="bedrijven"><div class="duo"><div class="rev"><h2>Adverteren</h2><p>Gesponsorde artikelen, een plek als Official Partner en offerteaanvragen uit jouw regio.</p><a class="bt" href="/adverteren-en-samenwerken/">Bekijk de mogelijkheden</a></div>
<div class="rev"><h2>Over Matchcheck</h2><p>Onafhankelijk, uit Nederland. De uitslag van een keuzehulp hangt alleen af van jouw antwoorden.</p><a class="bt" href="/over-matchcheck/">Lees meer</a></div></div></section>
<footer>{LEGAL}</footer>""" + PFOOT
write("/proef-2/", p2)

# --- proef 3: typografisch, donker ---
def letters(w): return "".join(f'<i style="--d:{i}">{c}</i>' for i, c in enumerate(w))
rows = "".join(f'<a class="row rev" href="{u}"><span>{i+1:02d} / 10</span><strong>{sn}</strong><em>{th}</em><b>→</b></a>' for i, (sn, u, d, th) in enumerate(ALLS))
p3 = PHEAD("proef 3", """
body{background:#1a1a1a;color:#fff;font:400 17px/1.5 Inter,system-ui,sans-serif;overflow-x:hidden}
.nav{position:fixed;top:14px;left:14px;z-index:9;border:1px solid #777;border-radius:8px;padding:7px 12px;display:flex;gap:18px;font-weight:800;font-size:14px;background:#1a1a1acc;backdrop-filter:blur(6px)}.nav a{text-decoration:none}
.hero{min-height:100vh;display:grid;place-items:center;text-align:center;padding:90px 16px 40px;position:relative}
.wm{position:relative;font:800 clamp(64px,17vw,250px)/.82 Inter,sans-serif;letter-spacing:-.06em;text-transform:uppercase}
.wm div{display:block}
.wm i{display:inline-block;font-style:normal;transform-origin:50% 100%;animation:st 5s ease-in-out infinite;animation-delay:calc(var(--d)*-.6s)}
@keyframes st{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.72) skewX(-6deg)}}
.blk{position:absolute;left:-4%;top:-6%;width:46%;height:56%;background:#45ff7f;border-radius:18px;transform:rotate(-3deg);z-index:-1;animation:bl 7s ease-in-out infinite alternate}
@keyframes bl{to{transform:rotate(4deg) translate(60%,82%);background:#e6ff2b}}
.dn{display:inline-grid;place-items:center;width:26px;height:46px;border-radius:13px;background:#e6ff2b;color:#000;text-decoration:none;font-weight:800;margin-top:44px}
.sub{font-weight:800;font-size:clamp(18px,2vw,24px);max-width:22ch;margin:40px auto 0}
.big{font:800 clamp(54px,13vw,190px)/.86 Inter,sans-serif;letter-spacing:-.05em;text-transform:uppercase;text-align:center;padding:100px 16px}
.big span{display:block}.big span:nth-child(3){color:#45ff7f}
.tag{display:block;width:max-content;margin:0 auto 26px;border:1px solid #fff;border-radius:999px;padding:2px 12px;font:800 13px Inter;letter-spacing:0;text-transform:none}
.list{max-width:1200px;margin:0 auto;padding:0 16px 80px}
.row{display:grid;grid-template-columns:90px 1fr auto 50px;align-items:center;gap:16px;border-top:1px solid #444;padding:20px 8px;text-decoration:none;transition:background .2s,color .2s,padding .2s}
.row:hover{background:#45ff7f;color:#000;padding-left:26px}
.row span,.row em{font-size:13px;font-style:normal;text-transform:uppercase;letter-spacing:.06em;opacity:.7}
.row strong{font:800 clamp(26px,5vw,64px)/1 Inter;letter-spacing:-.04em}
.row b{font-size:30px;text-align:right}
@media(max-width:640px){.row{grid-template-columns:1fr 36px}.row span,.row em{display:none}}
.cta{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:#444;border-block:1px solid #444}
.cta a{background:#1a1a1a;padding:70px 24px;text-decoration:none;transition:background .2s,color .2s}.cta a:hover{background:#e6ff2b;color:#000}
.cta strong{display:block;font:800 clamp(30px,5vw,70px)/.95 Inter;letter-spacing:-.04em;text-transform:uppercase;margin-bottom:14px}
@media(max-width:700px){.cta{grid-template-columns:1fr}}
footer{padding:30px 16px;color:#888;font-size:14px;text-align:center}
""") + f"""<nav class="nav"><a href="/proef-3/">MC</a><a href="#sites">Sites</a><a href="#cta">Adverteren</a><a href="#cta">Over ons</a></nav>
<header class="hero"><div><h1 class="wm"><span class="blk"></span><div>{letters("Match")}</div><div>{letters("Check")}</div></h1>
<a class="dn" href="#kies" aria-label="Naar beneden">↓</a><p class="sub">Tien sites die je eerlijk helpen kiezen</p></div></header>
<h2 class="big" id="kies"><em class="tag">Waarom</em><span class="rev">Kies</span><span class="rev">wat écht</span><span class="rev">bij je</span><span class="rev">past</span></h2>
<div class="list" id="sites">{rows}</div>
<div class="cta" id="cta"><a href="/adverteren-en-samenwerken/"><strong>Adverteer<br>met ons</strong>Gesponsorde artikelen, Official Partner en offerteaanvragen. →</a>
<a href="/over-matchcheck/"><strong>Over<br>Matchcheck</strong>Onafhankelijk, uit Nederland. De uitslag blijft altijd eerlijk. →</a></div>
<footer>{LEGAL}</footer>""" + PFOOT
write("/proef-3/", p3)

# --- proef 4: zwart-wit, schermvullend beeld, smalle kapitalen ---
hexes = "".join(f'<a class="hx rev" href="{u}"><span><b>{sn.replace("Match", "<br>Match").replace("Goodfellas Simracing", "Goodfellas<br>Simracing").replace("AI Tool <br>Match", "AI Tool<br>Match")}</b></span><p>{d}</p></a>' for sn, u, d, th in ALLS)
p4 = PHEAD("proef 4", """
body{background:#fff;color:#111;font:400 17px/1.55 Inter,system-ui,sans-serif;overflow-x:hidden}
h1,h2,.hx b,.mn,.k{font-family:Oswald,"Arial Narrow",sans-serif;text-transform:uppercase;font-weight:400}
.mn{position:fixed;top:16px;left:18px;z-index:9;color:#fff;mix-blend-mode:difference;display:flex;gap:18px;font-size:15px;letter-spacing:.08em}.mn a{text-decoration:none}
.badge{position:fixed;left:16px;bottom:16px;z-index:9;width:44px;height:50px;background:#111;color:#fff;display:grid;place-items:center;font:700 15px Oswald;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);text-decoration:none}
.hero{position:relative;height:100vh;min-height:520px;display:grid;place-items:center;text-align:center;color:#fff;overflow:hidden;background:#222}
.bg{position:absolute;inset:-20%;background:
 radial-gradient(40% 50% at 30% 40%,#bdbdbd 0,transparent 70%),radial-gradient(35% 40% at 70% 60%,#8a8a8a 0,transparent 70%),
 radial-gradient(30% 30% at 55% 25%,#e2e2e2 0,transparent 70%),linear-gradient(120deg,#2b2b2b,#5a5a5a);
 filter:blur(30px) contrast(1.15);animation:pan 26s ease-in-out infinite alternate}
@keyframes pan{to{transform:scale(1.25) rotate(8deg) translate(4%,-3%)}}
.hero:after{content:"";position:absolute;inset:0;background:rgba(0,0,0,.35)}
.hero h1{position:relative;z-index:1;font-size:clamp(26px,3.6vw,46px);line-height:1.25;max-width:17em;padding:0 20px}
mark{background:#fff;color:#111;font-weight:700;padding:0 .18em}
.ms{position:relative;z-index:1;display:block;width:22px;height:36px;border:2px solid #fff;border-radius:12px;margin:26px auto 0}
.ms:after{content:"";display:block;width:4px;height:8px;background:#fff;border-radius:2px;margin:6px auto;animation:ms 1.6s infinite}@keyframes ms{to{transform:translateY(10px);opacity:0}}
section{max-width:1000px;margin:0 auto;padding:80px 24px}
h2{font-size:clamp(28px,4vw,44px);line-height:1.2;margin-bottom:22px}h2 b{font-weight:700}
.hg{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:40px 24px;margin-top:50px;text-align:center}
.hx{text-decoration:none}.hx:nth-child(even){margin-top:36px}
.hx span{display:grid;place-items:center;width:150px;height:172px;margin:0 auto 12px;background:#ececec;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);transition:background .25s,color .25s,transform .25s}
.hx:hover span{background:#111;color:#fff;transform:rotate(6deg) scale(1.05)}
.hx b{font-size:19px;line-height:1.15;font-weight:700}.hx p{font-size:13.5px;color:#444}
.dark{background:#111;color:#fff;max-width:none}.dark>div{max-width:1000px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;gap:50px}@media(max-width:700px){.dark>div{grid-template-columns:1fr}}
.k{display:inline-block;margin-top:18px;border:2px solid currentColor;padding:8px 20px;text-decoration:none;font-weight:700;letter-spacing:.06em;transition:background .2s,color .2s}.k:hover{background:#fff;color:#111}
footer{padding:30px 20px;text-align:center;font-size:14px;color:#666}
""") + f"""<nav class="mn"><a href="#sites">Sites</a><a href="#meer">Adverteren</a><a href="#meer">Over ons</a></nav><a class="badge" href="/proef-4/">MC</a>
<header class="hero"><div class="bg"></div><div><h1>Matchcheck <mark>vergelijkt</mark> eerlijk en helpt je <mark>kiezen</mark> wat écht bij je <mark>past</mark>.</h1><span class="ms"></span></div></header>
<section id="sites"><h2 class="rev">Matchcheck is het <b>onafhankelijke bedrijf</b> achter tien keuzesites.</h2>
<p>Geen verkooppraatje en geen standaardadvies. Wij zetten prijzen, subsidies en functies op een rij, zodat jij met vertrouwen kiest.</p><div class="hg">{hexes}</div></section>
<section class="dark" id="meer"><div><div class="rev"><h2>Adverteren en <b>samenwerken</b></h2><p>Gesponsorde artikelen, een plek als Official Partner en offerteaanvragen uit jouw regio.</p><a class="k" href="/adverteren-en-samenwerken/">Bekijk de mogelijkheden</a></div>
<div class="rev"><h2>Over <b>Matchcheck</b></h2><p>Een Nederlands bedrijf. De uitslag van een keuzehulp hangt alleen af van jouw antwoorden.</p><a class="k" href="/over-matchcheck/">Lees meer</a></div></div></section>
<footer>{LEGAL}</footer>""" + PFOOT
write("/proef-4/", p4)


# ---------- huisstijl: kleurrichtingen op zwart (noindex) ----------
DIRS = [("A", "Matchgroen", "#3dff8b", "#e6ff2b", "Fris en herkenbaar: groen staat voor een goede match en het vinkje."),
        ("B", "Elektrisch blauw", "#3d6bff", "#5ef0ff", "Zakelijk en technisch: past bij software, energie en vertrouwen."),
        ("C", "Warm oranje", "#ff6a2b", "#ffd23f", "Energiek en Nederlands: valt op en voelt toegankelijk."),
        ("D", "Paars en roze", "#a26bff", "#ff5fa2", "Eigenzinnig en modern: onderscheidt zich van alle vergelijkers.")]
cards = "".join(f"""<section class="d" style="--a:{a};--b:{b}"><div class="lab"><b>{k}</b> {n}</div>
<div class="wmk"><span></span>MATCH<br>CHECK</div>
<p>{t}</p>
<div class="sw"><i style="background:#111"></i><i style="background:#fff"></i><i style="background:{a}"></i><i style="background:{b}"></i><code>#111111 · #FFFFFF · {a.upper()} · {b.upper()}</code></div>
<div class="ex"><a class="pl">↓</a><a class="bt">Vind jouw match</a><span class="tg">Wonen en energie</span></div>
<div class="rw"><em>01 / 10</em><strong>WarmtepompenMatch</strong><b>→</b></div></section>""" for k, n, a, b, t in DIRS)
hs = PHEAD("huisstijl", """
body{background:#111;color:#fff;font:400 16px/1.5 Inter,system-ui,sans-serif;padding:70px 20px 60px}
.tl{position:fixed;top:14px;left:16px;font-weight:800;font-size:15px;color:#fff}
h1{font:800 clamp(30px,5vw,56px)/1 Inter;letter-spacing:-.04em;max-width:1300px;margin:0 auto 8px}
.in{max-width:1300px;margin:0 auto 34px;color:#bbb}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px;max-width:1300px;margin:0 auto}
.d{border:1px solid #333;border-radius:20px;padding:24px;display:flex;flex-direction:column;gap:18px;overflow:hidden}
.lab{font-weight:800}.lab b{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--a);color:#111;margin-right:8px}
.wmk{position:relative;z-index:0;font:800 62px/.84 Inter;letter-spacing:-.06em;padding:10px 0 10px 6px}
.wmk span{position:absolute;left:-6px;top:0;width:56%;height:54%;background:var(--a);border-radius:12px;transform:rotate(-3deg);z-index:-1;animation:mv 6s ease-in-out infinite alternate}
@keyframes mv{to{transform:rotate(4deg) translate(60%,80%);background:var(--b)}}
.d p{color:#ccc;font-size:15px}
.sw{display:flex;gap:6px;align-items:center;flex-wrap:wrap}.sw i{width:34px;height:34px;border-radius:8px;border:1px solid #444}.sw code{font-size:11.5px;color:#999;width:100%}
.ex{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.pl{display:inline-grid;place-items:center;width:24px;height:42px;border-radius:12px;background:var(--b);color:#111;font-weight:800}
.bt{background:var(--a);color:#111;font-weight:800;border-radius:999px;padding:10px 20px}
.tg{border:1px solid #fff;border-radius:999px;padding:2px 12px;font-size:13px;font-weight:800}
.rw{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;background:var(--a);color:#111;border-radius:10px;padding:12px 14px}
.rw em{font-style:normal;font-size:11px;letter-spacing:.06em;white-space:nowrap}.rw strong{font:800 17px Inter;letter-spacing:-.03em;overflow:hidden;text-overflow:ellipsis}
""") + f"""<div class="tl">Matchcheck</div><h1>Huisstijl: kies de kleur</h1>
<p class="in">Vast in elke richting: zwarte achtergrond, witte letters, lettertype Inter Extra Bold. Alleen de twee accentkleuren verschillen.</p>
<div class="g">{cards}</div></body></html>"""
write("/huisstijl/", hs)
