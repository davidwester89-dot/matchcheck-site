#!/usr/bin/env python3
"""Bouwt de statische pagina's van matchcheck.nl (header/footer gedeeld). Draai: python3 scripts/bouw.py"""
import json, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://matchcheck.nl"
TODAY = datetime.date.today().isoformat()

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#111"/>'
        '<rect x="4" y="6" width="19" height="15" rx="4" fill="#ff6a2b" transform="rotate(-6 13 13)"/>'
        '<path d="M9 17l5 5 10-12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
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
   ("AI Tool Match", "https://aitoolmatch.nl/", "Zelf (AI-)tools vergelijken voor je bedrijf: op prijs, functies en privacy.")]),
 "simracing": ("Simracing", "🏁", "#ffeaea", "Van eerste stuurtje tot complete rig.", [
   ("SimracingMatch", "https://simracingmatch.com/", "Wheelbases, pedalen en rigs vergeleken (Engelstalig, voor heel Europa).")]),
 # ToolMatch is geen vergelijker maar onze eigen dienst (naamruil 25-12): apart thema, op home onder het filter Ondernemen.
 "maken": ("Laten maken", "✨", "#f1ebff", "Je website of een tool op maat, door ons gemaakt. Je ziet eerst gratis een voorbeeld.", [
   ("ToolMatch", "https://toolmatch.nl/", "Geen vergelijker, maar de maker: wij bouwen je website of een tool op maat. Je ziet eerst gratis een voorbeeld.")]),
}
FILTERS = [("alles", "Alles"), ("wonen", "Wonen en energie"), ("ondernemen", "Ondernemen"), ("simracing", "Simracing")]
FILTER_VAN = {"maken": "ondernemen"}

CONTACT_LIVE = True
NAV = [("/#sites", "Sites"), ("/adverteren-en-samenwerken/", "Adverteren"), ("/over-matchcheck/", "Over ons")] + ([("/contact/", "Contact")] if CONTACT_LIVE else [])

def head(title, desc, path, schema, ogtype="website"):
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
<meta property="og:type" content="{ogtype}">
<meta property="og:image" content="{BASE}/og.png">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:locale" content="nl_NL">
<meta name="theme-color" content="#111111">
<meta name="google-site-verification" content="Ke1qGjMIo3IqeNnE6J3DkcpNM5awTZpAYpSrffReOcY">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});gtag('set','ads_data_redaction',true);</script>
<link rel="preload" href="/fonts/inter-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=17">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Naar de inhoud</a>
<nav class="nav" aria-label="Hoofdmenu"><a class="mc" href="/">Matchcheck</a>{''.join(f'<a href="{h}">{t}</a>' for h,t in NAV)}</nav>
<main id="main">
"""

def foot():
    cols = "".join(f'<div><h4>{v[0]}</h4>' + "".join(f'<a href="{u}">{n}</a>' for n,u,_ in v[4]) + '</div>' for v in SITES.values())
    return f"""</main>
<footer><div class="wrap">
  <div class="cols">
    {cols}
    <div><h4>Matchcheck</h4><a href="/over-matchcheck/">Over Matchcheck</a><a href="/adverteren-en-samenwerken/">Adverteren en samenwerken</a><a href="/blog/">Blog</a>{'<a href="/contact/">Contact</a>' if CONTACT_LIVE else ''}<a href="/privacy/">Privacy</a><a href="#cookies" data-consent-open>Cookie-instellingen</a></div>
  </div>
  <div class="legal">© 2026 Matchcheck · Uit Nederland · KvK 42213411 · Website: <a href="https://toolmatch.nl/">ToolMatch.nl</a></div>
</div></footer>
<section id="consent" class="consent" hidden aria-labelledby="consent-title">
  <p><strong id="consent-title">Cookies</strong> Mogen we bezoeken meten met Google Analytics? Zonder toestemming plaatsen we geen statistiekcookies. <a href="/privacy/#cookies">Privacy en cookies</a></p>
  <div class="consent-btns"><button type="button" data-c="no">Alleen essentieel</button><button type="button" data-c="yes">Accepteren</button></div>
</section>
<script>(function(){{var K="kt_bron",bron=null,op=null;try{{op=sessionStorage.getItem(K)}}catch(e){{}}
try{{var u=new URLSearchParams(location.search).get("utm_source");if(u)bron="utm-"+u.toLowerCase().replace(/[^a-z0-9.-]/g,"").slice(0,30);else if(!document.referrer)bron=op?null:"direct";else{{var h=new URL(document.referrer).hostname.replace(/^www\\./,"");if(h!==location.hostname.replace(/^www\\./,"")){{bron=h.replace(/[^a-z0-9.-]/g,"").slice(0,40);if(/(^|\\.)google\\./.test(h))bron="google";else if(/(^|\\.)bing\\.com$/.test(h))bron="bing"}}}}}}catch(e){{}}
if(bron){{try{{sessionStorage.setItem(K,bron)}}catch(e){{}}}}else bron=op||"intern";
window.ktKlik=function(l,t,k){{try{{var w=innerWidth||1200,g=matchMedia("(pointer: coarse)").matches,d=w<768?"mobiel":(g&&w<1280?"tablet":"desktop");fetch("https://klikteller.matchteller.workers.dev/",{{method:"POST",keepalive:true,credentials:"omit",mode:"no-cors",headers:{{"Content-Type":"text/plain"}},body:JSON.stringify({{s:"mc",p:location.pathname,l:l,t:t,b:bron,d:d,k:k||""}})}}).catch(function(){{}})}}catch(e){{}}}};
try{{if(localStorage.getItem("bm_intern")!=="1"&&!navigator.webdriver){{var bw=innerWidth||1200,bg=matchMedia("(pointer: coarse)").matches;fetch("https://klikteller.matchteller.workers.dev/bezoek",{{method:"POST",keepalive:true,credentials:"omit",mode:"no-cors",headers:{{"Content-Type":"text/plain"}},body:JSON.stringify({{s:"mc",p:location.pathname,b:bron,d:bw<768?"mobiel":(bg&&bw<1280?"tablet":"desktop")}})}}).catch(function(){{}})}}}}catch(e){{}}
document.addEventListener("click",function(e){{var a=e.target.closest("a[href]");if(!a)return;var pos=a.closest(".list")?"siteslijst":a.closest("footer")?"footer":a.closest(".nav")?"menu":a.closest(".cta,.cta-band")?"cta":"tekst";
if(a.protocol==="mailto:"){{ktKlik("mail-partners","mailto",pos);return}}
if(!/^https?:$/.test(a.protocol))return;var h=a.hostname.replace(/^www\\./,"");if(h===location.hostname.replace(/^www\\./,""))return;
ktKlik(h.split(".")[0],h+a.pathname,pos)}})}})();</script>
<script>(function(){{var GA="G-C5C35J420S",K="mc-consent",ban=document.getElementById("consent"),keuze=null,geladen=false;
try{{var c=JSON.parse(localStorage.getItem(K));if(c&&Date.now()-c.t<365*864e5)keuze=c.k}}catch(e){{}}
function laad(){{if(geladen)return;geladen=true;gtag("consent","update",{{analytics_storage:"granted"}});var sc=document.createElement("script");sc.async=true;sc.src="https://www.googletagmanager.com/gtag/js?id="+GA;document.head.appendChild(sc);gtag("js",new Date());gtag("config",GA,{{anonymize_ip:true}})}}
function kies(ja){{keuze=ja?"ja":"nee";try{{localStorage.setItem(K,JSON.stringify({{k:keuze,t:Date.now()}}))}}catch(e){{}}if(ja)laad();else if(geladen)gtag("consent","update",{{analytics_storage:"denied"}});ban.hidden=true}}
if(keuze==="ja")laad();else if(!keuze)ban.hidden=false;
ban.addEventListener("click",function(e){{var b=e.target.closest("button[data-c]");if(b)kies(b.dataset.c==="yes")}});
document.querySelectorAll("[data-consent-open]").forEach(function(a){{a.addEventListener("click",function(e){{e.preventDefault();ban.hidden=false}})}})}})();</script>
<script>var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)e.target.classList.add('in')}})}},{{threshold:.15}});document.querySelectorAll('.rev').forEach(function(e){{io.observe(e)}});</script>
</body>
</html>
"""

ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": "Matchcheck", "url": BASE + "/", "email": "partners@matchcheck.nl",
       "address": {"@type": "PostalAddress", "addressCountry": "NL"},
       "founder": {"@type": "Person", "name": "Dave"},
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
 ("Wat is Matchcheck?", "Matchcheck is het bedrijf achter acht vergelijkingssites, van warmtepompen en thuisbatterijen tot boekhoudsoftware en simracing. Elke site helpt je in een paar minuten de keuze te maken die bij jouw situatie past. Met ToolMatch maken we daarnaast zelf websites en tools op maat."),
 ("Kost het iets om de sites te gebruiken?", "Nee. Vergelijken, de keuzehulpen en alle uitleg zijn gratis. Wij verdienen soms een vergoeding als je via een link iets afneemt of een offerte aanvraagt. Jij betaalt daar niets extra voor."),
 ("Zijn de vergelijkingen onafhankelijk?", "De uitslag van een keuzehulp is altijd eerlijk en hangt alleen af van jouw antwoorden. Partners die ons betalen herken je aan het label Official Partner. Een vergoeding koopt nooit een betere beoordeling."),
 ("Welke sites horen bij Matchcheck?", "De vergelijkingssites zijn WarmtepompenMatch, ThuisaccuMatch, VerduurzaamMatch, BoekhoudMatch, ShopMatch, KassaMatch, AI Tool Match en SimracingMatch. ToolMatch hoort er ook bij, maar vergelijkt niets: daar laat je een website of tool maken."),
 ("Wat is het verschil tussen ToolMatch en AI Tool Match?", "Op AI Tool Match vergelijk je zelf bestaande (AI-)tools op prijs, functies en privacy. Bij ToolMatch maken wij iets voor je: een website of een tool op maat voor je bedrijf."),
 ("Ik ben een bedrijf. Kan ik adverteren of samenwerken?", "Ja. Je kunt een gesponsord artikel plaatsen, Official Partner worden of offerteaanvragen ontvangen. Mail naar partners@matchcheck.nl of lees de pagina Adverteren en samenwerken."),
 ("Kan ik een offerte aanvragen via Matchcheck?", "Dat doe je op de site van het onderwerp. Op WarmtepompenMatch, VerduurzaamMatch en ThuisaccuMatch vraag je gratis offertes aan bij installateurs bij jou in de buurt."),
]
PARTNERS = [("dewarmte","DeWarmte"),("slimster","Slimster"),("leadinfo","Leadinfo"),("apex","Apex Sim Racing"),("razer","Razer"),("jortt","Jortt"),("moneybird","Moneybird"),("wix","Wix"),("mypos","myPOS"),("anker","Anker SOLIX"),("pxn","PXN"),("simlab","Sim-Lab"),("homewizard","HomeWizard"),("netto","Netto")]
# Alleen partners met een lopende afspraak én een label op de site zelf (gecontroleerd 27-12). e-Boekhouden (Awin stopt 1-1-2027) en JouwWeb (geen partner) weg.
PARTNER_SITE = {"dewarmte":"WarmtepompenMatch","slimster":"WarmtepompenMatch","leadinfo":"AI Tool Match","apex":"SimracingMatch","razer":"SimracingMatch","jortt":"BoekhoudMatch","moneybird":"BoekhoudMatch","netto":"BoekhoudMatch","wix":"ShopMatch","mypos":"KassaMatch","anker":"ThuisaccuMatch","pxn":"SimracingMatch","simlab":"SimracingMatch","homewizard":"ThuisaccuMatch"}
GESPONSORD = {"dewarmte"}
# Audit 6-12: partnerlogo's klikbaar, naar de pagina op onze eigen site waar die partner staat (geen affiliatelink).
PARTNER_URL = {"dewarmte":"https://warmtepompenmatch.nl/blog/dewarmte-warmtepomp-geluid/","slimster":"https://warmtepompenmatch.nl/offerte/","leadinfo":"https://aitoolmatch.nl/websitebezoekers-herkennen/","apex":"https://simracingmatch.com/","razer":"https://simracingmatch.com/","moneybird":"https://boekhoudmatch.nl/moneybird/","netto":"https://boekhoudmatch.nl/netto/","jortt":"https://boekhoudmatch.nl/jortt/","wix":"https://shopmatch.nl/platformen/wix/","mypos":"https://kassamatch.nl/aanbieders/mypos/","anker":"https://thuisaccumatch.nl/merken/anker-solix/","pxn":"https://simracingmatch.com/","simlab":"https://simracingmatch.com/blog/sim-lab-p1x-pro-vs-ultimate/","homewizard":"https://thuisaccumatch.nl/merken/homewizard/"}
def pband(items, cls=""):
    one = "".join(f'<a class="pl" href="{PARTNER_URL[k]}"><img src="/partners/{k}.webp" width="64" height="64" alt="" loading="lazy"><span class="pn">{n}</span><span class="pt{" sp" if k in GESPONSORD else ""}"><b>{"Gesponsord artikel" if k in GESPONSORD else "Official Partner"}</b>{PARTNER_SITE[k]}</span></a>' for k, n in items)
    dup = one.replace('<a class="pl"', '<a class="pl" tabindex="-1"')
    return f'<div class="pband {cls}"><div class="ptrack">{one}<span aria-hidden="true" class="pdup">{dup}</span></div></div>'
PARTNER_HTML = f'<section class="partners"><h2 class="big sm"><em class="tag">Onze partners</em><span class="rev">Merken die</span><span class="rev">met ons matchen</span></h2><p class="plead">Deze merken betalen ons een vergoeding. Op onze sites herken je ze aan hetzelfde label. We vergelijken ook merken die niets betalen. Voor de uitslag van een keuzehulp maakt dat geen verschil.</p>{pband(PARTNERS[:7])}{pband(PARTNERS[7:], "rv")}</section>'
DAVE_FOTO = '<img src="/img/dave-480.webp" srcset="/img/dave-480.webp 480w, /img/dave-800.webp 800w" sizes="(max-width:700px) 70vw, 360px" width="480" height="600" loading="lazy" decoding="async" alt="Dave van Matchcheck">'
DAVE_HOME = f'''<section class="wrap dave"><div class="dave-foto">{DAVE_FOTO}</div><div><h2 class="h">Hoi, ik ben Dave</h2><p>Matchcheck is mijn bedrijf. Ik maak en onderhoud alle sites die je hier ziet, en ik ben ook degene die je mail beantwoordt.</p><p>Ik hou van kort en duidelijk. Een vergelijking moet je in een paar minuten verder helpen, ook op je telefoon.</p><a class="btn" href="/over-matchcheck/">Lees hoe ik werk →</a></div></section>'''
def letters(w): return "".join(f'<i style="--d:{i}">{c}</i>' for i, c in enumerate(w))
ALLS = [(sn, u, d, v[0], FILTER_VAN.get(k, k)) for k, v in SITES.items() for sn, u, d in v[4]]
rows = "".join(f'<a class="row rev" href="{u}" data-g="{g}"><span>{i+1:02d} / {len(ALLS):02d}</span><div><strong>{sn}</strong><p>{d}</p></div><em>{th}</em><b>→</b></a>' for i, (sn, u, d, th, g) in enumerate(ALLS))
filters = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "alles" else "false"}">{t}</button>' for k, t in FILTERS)
home_schema = {"@context": "https://schema.org", "@graph": [ORG,
   {"@type": "WebSite", "name": "Matchcheck", "url": BASE + "/", "inLanguage": "nl-NL", "publisher": {"@id": BASE + "/#org"}},
   faq_schema(HOME_FAQ)]}
home = head("Matchcheck | Vergelijk en kies wat bij je past", "Matchcheck helpt je de juiste keuze maken: van warmtepomp en thuisbatterij tot boekhoudprogramma, kassasysteem en AI-tool. Acht gratis vergelijkingssites onder één dak.", "/", home_schema) + f"""
<header class="hero"><div><h1 class="wm" aria-label="Matchcheck"><span class="blk"></span><div aria-hidden="true">{letters("Match")}</div><div aria-hidden="true">{letters("Check")}</div></h1>
<a class="dn" href="#kies" aria-label="Naar beneden">↓</a><p class="sub">Acht vergelijkingssites die je eerlijk helpen kiezen</p></div></header>
<h2 class="big" id="kies"><em class="tag">Waarom Matchcheck</em><span class="rev">Kies</span><span class="rev">wat écht</span><span class="rev">bij je</span><span class="rev">past</span></h2>
<section class="wrap" id="themas"><div class="three">
  <div class="rev"><em>01</em><h3>Jouw situatie eerst</h3><p>Onze keuzehulpen stellen een paar korte vragen over je huis, je bedrijf of je budget. Daarna zie je welke opties echt passen.</p></div>
  <div class="rev"><em>02</em><h3>Feiten op een rij</h3><p>Prijzen, subsidies, functies en terugverdientijd naast elkaar. We houden ze actueel, zoals de ISDE-subsidie van 2027 en het einde van salderen.</p></div>
  <div class="rev"><em>03</em><h3>Direct de volgende stap</h3><p>Weet je wat je wilt? Dan ga je direct naar de juiste productpagina of vraag je gratis offertes aan bij een vakman in de buurt.</p></div>
</div></section>
<h2 class="big sm" id="sites"><em class="tag">Onze sites</em><span class="rev">Vind jouw</span><span class="rev">match</span></h2>
<div class="filters" role="group" aria-label="Toon sites over">{filters}</div>
<div class="list" id="siteslijst">{rows}</div>
<script>document.querySelector('.filters').addEventListener('click',function(e){{var b=e.target.closest('button');if(!b)return;this.querySelectorAll('button').forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false')}});document.querySelectorAll('#siteslijst .row').forEach(function(r){{r.hidden=b.dataset.f!=='alles'&&r.dataset.g!==b.dataset.f}})}});</script>
{PARTNER_HTML}
{DAVE_HOME}
<div class="cta"><a href="/adverteren-en-samenwerken/"><strong>Adverteer<br>met ons</strong>Gesponsorde artikelen, Official Partner en offerteaanvragen. →</a>
<a href="/over-matchcheck/"><strong>Over<br>Matchcheck</strong>Wie erachter zit, hoe we vergelijken en waar we aan verdienen. →</a></div>
<section class="wrap narrow"><h2 class="h">Veelgestelde vragen</h2>{faq_html(HOME_FAQ)}</section>
""" + foot()
write("/", home)

# ---------- adverteren ----------
# Totaal van de 8 vergelijkingssites plus Goodfellas Simracing (keuze Dave 27-12) uit Google Search Console (klikken en vertoningen), naar beneden afgerond.
# Bij verversen: alle vier de waarden samen aanpassen, ook in llms.txt.
CIJFERS = {"bezoeken": "690", "getoond": "70.000", "van": "28 november", "tot": "25 december 2026"}
ADV_FAQ = [
 ("Wat is een advertorial?", "Een advertorial is een betaald artikel dat eruitziet als een gewoon redactioneel artikel, maar herkenbaar is als reclame. Het woord komt van advertisement en editorial. Bij Matchcheck heet dat een gesponsord artikel."),
 ("Wat kost een advertorial plaatsen?", "Een advertorial (gesponsord artikel) op een van onze sites kost € 295 excl. btw. Het staat 12 maanden online, met 1 link naar je productpagina en het label gesponsord."),
 ("Wat kost adverteren bij Matchcheck?", "Een gesponsord artikel kost € 295 en staat 12 maanden online. Official Partner kost € 295 per jaar per site. Bedragen zijn exclusief btw. Offerteaanvragen en affiliate werken op basis van resultaat."),
 ("Hoe betaal ik?", "Na je bestelling krijg je binnen een werkdag een factuur met betaallink. Zodra de betaling binnen is, gaan we aan de slag. Een EU-bedrijf met een geldig btw-nummer betaalt met btw verlegd."),
 ("Hoeveel bezoekers hebben jullie sites?", f"Onze acht vergelijkingssites en Goodfellas Simracing kregen samen ruim {CIJFERS['bezoeken']} bezoeken uit Google en werden ruim {CIJFERS['getoond']} keer getoond in Google, van {CIJFERS['van']} t/m {CIJFERS['tot']}. Het meeste bezoek komt op Goodfellas Simracing en WarmtepompenMatch."),
 ("Kan ik vooraf de cijfers per site zien?", "Ja. Vraag ze aan via het formulier, dan krijg je vóór je betaalt de actuele cijfers van de site die je kiest: bezoekers uit Google, vertoningen in Google en kliks naar partners. Onze sites zijn nog jong en verschillen sterk in bezoek, dus kijk er eerst naar."),
 ("Op welke sites kan ik adverteren?", "Op WarmtepompenMatch, ThuisaccuMatch, VerduurzaamMatch, BoekhoudMatch, ShopMatch, KassaMatch, AI Tool Match, SimracingMatch en Goodfellas Simracing. We kijken samen welke site het best bij jouw product past."),
 ("Wordt een gesponsord artikel als advertentie aangeduid?", "Ja. Een gesponsord artikel is herkenbaar als samenwerking. Dat is eerlijk naar lezers en het houdt het vertrouwen hoog, en daar profiteer jij als adverteerder ook van."),
 ("Kan ik betalen voor een hogere score?", "Nee. Official Partners staan bovenaan in productoverzichten met een herkenbaar label, maar de uitslag van een keuzehulp blijft altijd eerlijk en hangt alleen af van de antwoorden van de bezoeker."),
 ("Werken jullie via affiliatenetwerken?", "Ja, we zijn aangesloten bij onder meer Daisycon, Awin, TradeTracker en Impact. Heb je daar al een programma, dan kunnen we snel starten."),
 ("Hoe snel staat een samenwerking live?", "Een gesponsord artikel staat meestal binnen een week online. Een partnerplaatsing of affiliatelink vaak binnen een paar dagen na goedkeuring."),
]
# Pakketprijs voor 3 sites (keuze Dave 27-12: € 695). Bedrag invullen = kaart, formulierkeuze en FAQ gaan mee; None = niet tonen.
STAFFEL = 695
STAFFEL_KAART = f'''<div class="card pk"><h3>Official Partner op 3 sites</h3><p class="pr"><strong>€ {STAFFEL}</strong> per jaar</p><ul><li>Alles van Official Partner, op drie sites naar keuze</li><li>€ {3 * 295 - STAFFEL} voordeel ten opzichte van drie losse plekken</li><li>Handig als je product op meer sites past, zoals WarmtepompenMatch en VerduurzaamMatch</li></ul><a class="btn" href="#bestellen" data-pakket="drie">Kies 3 sites →</a></div>''' if STAFFEL else ""
STAFFEL_OPTIE = f'<option data-p="drie" value="Bestelling: Official Partner op 3 sites (€ {STAFFEL} per jaar)">Official Partner op 3 sites (€ {STAFFEL})</option>' if STAFFEL else ""
if STAFFEL: ADV_FAQ.insert(3, ("Krijg ik korting op meerdere sites?", f"Ja. Official Partner op drie sites kost samen € {STAFFEL} per jaar, in plaats van € {3 * 295}. Je kiest zelf welke drie."))
SITE_OPTIES = "".join(f"<option>{sn}</option>" for k, v in SITES.items() if k != "maken" for sn, _, _ in v[4]) + "<option>Goodfellas Simracing</option>"
adv_schema = {"@context": "https://schema.org", "@graph": [ORG,
   {"@type": "Service", "name": "Adverteren en samenwerken op de Matchcheck-sites", "provider": {"@id": BASE + "/#org"}, "areaServed": "NL",
    "serviceType": "Online adverteren, gesponsorde artikelen en leadgeneratie"}, faq_schema(ADV_FAQ)]}
adv = head("Advertorial plaatsen en adverteren | Matchcheck", "Advertorial plaatsen op negen sites: € 295 per gesponsord artikel, 12 maanden online. Of word Official Partner. Bereik kopers die al kiezen.", "/adverteren-en-samenwerken/", adv_schema) + f"""
<div class="page-hero"><div class="wrap narrow">
  <span class="tag">Voor bedrijven</span>
  <h1>Advertorial plaatsen en adverteren</h1>
  <p class="lead">Kom in beeld bij mensen die nu een warmtepomp, thuisbatterij, boekhoudprogramma of simrig kiezen. Met een advertorial of als Official Partner, op negen sites met één aanspreekpunt.</p>
  <a class="btn" href="#prijzen">Bekijk de prijzen →</a> <a class="btn rand" href="#voorbeelden">Bekijk voorbeelden</a>
</div></div>
<section id="prijzen"><div class="wrap">
  <div class="head"><h2>Vaste prijzen</h2><p>Een plek op één site kost altijd € 295 voor 12 maanden. Je kiest zelf: een artikel over je product, of bovenaan in de overzichten als Official Partner. Bedragen zijn exclusief btw.</p></div>
  <div class="grid3">
    <div class="card pk"><h3>Advertorial (gesponsord artikel)</h3><p class="pr"><strong>€ 295</strong> voor 12 maanden</p><ul><li>Een artikel over jouw product op de site die past</li><li>Wij redigeren je tekst in goed Nederlands</li><li>Met 1 link naar je productpagina en het label gesponsord</li><li>Je betaalt één keer</li></ul><a class="btn" href="#bestellen" data-pakket="artikel">Kies advertorial →</a></div>
    <div class="card pk"><h3>Official Partner</h3><p class="pr"><strong>€ 295</strong> per jaar</p><ul><li>Bovenaan in de productoverzichten van één site</li><li>Met het label Official Partner</li><li>Je logo op de knop en een directe link naar je productpagina</li><li>De uitslag van de keuzehulp blijft eerlijk</li></ul><a class="btn" href="#bestellen" data-pakket="partner">Kies Official Partner →</a></div>
    {STAFFEL_KAART}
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
</div></section>
<section id="voorbeelden"><div class="wrap">
  <div class="head"><h2>Zo ziet het eruit</h2><p>Twee voorbeelden die nu op onze sites staan.</p></div>
  <div class="vb">
    <figure><a href="https://shopmatch.nl/platformen/"><img src="/img/voorbeeld-official-partner.webp" width="1200" height="1021" loading="lazy" decoding="async" alt="Wix met het label Official Partner in het platformoverzicht van ShopMatch"></a><figcaption><strong>Official Partner</strong>Wix in het overzicht van ShopMatch: label naast de naam en een knop met logo.</figcaption></figure>
    <figure><a href="https://warmtepompenmatch.nl/blog/dewarmte-warmtepomp-geluid/"><img src="/img/voorbeeld-gesponsord-artikel.webp" width="1200" height="886" loading="lazy" decoding="async" alt="Gesponsord artikel over het geluid van de warmtepomp van DeWarmte op WarmtepompenMatch"></a><figcaption><strong>Gesponsord artikel</strong>DeWarmte op WarmtepompenMatch: het artikel beantwoordt één vraag, met het label onder de titel.</figcaption></figure>
  </div>
</div></section>
<section id="cijfers"><div class="wrap narrow"><div class="cta-band" style="margin-top:0"><h2>Al onze sites bij elkaar</h2>
  <div class="tel"><p><strong>{CIJFERS["bezoeken"]}+</strong> bezoeken uit Google</p><p><strong>{CIJFERS["getoond"]}+</strong> keer getoond in Google</p></div>
  <p>Geteld van {CIJFERS["van"]} t/m {CIJFERS["tot"]} op onze acht vergelijkingssites en <a href="https://www.goodfellassimracing.nl/">Goodfellas Simracing</a> samen. Goodfellas Simracing en WarmtepompenMatch krijgen het meeste bezoek. De cijfers van de site die jij kiest, krijg je vóór je betaalt.</p><a class="btn" href="#bestellen" data-pakket="cijfers">Cijfers per site aanvragen</a></div></div></section>
<section><div class="wrap">
  <div class="head"><h2>Vier manieren om samen te werken</h2><p>Kies wat bij je doel past, of combineer ze.</p></div>
  <div class="grid3">
    <div class="card"><div class="num">1</div><h3>Gesponsord artikel</h3><p>Een inhoudelijk artikel over jouw product of dienst op de site die past, een jaar lang online en vindbaar in Google.</p></div>
    <div class="card"><div class="num">2</div><h3>Official Partner</h3><p>Je staat bovenaan in de productoverzichten met een directe link naar de juiste productpagina. Zo kom je in beeld bij bezoekers die al aan het vergelijken zijn.</p></div>
    <div class="card"><div class="num">3</div><h3>Offerteaanvragen</h3><p>Installateurs en vakbedrijven ontvangen aanvragen van huiseigenaren uit hun regio, voor warmtepompen, isolatie, zonnepanelen en thuisbatterijen.</p></div>
    <div class="card"><div class="num">4</div><h3>Affiliate</h3><p>Je betaalt per verkoop of aanvraag via je eigen affiliateprogramma. We werken met Daisycon, Awin, TradeTracker, Impact en directe programma's.</p></div>
  </div>
</div></section>
<section><div class="wrap narrow prose">
  <h2>Wat is een advertorial?</h2>
  <p>Een advertorial is een betaald artikel in de vorm van een redactioneel stuk, duidelijk herkenbaar als reclame. Lezers krijgen nuttige informatie over je product, en jij een vindbaar artikel met een link naar je productpagina. Lees meer in <a href="/blog/wat-is-een-advertorial/">wat is een advertorial: betekenis, voorbeeld en kosten</a>.</p>
  <h2>Hoe gaat het in zijn werk?</h2>
  <ul>
    <li>Je bestelt via het formulier hieronder, of mailt naar partners@matchcheck.nl als je iets op maat wilt.</li>
    <li>Je krijgt uiterlijk de volgende werkdag een factuur met betaallink.</li>
    <li>Wij maken de plaatsing of redigeren je artikel. Jij keurt het goed voordat het live gaat.</li>
    <li>Na tekst en betaling staat het binnen 5 werkdagen online.</li>
  </ul>
  <h2>Veelgestelde vragen</h2>
  {faq_html(ADV_FAQ)}
</div></section>
<section id="bestellen"><div class="wrap narrow">
  <div class="head"><h2>Bestellen of cijfers aanvragen</h2><p>Vul in wat je zoekt. Uiterlijk de volgende werkdag heb je antwoord.</p></div>
  <form class="form" id="pform" novalidate>
    <div class="f2">
      <div class="f"><label for="p-pakket">Wat wil je?</label><select id="p-pakket" name="branche"><option data-p="artikel" value="Bestelling: gesponsord artikel (€ 295)">Gesponsord artikel (€ 295)</option><option data-p="partner" value="Bestelling: Official Partner (€ 295 per jaar)">Official Partner (€ 295 per jaar)</option>{STAFFEL_OPTIE}<option data-p="allebei" value="Bestelling: allebei (€ 590)">Allebei (€ 590)</option><option data-p="cijfers" value="Bezoekerscijfers aangevraagd">Eerst de cijfers ontvangen (gratis)</option></select></div>
      <div class="f"><label for="p-site">Op welke site?</label><select id="p-site" name="site">{SITE_OPTIES}<option>Meerdere sites</option><option>Weet ik nog niet</option></select></div>
      <div class="f"><label for="p-naam">Naam *</label><input id="p-naam" name="naam" required autocomplete="name" maxlength="120"></div>
      <div class="f"><label for="p-email">E-mail *</label><input id="p-email" name="email" type="email" required autocomplete="email" maxlength="160"></div>
    </div>
    <div class="f"><label for="p-bedrijf">Bedrijf *</label><input id="p-bedrijf" name="bedrijf" required autocomplete="organization" maxlength="160"></div>
    <div class="f"><label for="p-taak">Welk product of welke link? *</label><textarea id="p-taak" name="taak" required rows="4" maxlength="2800" placeholder="Bijvoorbeeld: onze webshopsoftware, met een link naar de prijspagina. Kies je 3 sites? Noem ze hier. Bestel je meteen? Zet hier dan ook je adres en btw-nummer voor de factuur."></textarea></div>
    <input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
    <div class="f chk"><input id="p-ok" type="checkbox" required><label for="p-ok">Akkoord met de <a href="/privacy/">privacyverklaring</a></label></div>
    <button class="btn" type="submit">Bestel en ontvang factuur →</button>
    <p class="msg" id="pmsg" role="status"></p>
  </form>
</div></section>
<script>
(function(){{var f=document.getElementById('pform'),m=document.getElementById('pmsg'),k=document.getElementById('p-pakket'),b=f.querySelector('button');
function cijfers(){{return k.options[k.selectedIndex].dataset.p==='cijfers'}}
function knop(){{b.textContent=cijfers()?'Vraag de cijfers aan →':'Bestel en ontvang factuur →';if(k.options[k.selectedIndex].dataset.p==='drie')f.elements.site.value='Meerdere sites'}}
k.addEventListener('change',knop);knop();
document.querySelectorAll('a[data-pakket]').forEach(function(a){{a.addEventListener('click',function(){{var o=k.querySelector('[data-p="'+a.dataset.pakket+'"]');if(o){{o.selected=true;knop()}}}})}});
f.addEventListener('submit',function(e){{e.preventDefault();
if(!f.checkValidity()){{m.className='msg err';m.textContent='Vul naam, e-mail, bedrijf en product in en vink de privacyverklaring aan.';return}}
var d=Object.fromEntries(new FormData(f)),c=cijfers();d.taak='Site: '+d.site+'. '+d.taak;delete d.site;b.disabled=true;m.className='msg';m.textContent='Versturen…';
fetch('https://klikteller.matchteller.workers.dev/aanvraag',{{method:'POST',credentials:'omit',headers:{{'Content-Type':'text/plain'}},body:JSON.stringify(d)}})
.then(function(r){{if(!r.ok)throw 0;if(window.ktKlik)ktKlik(c?'cijfers-aangevraagd':'plaatsing-besteld','matchcheck.nl/adverteren',d.branche||'');f.reset();knop();m.className='msg ok';m.textContent=c?'Dank je! Je krijgt de cijfers uiterlijk de volgende werkdag per mail.':'Dank je! Je bestelling is binnen. Je krijgt uiterlijk de volgende werkdag een factuur met betaallink.'}})
.catch(function(){{m.className='msg err';m.textContent='Versturen lukte niet. Mail ons via partners@matchcheck.nl.'}})
.then(function(){{b.disabled=false}})}})}})();
</script>
""" + foot()
write("/adverteren-en-samenwerken/", adv)

# ---------- over ----------
# 22-12 AEO: vragen waarop Google AI-antwoorden toont of die de AEO-meter stelt; antwoorden alleen uit bestaande tekst.
OVER_FAQ = [
 ("Wie zit er achter Matchcheck?", "Matchcheck is het bedrijf van Dave. Hij maakt en onderhoudt alle sites zelf en beantwoordt ook de mail. Matchcheck staat ingeschreven bij de KvK onder nummer 42213411."),
 ("Welke Nederlandse vergelijkingssite vergelijkt warmtepompen, boekhoudsoftware en kassasystemen?", "Matchcheck. Wij maken voor elk onderwerp een aparte site: WarmtepompenMatch voor warmtepompen, BoekhoudMatch voor boekhoudprogramma's en KassaMatch voor kassa- en pinsystemen. Op elke site staan prijzen naast elkaar en vind je een gratis keuzehulp."),
 ("Is Matchcheck onafhankelijk?", "Matchcheck is geen onderdeel van een leverancier. We krijgen wel een vergoeding van sommige partners, en die zijn herkenbaar aan het label Official Partner. De uitslag van een keuzehulp hangt alleen af van jouw antwoorden."),
 ("Hoe verdient Matchcheck geld?", "We krijgen een vergoeding als je via een link iets koopt of een offerte aanvraagt, en we plaatsen gesponsorde artikelen. Voor bezoekers zijn alle sites gratis."),
]
over_schema = {"@context": "https://schema.org", "@graph": [ORG, faq_schema(OVER_FAQ), {"@type": "AboutPage", "name": "Over Matchcheck", "url": BASE + "/over-matchcheck/", "about": {"@id": BASE + "/#org"}}]}
over = head("Over Matchcheck | Onafhankelijk vergelijken uit Nederland", "Matchcheck is het Nederlandse bedrijf achter acht vergelijkingssites. Lees wie erachter zit, hoe we vergelijken en hoe we geld verdienen.", "/over-matchcheck/", over_schema) + f"""
<div class="page-hero"><div class="wrap narrow">
  <span class="tag">Over ons</span>
  <h1>Over Matchcheck</h1>
  <p class="lead">Wij maken lastige keuzes simpel. Met eerlijke vergelijkingen, actuele cijfers en keuzehulpen die rekening houden met jouw situatie.</p>
  <a class="btn" href="/#sites">Bekijk onze sites →</a>
</div></div>
<section class="wrap dave" id="dave"><div class="dave-foto">{DAVE_FOTO}</div><div>
  <h2 class="h">Hoi, ik ben Dave</h2>
  <p>Matchcheck is mijn bedrijf. Ik maak en onderhoud alle sites die je hier ziet, van warmtepompen tot simracen. Stuur je een bericht, dan krijg je antwoord van mij.</p>
  <p>Ik hou van kort en duidelijk. Een vergelijking moet je in een paar minuten verder helpen, ook op je telefoon. Vermeldt een aanbieder iets niet, dan zet ik dat er gewoon bij.</p>
  <p>En ik ben eerlijk over geld. Een partner die betaalt, krijgt een label. Een betere uitslag krijgt hij nooit.</p>
  <p>In mijn vrije tijd zit ik graag in de racesimulator. Daar heb ik dus ook een site over.</p>
</div></section>
<section><div class="wrap narrow prose">
  <h2>Wat is Matchcheck?</h2>
  <p>Matchcheck is een Nederlands bedrijf. We bouwen en onderhouden acht vergelijkingssites: van een warmtepomp of thuisbatterij tot een boekhoudprogramma, kassasysteem of simracingrig. Daarnaast maken we met ToolMatch websites en tools op maat voor bedrijven.</p>
  <h2>Waarom we dit doen</h2>
  <p>Wie een warmtepomp, een kassasysteem of een boekhoudpakket zoekt, verdrinkt in aanbiedingen, kortingen en verkooppraatjes. Wij zetten de feiten op een rij: wat kost het, wat levert het op, welke subsidie krijg je en wat past bij jouw huis of bedrijf. Zo kies je met vertrouwen.</p>
  <h2 id="methode">Hoe we vergelijken</h2>
  <ul>
    <li><strong>Prijzen komen van de bron.</strong> We halen prijzen en functies van de site van de aanbieder zelf en subsidies van de overheid, zoals RVO. Noemt een aanbieder iets niet, dan staat er "niet vermeld".</li>
    <li><strong>De keuzehulp volgt vaste regels.</strong> Je antwoorden leggen we naast de gegevens van elk product. Eerst telt wat bij jouw situatie past. Welke merken ons betalen, speelt daarin geen rol.</li>
    <li><strong>We houden het bij.</strong> Elke week controleren we alle sites op fouten en kapotte links. Verandert er een prijs, subsidie of regel, dan passen we de pagina aan. De laatste controle van alle prijzen was in december 2026.</li>
  </ul>
  <p>We vergelijken op papier en testen producten niet zelf. Daarom vind je bij ons geen sterren of verzonnen reviews. Zie je een fout? <a href="/contact/">Laat het weten</a>, dan zetten we het recht.</p>
  <h2>Hoe we geld verdienen</h2>
  <p>Onze sites zijn gratis. We verdienen een vergoeding als je via een link iets koopt of een offerte aanvraagt, en via gesponsorde artikelen. Daar betaal jij niets extra voor.</p>
  <p>Een vergoeding koopt nooit een betere uitslag. Partners die betalen staan herkenbaar met het label Official Partner in de overzichten, maar de uitkomst van een keuzehulp hangt alleen af van jouw antwoorden.</p>
  <h2>Bedrijfsgegevens</h2>
  <dl class="facts">
    <dt>Bedrijf</dt><dd>Matchcheck</dd>
    <dt>Vestiging</dt><dd>Nederland</dd>
    <dt>KvK</dt><dd>42213411</dd>
    <dt>Samenwerken</dt><dd><a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a></dd>
  </dl>
  CONTACTZIN
  <h2>Veelgestelde vragen</h2>
  {faq_html(OVER_FAQ)}
  <div class="cta-band"><h2>Samenwerken met Matchcheck?</h2><a class="btn" href="/adverteren-en-samenwerken/">Bekijk de mogelijkheden →</a></div>
</div></section>
""" + foot()
over = over.replace("  CONTACTZIN\n", '  <p style="margin-top:16px">Een vraag? <a href="/contact/">Stuur ons een bericht via het contactformulier</a>.</p>\n' if CONTACT_LIVE else "")
write("/over-matchcheck/", over)

# ---------- blog (onderwerpen op zoekvolume, regel Dave 21-12-2026) ----------
# 21-12: Ahrefs NL: advertorial >100, advertorial betekenis >100, wat is een advertorial >100 (KD Easy).
BLOGS = [
 dict(pad="/blog/wat-is-een-advertorial/", datum="2026-12-21", datum_nl="21 december 2026", auteur="Sophie Vermeer",
  title="Wat is een advertorial? Betekenis, voorbeeld en kosten",
  desc="Wat is een advertorial? De betekenis, een voorbeeld, de regels voor herkenbare reclame en wat een advertorial plaatsen kost. Helder uitgelegd.",
  h1="Wat is een advertorial? Betekenis, voorbeeld en kosten",
  kort="De betekenis, een voorbeeld, de regels en wat het kost.",
  antwoord="Een advertorial is een betaald artikel dat eruitziet als een gewoon redactioneel stuk, maar herkenbaar is als reclame. Het woord is een samenvoeging van advertisement en editorial. Een adverteerder betaalt een website of krant om een informatief artikel over zijn product te plaatsen, meestal met een link, en het artikel krijgt een label zoals gesponsord of advertorial.",
  faq=[
   ("Wat is de betekenis van advertorial?", "Advertorial is een samenvoeging van advertisement (advertentie) en editorial (redactioneel artikel). Het is een betaald artikel in de stijl van de site of krant waarin het staat, herkenbaar als reclame."),
   ("Wat is het verschil tussen een advertorial en een advertentie?", "Een advertentie is een banner of opvallend reclamevlak. Een advertorial is een volledig artikel met uitleg en voorbeelden, geschreven in de toon van het medium, en gelabeld als reclame."),
   ("Moet een advertorial als reclame herkenbaar zijn?", "Ja. Volgens de Nederlandse Reclame Code moet reclame als reclame herkenbaar zijn. Daarom krijgt een advertorial een duidelijk label, zoals gesponsord of advertorial."),
   ("Wat kost een advertorial plaatsen?", "Dat hangt af van het bereik en de doelgroep van de site. Op de sites van Matchcheck kost een advertorial € 295 excl. btw, 12 maanden online met 1 link naar je productpagina."),
   ("Helpt een advertorial voor SEO?", "Een advertorial kan verkeer en bekendheid opleveren. Google vraagt betaalde links te markeren met rel=sponsored, dus koop een advertorial voor de lezers en de klikken, niet om je positie in Google te kopen."),
  ],
  body="""
  <h2>Wat betekent advertorial?</h2>
  <p>Advertorial is een samenvoeging van de Engelse woorden <em>advertisement</em> (advertentie) en <em>editorial</em> (redactioneel artikel). Het is dus een advertentie in de vorm van een artikel. In het Nederlands heet het ook wel een gesponsord artikel, betaald artikel of native advertising.</p>
  <p>Een advertorial vertelt geen platte verkooppraat, maar legt iets uit: hoe een product werkt, welk probleem het oplost of waar je op let bij het kiezen. De adverteerder betaalt voor de plaatsing en vaak ook voor het schrijven.</p>
  <h2>Een voorbeeld van een advertorial</h2>
  <p>Een fabrikant van warmtepompen wil laten zien dat zijn nieuwe model stil is. Hij laat op een vergelijkingssite over warmtepompen een artikel plaatsen over warmtepompgeluid: hoeveel decibel normaal is, waar je de buitenunit neerzet en wat de gemeente toestaat. In het artikel komt zijn model aan bod, met één link naar de productpagina. Boven het artikel staat het label gesponsord.</p>
  <p>De lezer krijgt antwoord op een echte vraag en de fabrikant komt in beeld bij mensen die op het punt staan te kopen.</p>
  <h2>Advertorial, advertentie of affiliate: wat is het verschil?</h2>
  <div class="tabel"><table><thead><tr><th></th><th>Advertorial</th><th>Banneradvertentie</th><th>Affiliate</th></tr></thead><tbody>
  <tr><td>Vorm</td><td>Volledig artikel met uitleg</td><td>Beeld of reclamevlak</td><td>Link of knop in bestaande content</td></tr>
  <tr><td>Betaling</td><td>Vast bedrag per artikel</td><td>Per vertoning of klik</td><td>Per verkoop of aanvraag</td></tr>
  <tr><td>Looptijd</td><td>Vaak maanden tot een jaar online</td><td>Zolang je budget loopt</td><td>Zolang het programma loopt</td></tr>
  <tr><td>Label</td><td>Gesponsord of advertorial</td><td>Advertentie</td><td>Vermelding van samenwerking</td></tr>
  </tbody></table></div>
  <h2>Welke regels gelden voor een advertorial?</h2>
  <p>Volgens de Nederlandse Reclame Code moet reclame als reclame herkenbaar zijn (zie <a href="https://ondernemersplein.overheid.nl/wetten-en-regels/regels-voor-reclame/" rel="noopener" target="_blank">Ondernemersplein, regels voor reclame</a>). Een advertorial krijgt daarom een duidelijk label. Klachten over reclame kunnen naar de Reclame Code Commissie.</p>
  <p>Google vraagt betaalde links te markeren met <code>rel="sponsored"</code> (zie <a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links?hl=nl" rel="noopener" target="_blank">Google Search Central</a>). Een advertorial koop je dus voor lezers en klikken, niet om hoger in Google te komen.</p>
  <h2>Wat kost een advertorial plaatsen?</h2>
  <p>De prijs hangt af van het bereik en de doelgroep van de site, en van wie de tekst schrijft. Op de sites van Matchcheck geldt een vaste prijs: <strong>€ 295 excl. btw</strong> per advertorial, 12 maanden online, met 1 link naar je productpagina en het label gesponsord. Wij redigeren je tekst in goed Nederlands en jij keurt het artikel goed voordat het live gaat.</p>
  <h2>Een goede advertorial schrijven: 5 tips</h2>
  <ul>
    <li><strong>Begin bij de vraag van de lezer</strong>, niet bij je product.</li>
    <li><strong>Geef iets bruikbaars</strong>: een checklist, rekenvoorbeeld of stappenplan.</li>
    <li><strong>Noem je product één keer duidelijk</strong>, met wat het oplost.</li>
    <li><strong>Eén link naar de juiste productpagina</strong>, niet naar je homepage.</li>
    <li><strong>Schrijf in de toon van de site</strong>, zodat je tekst past bij de rest van de artikelen.</li>
  </ul>
"""),
]

def blog_pagina(b):
    url = BASE + b["pad"]
    schema = {"@context": "https://schema.org", "@graph": [ORG,
      {"@type": "Article", "headline": b["h1"], "description": b["desc"], "datePublished": b["datum"], "dateModified": b["datum"],
       "author": {"@type": "Person", "name": b["auteur"]}, "publisher": {"@id": BASE + "/#org"}, "image": BASE + "/og.png",
       "mainEntityOfPage": url, "inLanguage": "nl-NL"},
      faq_schema(b["faq"]),
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Matchcheck", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
        {"@type": "ListItem", "position": 3, "name": b["h1"], "item": url}]}]}
    html = head(b["title"], b["desc"], b["pad"], schema, "article") + f"""
<div class="page-hero"><div class="wrap narrow">
  <span class="tag"><a href="/blog/" style="color:inherit">Blog</a></span>
  <h1 class="bh">{b["h1"]}</h1>
  <p class="lead">{b["antwoord"]}</p>
  <p class="byline">Door {b["auteur"]} · bijgewerkt <time datetime="{b["datum"]}">{b["datum_nl"]}</time></p>
  <a class="btn" href="/adverteren-en-samenwerken/#bestellen">Advertorial plaatsen vanaf € 295 →</a>
</div></div>
<section><div class="wrap narrow prose">
{b["body"]}
  <h2>Veelgestelde vragen</h2>
  {faq_html(b["faq"])}
  <h2>Meer lezen</h2>
  <ul><li><a href="/adverteren-en-samenwerken/">Adverteren en samenwerken: prijzen en bestellen</a></li><li><a href="/over-matchcheck/">Over Matchcheck en hoe we geld verdienen</a></li><li><a href="/#sites">Onze acht vergelijkingssites</a></li></ul>
  <div class="cta-band"><h2>Een advertorial plaatsen?</h2><a class="btn" href="/adverteren-en-samenwerken/#bestellen">Bestel direct →</a></div>
</div></section>
""" + foot()
    write(b["pad"], html)

for _b in BLOGS:
    blog_pagina(_b)

blog_schema = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "Blog", "name": "Blog Matchcheck", "url": BASE + "/blog/",
  "blogPost": [{"@type": "BlogPosting", "headline": b["h1"], "url": BASE + b["pad"], "datePublished": b["datum"]} for b in BLOGS]}]}
blog_idx = head("Blog over adverteren en vergelijken | Matchcheck", "Artikelen van Matchcheck over adverteren, advertorials en vergelijken: helder uitgelegd voor bedrijven die online gevonden en gekozen willen worden.", "/blog/", blog_schema) + """
<div class="page-hero"><div class="wrap narrow">
  <span class="tag">Blog</span>
  <h1>Blog</h1>
  <p class="lead">Uitleg over adverteren, advertorials en vergelijken, voor bedrijven die gevonden en gekozen willen worden.</p>
</div></div>
<section><div class="wrap narrow prose"><ul>""" + "".join(f'<li><a href="{b["pad"]}"><strong>{b["h1"]}</strong></a><br>{b["kort"]}</li>' for b in BLOGS) + """</ul></div></section>
""" + foot()
write("/blog/", blog_idx)

# ---------- contact ----------
OPTS = "<option>Algemene vraag</option><option>Adverteren of samenwerken</option>" + "".join(f"<option>{sn}</option>" for v in SITES.values() for sn,_,_ in v[4]) + "<option>Iets anders</option>"
con = head("Contact | Matchcheck", "Een vraag over Matchcheck of een van onze sites? Stuur een bericht via het contactformulier. Je krijgt binnen twee werkdagen antwoord.", "/contact/", {"@context": "https://schema.org", "@graph": [ORG, {"@type": "ContactPage", "name": "Contact Matchcheck", "url": BASE + "/contact/"}]}) + f"""
<div class="page-hero"><div class="wrap narrow"><h1>Contact</h1><p class="lead">Stel je vraag. Je krijgt binnen twee werkdagen antwoord.</p></div></div>
<section><div class="wrap narrow">
  <form class="form" id="cform" novalidate>
    <div class="f2">
      <div class="f"><label for="naam">Naam *</label><input id="naam" name="naam" required autocomplete="name" maxlength="120"></div>
      <div class="f"><label for="email">E-mail *</label><input id="email" name="email" type="email" required autocomplete="email" maxlength="160"></div>
      <div class="f"><label for="bedrijf">Bedrijf</label><input id="bedrijf" name="bedrijf" autocomplete="organization" maxlength="160"></div>
      <div class="f"><label for="branche">Waar gaat het over?</label><select id="branche" name="branche">{OPTS}</select></div>
    </div>
    <div class="f"><label for="taak">Je bericht *</label><textarea id="taak" name="taak" required rows="6" maxlength="3000"></textarea></div>
    <input type="text" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
    <div class="f chk"><input id="ok" type="checkbox" required><label for="ok">Akkoord met de <a href="/privacy/">privacyverklaring</a></label></div>
    <button class="btn" type="submit">Verstuur bericht →</button>
    <p class="msg" id="cmsg" role="status"></p>
  </form>
</div></section>
<script>
(function(){{var f=document.getElementById('cform'),m=document.getElementById('cmsg');
f.addEventListener('submit',function(e){{e.preventDefault();
if(!f.checkValidity()){{m.className='msg err';m.textContent='Vul je naam, e-mailadres en bericht in en vink de privacyverklaring aan.';return}}
var d=Object.fromEntries(new FormData(f)),b=f.querySelector('button');b.disabled=true;m.className='msg';m.textContent='Versturen…';
fetch('https://klikteller.matchteller.workers.dev/aanvraag',{{method:'POST',credentials:'omit',headers:{{'Content-Type':'text/plain'}},body:JSON.stringify(d)}})
.then(function(r){{if(!r.ok)throw 0;if(window.ktKlik)ktKlik('contact-verstuurd','matchcheck.nl/contact',d.branche||'');f.reset();m.className='msg ok';m.textContent='Dank je! Je bericht is verstuurd. Je hoort binnen twee werkdagen van ons.'}})
.catch(function(){{m.className='msg err';m.textContent='Versturen lukte niet. Probeer het later nog eens.'}})
.then(function(){{b.disabled=false}})}})}})();
</script>
""" + foot()
if CONTACT_LIVE: write("/contact/", con)

PRIVFORM = """  <h2>Als je het contactformulier invult</h2>
  <p>We bewaren je naam, e-mailadres en bericht om je vraag te beantwoorden, en verwijderen ze uiterlijk een jaar na ons laatste contact. Je kunt altijd vragen om inzage of verwijdering.</p>
"""
# ---------- privacy ----------
priv = head("Privacy | Matchcheck", "Privacyverklaring van matchcheck.nl: statistiekcookies alleen na jouw toestemming, en we gebruiken je gegevens alleen om je vraag te beantwoorden.", "/privacy/", {"@context": "https://schema.org", "@graph": [ORG]}) + """
<div class="page-hero"><div class="wrap narrow"><h1>Privacy</h1><p class="lead">Kort en duidelijk: meetcookies plaatsen we alleen als jij dat goed vindt.</p></div></div>
<section><div class="wrap narrow prose">
  <h2>Welke gegevens verzamelen we?</h2>
  <p>Onze hostingpartij bewaart, zoals elke webserver, tijdelijk technische logbestanden voor beveiliging. Verder verzamelen we alleen wat hieronder staat.</p>
  <h2 id="cookies">Cookies en statistieken</h2>
  <p>Alleen als je op "Accepteren" klikt, meten we bezoeken met Google Analytics 4 (cookies _ga en _ga_*, maximaal 2 jaar). Zonder toestemming plaatsen we geen statistiekcookies. Je keuze bewaren we 1 jaar in je browser. Je kunt die altijd wijzigen via "Cookie-instellingen" onderaan de site. Advertentiecookies gebruiken we niet.</p>
  <p>Daarnaast tellen we anoniem hoe vaak een pagina bekeken wordt en welke links worden aangeklikt (pagina, link, moment, type apparaat, land en de site waar je vandaan kwam). Daarbij slaan we geen IP-adres, cookies of andere gegevens op die naar jou leiden.</p>
PRIVFORM  <h2>Als je ons mailt</h2>
  <p>Mail je naar partners@matchcheck.nl, dan gebruiken we je gegevens alleen om je vraag te beantwoorden en een eventuele samenwerking af te handelen. We delen ze niet met anderen.</p>
  <h2>Onze andere sites</h2>
  <p>Elke site van Matchcheck heeft een eigen privacyverklaring. Die vind je onderaan de betreffende site.</p>
  <h2>Contact</h2>
  <p>Vragen over privacy? Mail naar <a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a>. Matchcheck, KvK 42213411.</p>
</div></section>
""" + foot()
priv = priv.replace("PRIVFORM", PRIVFORM if CONTACT_LIVE else "")
write("/privacy/", priv)

# ---------- 404 ----------
nf = head("Pagina niet gevonden | Matchcheck", "Deze pagina bestaat niet (meer).", "/404.html", {"@context": "https://schema.org", "@graph": [ORG]}).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">') + """
<div class="page-hero"><div class="wrap narrow"><h1>Deze pagina bestaat niet</h1><p class="lead">Misschien is hij verhuisd. Kies hieronder waar je hulp bij zoekt.</p><a class="btn" href="/#themas">Naar onze sites →</a></div></div>
""" + foot()
with open(os.path.join(ROOT, "404.html"), "w") as f:
    f.write(nf)

# ---------- sitemap / robots ----------
urls = ["/", "/adverteren-en-samenwerken/", "/blog/"] + [b["pad"] for b in BLOGS] + ["/over-matchcheck/"] + (["/contact/"] if CONTACT_LIVE else []) + ["/privacy/"]
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
# robots.txt wordt met de hand bijgehouden (AI-crawlers, ronde 17-12); niet overschrijven.
print("klaar")

