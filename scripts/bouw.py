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
  <div class="legal">© 2026 Matchcheck · Alkmaar · KvK 42213411 · btw NL005590264B45</div>
</div></footer>
</body>
</html>
"""

ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": "Matchcheck", "url": BASE + "/", "email": "partners@matchcheck.nl",
       "address": {"@type": "PostalAddress", "addressLocality": "Alkmaar", "addressCountry": "NL"},
       "vatID": "NL005590264B45", "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": "42213411"},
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
  <div class="say"><h2>Over Matchcheck</h2><p>Een Nederlands bedrijf uit Alkmaar. We zetten prijzen, subsidies en functies op een rij, zodat jij met vertrouwen kiest. De uitslag van een keuzehulp hangt alleen af van jouw antwoorden.</p><a class="btn" href="/over-matchcheck/">Lees meer</a></div>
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
over = head("Over Matchcheck | Onafhankelijk vergelijken uit Alkmaar", "Matchcheck is een Nederlands bedrijf uit Alkmaar achter tien vergelijkingssites. Lees hoe we werken, hoe we geld verdienen en hoe je ons bereikt.", "/over-matchcheck/", over_schema) + f"""
<div class="page-hero"><div class="wrap narrow">
  <span class="eyebrow">Over ons</span>
  <h1>Over Matchcheck</h1>
  <p class="lead">Wij maken lastige keuzes simpel. Met eerlijke vergelijkingen, actuele cijfers en keuzehulpen die rekening houden met jouw situatie.</p>
  <a class="btn" href="/#themas">Bekijk onze sites →</a>
</div></div>
<section><div class="wrap narrow prose">
  <h2>Wie zijn we?</h2>
  <p>Matchcheck is een Nederlands bedrijf uit Alkmaar. We bouwen en onderhouden tien sites die mensen helpen kiezen: van een warmtepomp of thuisbatterij tot een boekhoudprogramma, kassasysteem of simracingrig. Daarnaast maken we met AI Tool Match AI-tools op maat voor het mkb.</p>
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
    <dt>Vestiging</dt><dd>Alkmaar, Nederland</dd>
    <dt>KvK</dt><dd>42213411</dd>
    <dt>Btw-id</dt><dd>NL005590264B45</dd>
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
  <p>Vragen over privacy? Mail naar <a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a>. Matchcheck, Alkmaar, KvK 42213411.</p>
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
  <div id="over"><h2 class="rev">Onafhankelijk, uit Alkmaar.</h2><p>De uitslag van een keuzehulp hangt alleen af van jouw antwoorden. Partners herken je aan het label Official Partner.</p><a class="btn" href="/over-matchcheck/">Over Matchcheck</a></div>
</section>
<footer><span>© 2026 Matchcheck · Alkmaar · KvK 42213411 · btw NL005590264B45</span><a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a></footer>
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
