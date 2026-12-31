#!/usr/bin/env python3
"""Bouwt de statische pagina's van matchcheck.nl (header/footer gedeeld). Draai: python3 scripts/bouw.py"""
import json, math, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://matchcheck.nl"
TODAY = datetime.date.today().isoformat()

LOGO = ('<svg viewBox="0 0 32 32" width="26" height="26" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#1d1d1f"/>'
        '<rect x="4" y="6" width="19" height="15" rx="4" fill="#ff6a2b" transform="rotate(-6 13 13)"/>'
        '<path d="M9 17l5 5 10-12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
VINK = '<svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="#23a04b"/><path d="m5.8 10.4 2.8 2.8 5.6-6" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TAG = f'<span class="tag">Official Partner {VINK}</span>'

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
FILTERS = [("alles", "Alles"), ("wonen", "Wonen"), ("ondernemen", "Ondernemen"), ("simracing", "Simracing")]
FILTER_VAN = {"maken": "ondernemen"}
# 3D-voorwerp per site (img/3d/<bestand>-450.webp en -900.webp). Bron: /mnt/project-files/matchcheck/apple-voorbeeld-bron/dingen.py.
# bestand, naam en zin onder het plateau, wens en zin in de lijst "Wat wil je regelen?"
DINGEN = {
 "WarmtepompenMatch": ("pomp", "Warmtepomp", "Hybride of volledig, met kosten en subsidie.", "Mijn cv-ketel vervangen", "Hybride of volledig, met kosten, ISDE-subsidie en offertes."),
 "ThuisaccuMatch": ("accu", "Thuisbatterij", "Reken uit of hij loont nu salderen stopt.", "Mijn zonnestroom opslaan", "Reken uit of een thuisbatterij loont nu salderen stopt."),
 "VerduurzaamMatch": ("huis", "Zuiniger huis", "Isolatie en zonnepanelen: wat levert het op?", "Mijn huis verduurzamen", "Isolatie en zonnepanelen: wat levert het op en wie doet het goed?"),
 "BoekhoudMatch": ("boek", "Boekhoudprogramma", "Voor zzp en mkb, op prijs en functies.", "Mijn boekhouding op orde", "Boekhoudprogramma’s op prijs, functies en bankkoppeling."),
 "ShopMatch": ("winkel", "Webshop", "Shopify, Wix, WooCommerce en meer naast elkaar.", "Online verkopen", "Shopify, Wix, WooCommerce en meer naast elkaar."),
 "KassaMatch": ("kassa", "Kassa en pin", "Voor winkel, horeca of salon.", "Klanten laten pinnen", "Kassasysteem en pinautomaat voor winkel, horeca of salon."),
 "AI Tool Match": ("ai", "AI-tools", "Vergeleken op prijs, functies en privacy.", "Slimmer werken met AI", "AI-tools voor je bedrijf op prijs, functies en privacy."),
 "SimracingMatch": ("stuur", "Simrace-set", "Sturen, pedalen en rigs. In het Engels.", "Thuis racen", "Sturen, pedalen en rigs naast elkaar. Engelstalig."),
 "ToolMatch": ("web", "Website of tool", "Door ons gemaakt. Eerst gratis een voorbeeld.", "Een website laten maken", "Geen vergelijker, maar de maker. Eerst gratis een voorbeeld."),
}
def ding(b, sizes="300px", lui=True, cls="", alt=""):
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="/img/3d/{b}-900.webp" srcset="/img/3d/{b}-450.webp 450w, /img/3d/{b}-900.webp 900w" sizes="{sizes}" width="900" height="900" alt="{alt}"{" loading=" + chr(34) + "lazy" + chr(34) if lui else ""} decoding="async">'

def beeld(naam, lui=True, cls=""):
    """3D-beeld bij een subpagina (img/3d/pagina/<naam>.webp en <naam>-k.webp, 28-12-2026); de maat komt uit het bestand zelf."""
    d = open(os.path.join(ROOT, "img/3d/pagina", naam + ".webp"), "rb").read(32)
    b, h = (1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")) if d[12:16] == b"VP8X" else (int.from_bytes(d[26:28], "little") & 16383, int.from_bytes(d[28:30], "little") & 16383)
    return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="/img/3d/pagina/{naam}.webp" srcset="/img/3d/pagina/{naam}-k.webp 480w, /img/3d/pagina/{naam}.webp {b}w" sizes="(max-width:600px) 84vw, 420px" width="{b}" height="{h}" alt=""{" loading=" + chr(34) + "lazy" + chr(34) if lui else ""} decoding="async">'

CONTACT_LIVE = True
NAV = [("/#sites", "Sites"), ("/over-matchcheck/#methode", "Zo vergelijken we"), ("/over-matchcheck/", "Over ons")] + ([("/contact/", "Contact")] if CONTACT_LIVE else [])

def head(title, desc, path, schema, ogtype="website"):
    menu = "".join(f'<a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == path else ""}>{t}</a>' for h, t in NAV)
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
<meta name="theme-color" content="#ffffff">
<meta name="google-site-verification" content="Ke1qGjMIo3IqeNnE6J3DkcpNM5awTZpAYpSrffReOcY">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});gtag('set','ads_data_redaction',true);</script>
<link rel="preload" href="/fonts/inter-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=19">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Naar de inhoud</a>
<header class="kop" data-pos="menu"><div class="wrap">
<a class="logo" href="/">{LOGO}Matchcheck</a>
<nav class="breed" aria-label="Hoofdmenu">{menu}</nav>
<a class="btn" href="/adverteren-en-samenwerken/"{' aria-current="page"' if path == "/adverteren-en-samenwerken/" else ""}>Adverteren</a>
<details class="menu"><summary aria-label="Menu"><i></i><i></i></summary><nav aria-label="Menu">{menu}<a href="/adverteren-en-samenwerken/">Adverteren</a></nav></details>
</div></header>
<main id="main">
"""

def foot():
    cols = "".join(f'<div><h3>{v[0]}</h3>' + "".join(f'<a href="{u}">{n}</a>' for n,u,_ in v[4]) + '</div>' for v in SITES.values())
    return f"""</main>
<footer data-pos="footer"><div class="wrap">
  <div class="cols">
    {cols}
    <div><h3>Matchcheck</h3><a href="/over-matchcheck/">Over Matchcheck</a><a href="/adverteren-en-samenwerken/">Adverteren en samenwerken</a><a href="/blog/">Blog</a>{'<a href="/contact/">Contact</a>' if CONTACT_LIVE else ''}<a href="/voorwaarden/">Voorwaarden voor adverteren</a><a href="/privacy/">Privacy</a><a href="#cookies" data-consent-open>Cookie-instellingen</a></div>
  </div>
  <div class="legal">© 2027 Matchcheck. Uit Nederland. KvK 42213411. Website: <a href="https://toolmatch.nl/">ToolMatch.nl</a></div>
</div></footer>
<section id="consent" class="consent" hidden aria-labelledby="consent-title">
  <p><strong id="consent-title">Cookies</strong> Mogen we bezoeken meten met Google Analytics? Zonder toestemming plaatsen we geen statistiekcookies. <a href="/privacy/#cookies">Privacy en cookies</a></p>
  <div class="consent-btns"><button type="button" data-c="no">Alleen essentieel</button><button type="button" data-c="yes">Accepteren</button></div>
</section>
<script>(function(){{var K="kt_bron",bron=null,op=null,intern=false;try{{if(/[?&]intern=1(?!\\d)/.test(location.search))localStorage.setItem("bm_intern","1");intern=localStorage.getItem("bm_intern")==="1"}}catch(e){{}}try{{op=sessionStorage.getItem(K)}}catch(e){{}}
try{{var u=new URLSearchParams(location.search).get("utm_source");if(u)bron="utm-"+u.toLowerCase().replace(/[^a-z0-9.-]/g,"").slice(0,30);else if(!document.referrer)bron=op?null:"direct";else{{var h=new URL(document.referrer).hostname.replace(/^www\\./,"");if(h!==location.hostname.replace(/^www\\./,"")){{bron=h.replace(/[^a-z0-9.-]/g,"").slice(0,40);if(/(^|\\.)google\\./.test(h))bron="google";else if(/(^|\\.)bing\\.com$/.test(h))bron="bing"}}}}}}catch(e){{}}
if(bron){{try{{sessionStorage.setItem(K,bron)}}catch(e){{}}}}else bron=op||"intern";
window.ktKlik=function(l,t,k){{if(intern||navigator.webdriver)return;try{{var w=innerWidth||1200,g=matchMedia("(pointer: coarse)").matches,d=w<768?"mobiel":(g&&w<1280?"tablet":"desktop");fetch("https://klikteller.matchteller.workers.dev/",{{method:"POST",keepalive:true,credentials:"omit",mode:"no-cors",headers:{{"Content-Type":"text/plain"}},body:JSON.stringify({{s:"mc",p:location.pathname,l:l,t:t,b:bron,d:d,k:k||""}})}}).catch(function(){{}})}}catch(e){{}}}};
try{{if(!intern&&!navigator.webdriver){{var bw=innerWidth||1200,bg=matchMedia("(pointer: coarse)").matches;fetch("https://klikteller.matchteller.workers.dev/bezoek",{{method:"POST",keepalive:true,credentials:"omit",mode:"no-cors",headers:{{"Content-Type":"text/plain"}},body:JSON.stringify({{s:"mc",p:location.pathname,b:bron,d:bw<768?"mobiel":(bg&&bw<1280?"tablet":"desktop")}})}}).catch(function(){{}})}}}}catch(e){{}}
document.addEventListener("click",function(e){{var a=e.target.closest("a[href]");if(!a)return;var pe=a.closest("[data-pos]"),pos=pe?pe.dataset.pos:"tekst";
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
<script>document.querySelectorAll(".menu nav a").forEach(function(a){{a.addEventListener("click",function(){{a.closest("details").open=false}})}})</script>
</body>
</html>
"""

ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": "Matchcheck", "url": BASE + "/", "email": "partners@matchcheck.nl",
       "address": {"@type": "PostalAddress", "addressCountry": "NL"},
       "founder": {"@type": "Person", "name": "Dave"},
       "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": "42213411"},
       "sameAs": [u for v in SITES.values() for _, u, _ in v[4]]}

def faq_html(items):
    return '<div class="lijst faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'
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
PARTNERS = [("dewarmte","DeWarmte"),("slimster","Slimster"),("homewizard","HomeWizard"),("anker","Anker SOLIX"),("moneybird","Moneybird"),("jortt","Jortt"),("netto","Netto"),("wix","Wix"),("mypos","myPOS"),("leadinfo","Leadinfo"),("simlab","Sim-Lab"),("pxn","PXN"),("apex","Apex Sim Racing"),("razer","Razer")]
# Alleen partners met een lopende afspraak én een label op de site zelf (gecontroleerd 27-12). e-Boekhouden (Awin stopt 1-1-2027) en JouwWeb (geen partner) weg.
PARTNER_SITE = {"dewarmte":"WarmtepompenMatch","slimster":"WarmtepompenMatch","leadinfo":"AI Tool Match","apex":"SimracingMatch","razer":"SimracingMatch","jortt":"BoekhoudMatch","moneybird":"BoekhoudMatch","netto":"BoekhoudMatch","wix":"ShopMatch","mypos":"KassaMatch","anker":"ThuisaccuMatch","pxn":"SimracingMatch","simlab":"SimracingMatch","homewizard":"ThuisaccuMatch"}
GESPONSORD = {"dewarmte"}
# Audit 6-12: partnerlogo's klikbaar, naar de pagina op onze eigen site waar die partner staat (geen affiliatelink).
PARTNER_URL = {"dewarmte":"https://warmtepompenmatch.nl/blog/dewarmte-warmtepomp-geluid/","slimster":"https://warmtepompenmatch.nl/offerte/","leadinfo":"https://aitoolmatch.nl/websitebezoekers-herkennen/","apex":"https://simracingmatch.com/","razer":"https://simracingmatch.com/","moneybird":"https://boekhoudmatch.nl/moneybird/","netto":"https://boekhoudmatch.nl/netto/","jortt":"https://boekhoudmatch.nl/jortt/","wix":"https://shopmatch.nl/platformen/wix/","mypos":"https://kassamatch.nl/aanbieders/mypos/","anker":"https://thuisaccumatch.nl/merken/anker-solix/","pxn":"https://simracingmatch.com/","simlab":"https://simracingmatch.com/blog/sim-lab-p1x-pro-vs-ultimate/","homewizard":"https://thuisaccumatch.nl/merken/homewizard/"}
# Vaste volgorde: per site bij elkaar (energie, ondernemen, simracing).
PARTNER_HTML = "".join(f'<li><a href="{PARTNER_URL[k]}"><i><img src="/partners/{k}.webp" width="64" height="64" alt="" loading="lazy"></i><b>{n}</b>{"<span class=" + chr(34) + "tag sp" + chr(34) + ">Gesponsord artikel</span>" if k in GESPONSORD else TAG}<small>{PARTNER_SITE[k]}</small></a></li>' for k, n in PARTNERS)
DAVE_FOTO = '<img class="portret" src="/img/dave-800.webp" srcset="/img/dave-480.webp 480w, /img/dave-800.webp 800w" sizes="(max-width:760px) 92vw, 440px" width="800" height="1000" loading="lazy" decoding="async" alt="Dave van Matchcheck">'
ALLS = [(sn, u, FILTER_VAN.get(k, k)) + DINGEN[sn] for k, v in SITES.items() for sn, u, d in v[4]]
def knoppen(opties, aan=0):
    return "".join(f'<button type="button" aria-pressed="{"true" if i == aan else "false"}">{t}</button>' for i, t in enumerate(opties))
def plateau():
    # Voorwerpen aan de achterkant laden pas na de rest van de pagina (js/home.js zet src uit data-src).
    uit = ""
    for i, (sn, u, g, b, kort, zin, wens, tekst) in enumerate(ALLS):
        img = ding(b, "(min-width:1340px) 520px, max(300px, 39vw)", lui=False)
        if i == 0: img = img.replace(' decoding="async"', ' fetchpriority="high"')
        elif min(i, len(ALLS) - i) > 2: img = img.replace(' src=', ' data-src=').replace(' srcset=', ' data-srcset=')
        uit += f'<button type="button" data-naam="{sn}" data-url="{u}" data-kort="{kort}" data-zin="{zin}" aria-label="{kort}, {sn}">{img}</button>'
    return uit
WENSEN = "".join(f'<li data-g="{g}"><a href="{u}">{ding(b, "116px")}<div><strong>{wens}</strong><span><b>{sn}</b>{tekst}</span></div></a></li>' for sn, u, g, b, kort, zin, wens, tekst in ALLS)
# Voorbeeld met vier merken: het overzicht zet een betalend merk bovenaan, de keuzehulp volgt alleen de antwoorden.
PAST = [("B", 5), ("A", 4), ("D", 3), ("C", 1)]
def merkrij(m, extra=""):
    return f'<li data-m="{m}"{" class=" + chr(34) + "p" + chr(34) if m == "C" else ""}><i>{m}</i>Merk {m}{TAG if m == "C" else "<span></span>"}{extra}</li>'
PROEF1 = "".join(merkrij(m) for m in "CABD")
PROEF2 = "".join(merkrij(m, f"<small>{n} van 5 past</small>") for m, n in PAST)
STAFFEL = 695  # Official Partner op 3 sites per jaar (keuze Dave 27-12). Kaart, formulierkeuze, home en FAQ gaan mee; None = niet tonen.
VB_PARTNER = '<a href="https://shopmatch.nl/platformen/"><img src="/img/voorbeeld-official-partner.webp" width="1200" height="1021" loading="lazy" decoding="async" alt="Wix met het label Official Partner in het platformoverzicht van ShopMatch"></a>'
VB_ARTIKEL = '<a href="https://warmtepompenmatch.nl/blog/dewarmte-warmtepomp-geluid/"><img src="/img/voorbeeld-gesponsord-artikel.webp" width="1200" height="886" loading="lazy" decoding="async" alt="Gesponsord artikel over het geluid van de warmtepomp van DeWarmte op WarmtepompenMatch"></a>'
PLEKKEN = [("1 site", 295, "Official Partner op 1 site", "Per jaar, exclusief btw. Je staat bovenaan in de productoverzichten, met je logo op de knop.", "partner", 0)] + (
          [("3 sites", STAFFEL, "Official Partner op 3 sites", f"Per jaar, exclusief btw. Je kiest zelf welke drie en houdt € {3 * 295 - STAFFEL} over ten opzichte van losse plekken.", "drie", 0)] if STAFFEL else []) + [
          ("Artikel", 295, "Een artikel over jouw product", "Voor 12 maanden, exclusief btw. Wij redigeren je tekst en zetten er een link naar je productpagina in.", "artikel", 1)]
PLEKPANELEN = "".join(f'<div class="plek{"" if i == 0 else " uit"}" data-beeld="{bl}" data-pakket="{pk}"><p class="bedrag" data-n="{pr}">€&nbsp;{pr}</p><h3>{kop}</h3><p>{tk}</p></div>' for i, (_, pr, kop, tk, pk, bl) in enumerate(PLEKKEN))
home_schema = {"@context": "https://schema.org", "@graph": [ORG,
   {"@type": "WebSite", "name": "Matchcheck", "url": BASE + "/", "inLanguage": "nl-NL", "publisher": {"@id": BASE + "/#org"}},
   faq_schema(HOME_FAQ)]}
_s = ALLS[0]
home = head("Matchcheck | Vergelijk en kies wat bij je past", "Matchcheck helpt je de juiste keuze maken: van warmtepomp en thuisbatterij tot boekhoudprogramma, kassasysteem en AI-tool. Acht gratis vergelijkingssites onder één dak.", "/", home_schema) + f"""
<section class="hero mid" data-pos="plateau"><div class="wrap">
<h1>Kies wat bij je past.</h1>
<p class="intro">Acht vergelijkingssites die je eerlijk helpen kiezen. Gratis.</p>
</div>
<div class="plateau" id="plateau">{plateau()}</div>
<div class="bij wrap">
<button type="button" class="rond" id="terug" aria-label="Vorige"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m10 3-5 5 5 5"/></svg></button>
<div id="bij"><div><strong>{_s[4]}</strong><p>{_s[5]}</p><a class="btn" href="{_s[1]}">Naar {_s[0]}</a></div></div>
<button type="button" class="rond" id="verder" aria-label="Volgende"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg></button>
</div></section>

<section class="vlak" id="sites" data-pos="siteslijst"><div class="wrap">
<div class="mid"><h2>Wat wil je regelen?</h2>
<div class="schakel" id="filter" role="group" aria-label="Toon sites over">{knoppen([t for _, t in FILTERS])}</div></div>
<ul class="wensen" id="wensen">{WENSEN}</ul>
</div></section>

<section class="nacht" id="eerlijk"><div class="wrap">
<div class="mid"><h2>Betalen koopt geen uitslag.</h2>
<p class="intro">Kies welk merk ons betaalt en kijk wat er verschuift.</p>
<div class="schakel" id="wie" role="group" aria-label="Welk merk betaalt?">{knoppen([f'<span class="lang">Merk </span>{m}' for m in "ABCD"] + ["Niemand"], 2)}</div></div>
<div class="proef">
<div><h3>In een overzicht</h3><p>Partners staan bovenaan, met een label.</p><ol id="lijst1">{PROEF1}</ol></div>
<div><h3>In je keuzehulp</h3><p>Alleen je antwoorden tellen.</p><ol id="lijst2">{PROEF2}</ol></div>
</div>
<p class="gevolg mid" id="gevolg" role="status">Merk C krijgt een label en staat bovenaan in het overzicht. In je keuzehulp blijft het op de laatste plek.</p>
<p class="mid"><a class="meer" href="/over-matchcheck/#verdienen">Zo verdienen we ons geld</a></p>
</div></section>

<section id="hoe" data-pos="stappen"><div class="wrap">
<div class="mid"><h2>Van vraag naar keuze.</h2><p class="intro">Probeer het meteen, bijvoorbeeld voor een warmtepomp.</p></div>
<div class="drie">
<div><h3>Jouw situatie eerst.</h3><p>Een paar korte vragen over je huis, je bedrijf of je budget.</p>
<div class="onder"><strong>In wat voor huis woon je?</strong><a class="optie" href="https://warmtepompenmatch.nl/warmtepomp-keuzehulp/?woning=tussen">Tussenwoning</a><a class="optie" href="https://warmtepompenmatch.nl/warmtepomp-keuzehulp/?woning=hoek">Hoekwoning</a><a class="optie" href="https://warmtepompenmatch.nl/warmtepomp-keuzehulp/?woning=vrijstaand">Vrijstaand</a></div></div>
<div><h3>Feiten op een rij.</h3><p>Prijzen, subsidies en functies naast elkaar. We houden ze actueel.</p>
<div class="onder"><a class="feit" href="https://warmtepompenmatch.nl/hybride-warmtepomp-kosten/"><span>Hybride</span><b>€&nbsp;6.200</b><small>gemiddeld, €&nbsp;4.075 na subsidie</small></a><a class="feit" href="https://warmtepompenmatch.nl/warmtepomp-kosten/"><span>All-electric</span><b>€&nbsp;12.000</b><small>gemiddeld, €&nbsp;8.975 na subsidie</small></a></div></div>
<div class="stap3"><h3>De volgende stap.</h3><p>Naar de juiste productpagina, of gratis offertes van een vakman in de buurt.</p>
{ding("pomp", "380px")}<a class="btn" href="https://warmtepompenmatch.nl/offerte/">Ontvang offerte</a></div>
</div>
</div></section>

<section class="vlak maken mid" id="maken" data-pos="toolmatch"><div class="wrap">
<h2>Of laat het maken.</h2>
<p class="intro">ToolMatch bouwt je website of een tool op maat. Je ziet eerst gratis een voorbeeld.</p>
<div class="acties"><a class="btn" href="https://toolmatch.nl/">Bekijk ToolMatch</a><span>Website vanaf €&nbsp;49 per maand</span></div>
</div><img src="/img/3d/web-1600.webp" srcset="/img/3d/web-1600.webp 1600w" sizes="min(1180px, 128vw)" width="1600" height="1100" alt="Laptop met een nieuwe website voor een winkel" loading="lazy" decoding="async"></section>

<section id="partners" data-pos="partners"><div class="wrap">
<div class="mid"><h2>Merken die met ons matchen.</h2>
<p class="intro">Ze betalen ons een vergoeding. Op onze sites herken je ze aan hetzelfde label.</p></div>
<ul class="merken" tabindex="0" aria-label="Partners">{PARTNER_HTML}</ul>
<p class="mid grijs">We vergelijken ook merken die niets betalen.</p>
</div></section>

<section class="vlak" id="adverteren" data-pos="adverteren"><div class="wrap advert">
<div><h2>Sta waar mensen kiezen.</h2>
<p class="intro">Kom in beeld bij wie nu een warmtepomp, boekhoudprogramma of simrig zoekt.</p>
<div class="schakel" id="plek" role="group" aria-label="Soort advertentie">{knoppen([p[0] for p in PLEKKEN])}</div>
<div class="plekken" id="plekken">{PLEKPANELEN}</div>
<div class="acties"><a class="btn" id="plekknop" href="/adverteren-en-samenwerken/?pakket=partner#bestellen">Vraag deze plek aan</a><a class="meer" href="/adverteren-en-samenwerken/">Bekijk alles over adverteren</a></div></div>
<div class="beeld" id="beeld"><div>{VB_PARTNER}</div><div class="uit">{VB_ARTIKEL}</div></div>
</div></section>

<section id="dave"><div class="wrap dave">{DAVE_FOTO}
<div><h2>Hoi, ik ben Dave.</h2>
<p>Matchcheck is mijn bedrijf. Ik maak en onderhoud alle sites die je hier ziet, en ik ben ook degene die jouw vragen beantwoordt.</p>
<p>Ik hou van kort en duidelijk. Een vergelijking moet je in een paar minuten verder helpen, ook op je telefoon.</p>
<div class="acties"><a class="btn" href="/over-matchcheck/">Lees hoe ik werk</a>{'<a class="meer" href="/contact/">Stel me een vraag</a>' if CONTACT_LIVE else ""}</div></div>
</div></section>

<section class="vlak"><div class="wrap lees"><h2>Goed om te weten.</h2>{faq_html(HOME_FAQ)}</div></section>
<script src="/js/home.js?v=1" defer></script>
""" + foot()
write("/", home)

# ---------- voorwaarden voor adverteren ----------
# Tekst wijzigen = VW_VERSIE en VW_DATUM ophogen, bouwen, python3 scripts/voorwaarden_pdf.py draaien. De versie gaat mee met elke bestelling (veld taak).
# Prijzen staan bewust niet in de voorwaarden: die staan op /adverteren-en-samenwerken/. Geen adres en btw-nummer op de site (keuze Dave); die staan op de factuur.
VW_VERSIE, VW_DATUM = 1, "28 december 2026"
VW_PDF = "voorwaarden-adverteren-matchcheck.pdf"
VOORWAARDEN = '''
  <h2>1. Voor wie dit geldt</h2>
  <p>Deze voorwaarden gelden als je bedrijf of organisatie een plek koopt op een site van Matchcheck: een gesponsord artikel (advertorial) of een plek als Official Partner. Wij zijn Matchcheck, KvK 42213411. Je bereikt ons via <a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a>. Ons adres en btw-nummer staan op je factuur.</p>
  <p>Spreken we per mail iets anders af, dan gaat die afspraak voor. Je eigen inkoopvoorwaarden gelden niet.</p>
  <h2>2. Bestellen</h2>
  <p>Je bestelt via het formulier op onze site of per mail. De overeenkomst is gesloten zodra wij je bestelling bevestigen of je de factuur sturen. We mogen een bestelling weigeren, bijvoorbeeld als je product niet op de site past.</p>
  <p>Je kunt vooraf de bezoekerscijfers van een site opvragen. Dat is gratis en verplicht je tot niets.</p>
  <h2>3. Prijs en betaling</h2>
  <p>De prijs is die op onze site op het moment dat je bestelt, exclusief btw. Je betaalt de factuur vooraf, binnen 14 dagen. We beginnen als je betaling binnen is. Betaal je niet op tijd, dan mogen we je bestelling na een herinnering laten vervallen. Je bent dan niets verschuldigd.</p>
  <p>Een EU-bedrijf buiten Nederland met een geldig btw-nummer krijgt een factuur met btw verlegd.</p>
  <h2>4. Gesponsord artikel</h2>
  <ul>
    <li>Je krijgt één artikel over je product op de site die je kiest, met één link naar je productpagina.</li>
    <li>Je levert de tekst of de informatie aan. Wij redigeren die. Het artikel gaat pas live als jij het hebt goedgekeurd.</li>
    <li>Het staat binnen 5 werkdagen online nadat je hebt betaald en de tekst hebt goedgekeurd.</li>
    <li>Het blijft 12 maanden online. Daarna mogen we het artikel of de link weghalen. Verlengen kan in overleg.</li>
    <li>Bij het artikel staat het label gesponsord. De link krijgt de code rel="sponsored", zoals Google dat vraagt.</li>
  </ul>
  <h2>5. Official Partner</h2>
  <ul>
    <li>Je staat 12 maanden bovenaan in de productoverzichten van de site of sites die je kiest, met het label Official Partner, je logo op de knop en een link naar je productpagina.</li>
    <li>De 12 maanden beginnen op de dag dat je plek online staat.</li>
    <li>De plek is niet exclusief. Staan er meer Official Partners op een site, dan bepalen wij de volgorde.</li>
    <li>Na 12 maanden stopt je plek vanzelf. We vragen je vóór het einde of je wilt verlengen.</li>
  </ul>
  <h2>6. Wat niet te koop is</h2>
  <p>De uitslag van een keuzehulp hangt alleen af van de antwoorden van de bezoeker. Ook de feiten in onze vergelijkingen blijven eerlijk, over jouw product en over dat van anderen. Een plek kopen verandert daar niets aan. Labels als gesponsord en Official Partner halen we niet weg.</p>
  <h2>7. Jouw materiaal</h2>
  <p>Je zorgt dat je teksten, cijfers, logo's en foto's kloppen, niet misleiden en dat je ze mag gebruiken. Wij mogen ze gebruiken voor je plek op onze sites. Spreekt iemand anders ons aan omdat jouw materiaal niet klopt of niet van jou is, dan betaal jij de schade en de kosten die daaruit volgen.</p>
  <p>De tekst die wij schrijven, blijft van ons. Je mag ernaar linken en er een stuk uit citeren. Wil je de hele tekst zelf plaatsen, vraag het dan eerst: dubbele teksten doen het slecht in Google.</p>
  <h2>8. Aanpassen en weghalen</h2>
  <p>Verandert je prijs, product of link, geef het door. We passen het binnen 5 werkdagen aan. We mogen een plek aanpassen of weghalen als de inhoud niet klopt, misleidt of in strijd is met de wet of de regels voor reclame. We laten je dat dan weten.</p>
  <p>Halen we je plek eerder weg en ligt dat niet aan jou, dan krijg je je geld terug voor de maanden die overblijven. Is je plek door ons langer dan een week offline, dan plakken we die tijd er aan het eind aan.</p>
  <h2>9. Resultaat</h2>
  <p>We doen ons best om je plek zichtbaar te maken, maar we beloven geen aantal bezoekers, klikken, aanvragen of verkopen en ook geen positie in Google. De cijfers die we geven, komen uit Google Search Console en onze eigen kliktelling. Ze gaan over het verleden.</p>
  <h2>10. Als er iets misgaat</h2>
  <p>Zit er een fout in je plek, meld het en we herstellen hem kosteloos. Lijd je schade door een fout van ons, dan betalen we hoogstens het bedrag dat je voor die plek hebt betaald. Gemiste omzet of winst vergoeden we niet. Deze grenzen gelden niet bij opzet of bewuste roekeloosheid van onze kant.</p>
  <p>Komt een van ons een belangrijke afspraak niet na, dan geeft de ander eerst 14 dagen om het alsnog goed te doen. Gebeurt dat niet, dan mag de ander stoppen met de overeenkomst.</p>
  <h2>11. Offerteaanvragen en affiliate</h2>
  <p>Wil je aanvragen ontvangen of betalen per verkoop, dan maken we daarover aparte afspraken.</p>
  <h2>12. Privacy en geheimhouding</h2>
  <p>We gebruiken je contactgegevens om je bestelling af te handelen. Meer staat in onze <a href="/privacy/">privacyverklaring</a>. Wat we met jou afspreken, delen we niet met andere adverteerders.</p>
  <h2>13. Nieuwe versie en recht</h2>
  <p>Voor jouw plek geldt de versie van het moment waarop je bestelde. Op de overeenkomst is Nederlands recht van toepassing. Komen we er samen niet uit, dan beslist de Nederlandse rechter.</p>
'''
vw = head("Voorwaarden voor adverteren | Matchcheck", "De afspraken als je een gesponsord artikel of een plek als Official Partner koopt op een site van Matchcheck: betaling, looptijd, label en fouten.", "/voorwaarden/", {"@context": "https://schema.org", "@graph": [ORG]}) + f"""
<div class="paginakop smalkop"><div class="wrap narrow"><h1>Voorwaarden voor adverteren.</h1><p class="intro">Dit spreken we af als je een gesponsord artikel plaatst of Official Partner wordt.</p></div>{beeld("offerte", False, "kopb")}</div>
<section class="kort"><div class="wrap narrow prose" id="voorwaarden">
  <p>Versie {VW_VERSIE}, {VW_DATUM}. <a href="/voorwaarden/{VW_PDF}">Downloaden als pdf</a></p>
{VOORWAARDEN}</div></section>
""" + foot()
write("/voorwaarden/", vw)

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
 ("Wordt Official Partner automatisch verlengd?", "Nee. Na 12 maanden stopt je plek vanzelf. We vragen je vóór het einde of je wilt verlengen. Alle afspraken staan in onze voorwaarden voor adverteren."),
 ("Wordt een gesponsord artikel als advertentie aangeduid?", "Ja. Een gesponsord artikel is herkenbaar als samenwerking. Dat is eerlijk naar lezers en het houdt het vertrouwen hoog, en daar profiteer jij als adverteerder ook van."),
 ("Kan ik betalen voor een hogere score?", "Nee. Official Partners staan bovenaan in productoverzichten met een herkenbaar label, maar de uitslag van een keuzehulp blijft altijd eerlijk en hangt alleen af van de antwoorden van de bezoeker."),
 ("Werken jullie via affiliatenetwerken?", "Ja, we zijn aangesloten bij onder meer Daisycon, Awin, TradeTracker en Impact. Heb je daar al een programma, dan kunnen we snel starten."),
 ("Hoe snel staat een samenwerking live?", "Een gesponsord artikel staat meestal binnen een week online. Een partnerplaatsing of affiliatelink vaak binnen een paar dagen na goedkeuring."),
]
# STAFFEL staat bij de home hierboven.
STAFFEL_KAART = f'''<div class="card pk"><h3>Official Partner op 3 sites</h3><p class="pr"><strong>€&nbsp;{STAFFEL}</strong> per jaar</p><ul><li>Alles van Official Partner, op drie sites naar keuze</li><li>€ {3 * 295 - STAFFEL} voordeel ten opzichte van drie losse plekken</li><li>Handig als je product op meer sites past, zoals WarmtepompenMatch en VerduurzaamMatch</li></ul><a class="btn" href="#bestellen" data-pakket="drie">Kies 3 sites</a></div>''' if STAFFEL else ""
STAFFEL_OPTIE = f'<option data-p="drie" value="Bestelling: Official Partner op 3 sites (€ {STAFFEL} per jaar)">Official Partner op 3 sites (€ {STAFFEL})</option>' if STAFFEL else ""
if STAFFEL: ADV_FAQ.insert(3, ("Krijg ik korting op meerdere sites?", f"Ja. Official Partner op drie sites kost samen € {STAFFEL} per jaar, in plaats van € {3 * 295}. Je kiest zelf welke drie."))
SITE_OPTIES = "".join(f"<option>{sn}</option>" for k, v in SITES.items() if k != "maken" for sn, _, _ in v[4]) + "<option>Goodfellas Simracing</option>"
adv_schema = {"@context": "https://schema.org", "@graph": [ORG,
   {"@type": "Service", "name": "Adverteren en samenwerken op de Matchcheck-sites", "provider": {"@id": BASE + "/#org"}, "areaServed": "NL",
    "serviceType": "Online adverteren, gesponsorde artikelen en leadgeneratie"}, faq_schema(ADV_FAQ)]}
adv = head("Advertorial plaatsen en adverteren | Matchcheck", "Advertorial plaatsen op negen sites: € 295 per gesponsord artikel, 12 maanden online. Of word Official Partner. Bereik kopers die al kiezen.", "/adverteren-en-samenwerken/", adv_schema) + f"""
<div class="paginakop"><div class="wrap">
  <h1>Advertorial plaatsen en adverteren.</h1>
  <p class="intro">Kom in beeld bij mensen die nu een warmtepomp, thuisbatterij, boekhoudprogramma of simrig kiezen. Met een advertorial of als Official Partner, op negen sites met één aanspreekpunt.</p>
  <div class="acties"><a class="btn" href="#prijzen">Bekijk de prijzen</a><a class="meer" href="#voorbeelden">Bekijk voorbeelden</a></div>
</div><div class="stoet" aria-hidden="true">{"".join(ding(b, "(min-width:900px) 380px, 44vw", lui=False) for b in ("huis", "boek", "pomp", "kassa", "stuur"))}</div></div>
<section class="vlak" id="prijzen"><div class="wrap">
  <div class="mid"><h2>Vaste prijzen.</h2><p class="intro">Een plek op één site kost altijd € 295 voor 12 maanden. Je kiest zelf: een artikel over je product, of bovenaan in de overzichten als Official Partner.</p></div>
  <div class="kaarten">
    <div class="card pk"><h3>Advertorial (gesponsord artikel)</h3><p class="pr"><strong>€&nbsp;295</strong> voor 12 maanden</p><ul><li>Een artikel over jouw product op de site die past</li><li>Wij redigeren je tekst in goed Nederlands</li><li>Met 1 link naar je productpagina en het label gesponsord</li><li>Je betaalt één keer</li></ul><a class="btn" href="#bestellen" data-pakket="artikel">Kies advertorial</a></div>
    <div class="card pk"><h3>Official Partner</h3><p class="pr"><strong>€&nbsp;295</strong> per jaar</p><ul><li>Bovenaan in de productoverzichten van één site</li><li>Met het label Official Partner</li><li>Je logo op de knop en een directe link naar je productpagina</li><li>De uitslag van de keuzehulp blijft eerlijk</li></ul><a class="btn" href="#bestellen" data-pakket="partner">Kies Official Partner</a></div>
    {STAFFEL_KAART}
  </div>
  <p class="mid grijs">Bedragen zijn exclusief btw. <a href="/voorwaarden/">Voorwaarden voor adverteren</a></p>
</div></section>
<section><div class="wrap rijen">
  <div class="lees"><h2>Waarom adverteren op een vergelijkingssite?</h2><div class="prose">
  <p>Wie een vergelijkingssite bezoekt, heeft al besloten dat er iets moet gebeuren. De cv-ketel is aan vervanging toe, de salderingsregeling stopt of de oude boekhouding kost te veel tijd. Die bezoeker zoekt nog maar één ding: welke oplossing past.</p>
  <p>Daarom werkt adverteren op onze sites anders dan een banner op een nieuwssite. Je bereikt een kleine maar zeer gerichte groep, die klaar is om een offerte aan te vragen of te kopen.</p></div></div>
  <div class="lees"><h2>Voor wie is het geschikt?</h2><div class="prose"><ul>
    <li><strong>Fabrikanten en merken</strong> van warmtepompen, thuisbatterijen, zonnepanelen en isolatiemateriaal.</li>
    <li><strong>Installateurs en vakbedrijven</strong> die meer aanvragen uit hun regio willen.</li>
    <li><strong>Energieleveranciers</strong> met dynamische of groene contracten.</li>
    <li><strong>Softwareleveranciers</strong> van boekhoud-, kassa-, webshop- en AI-software voor ondernemers.</li>
    <li><strong>Simracingmerken en webshops</strong> die Nederlandse en Europese simracers willen bereiken.</li>
  </ul></div></div>
</div></section>
<section class="vlak" id="voorbeelden"><div class="wrap">
  <div class="mid"><h2>Zo ziet het eruit.</h2><p class="intro">Twee voorbeelden die nu op onze sites staan.</p></div>
  <div class="vb">
    <figure><div class="beeld">{VB_PARTNER}</div><figcaption><h3>Official Partner</h3>Wix in het overzicht van ShopMatch: label naast de naam en een knop met logo.</figcaption></figure>
    <figure><div class="beeld">{VB_ARTIKEL}</div><figcaption><h3>Gesponsord artikel</h3>DeWarmte op WarmtepompenMatch: het artikel beantwoordt één vraag, met het label onder de titel.</figcaption></figure>
  </div>
</div></section>
<section class="nacht mid" id="cijfers"><div class="wrap"><h2>Al onze sites bij elkaar.</h2>
  <div class="tel"><p><strong>{CIJFERS["bezoeken"]}+</strong> bezoeken uit Google</p><p><strong>{CIJFERS["getoond"]}+</strong> keer getoond in Google</p></div>
  <p class="smal">Geteld van {CIJFERS["van"]} t/m {CIJFERS["tot"]} op onze acht vergelijkingssites en <a href="https://www.goodfellassimracing.nl/">Goodfellas Simracing</a> samen. Goodfellas Simracing en WarmtepompenMatch krijgen het meeste bezoek. De cijfers van de site die jij kiest, krijg je vóór je betaalt.</p>
  <div class="acties"><a class="btn licht" href="#bestellen" data-pakket="cijfers">Cijfers per site aanvragen</a></div></div></section>
<section><div class="wrap">
  <div class="mid"><h2>Vier manieren om samen te werken.</h2><p class="intro">Kies wat bij je doel past, of combineer ze.</p></div>
  <div class="tegels">
    <div>{beeld("blog", True, "tegelb")}<h3>Gesponsord artikel</h3><p>Een inhoudelijk artikel over jouw product of dienst op de site die past, een jaar lang online en vindbaar in Google.</p></div>
    <div>{beeld("vergelijken", True, "tegelb")}<h3>Official Partner</h3><p>Je staat bovenaan in de productoverzichten met een directe link naar de juiste productpagina. Zo kom je in beeld bij bezoekers die al aan het vergelijken zijn.</p></div>
    <div>{beeld("offerte", True, "tegelb")}<h3>Offerteaanvragen</h3><p>Installateurs en vakbedrijven ontvangen aanvragen van huiseigenaren uit hun regio, voor warmtepompen, isolatie, zonnepanelen en thuisbatterijen.</p></div>
    <div>{beeld("rekenen", True, "tegelb")}<h3>Affiliate</h3><p>Je betaalt per verkoop of aanvraag via je eigen affiliateprogramma. We werken met Daisycon, Awin, TradeTracker, Impact en directe programma's.</p></div>
  </div>
</div></section>
<section class="vlak"><div class="wrap rijen">
  <div class="lees"><h2>Wat is een advertorial?</h2><div class="prose"><p>Een advertorial is een betaald artikel in de vorm van een redactioneel stuk, duidelijk herkenbaar als reclame. Lezers krijgen nuttige informatie over je product, en jij een vindbaar artikel met een link naar je productpagina. Lees meer in <a href="/blog/wat-is-een-advertorial/">wat is een advertorial: betekenis, voorbeeld en kosten</a>.</p></div></div>
  <div class="lees"><h2>Hoe gaat het in zijn werk?</h2><div class="prose"><ol>
    <li>Je bestelt via het formulier hieronder, of mailt naar partners@matchcheck.nl als je iets op maat wilt.</li>
    <li>Je krijgt uiterlijk de volgende werkdag een factuur met betaallink.</li>
    <li>Wij maken de plaatsing of redigeren je artikel. Jij keurt het goed voordat het live gaat.</li>
    <li>Na tekst en betaling staat het binnen 5 werkdagen online.</li>
  </ol></div></div>
  <div class="lees"><h2>Veelgestelde vragen</h2>{faq_html(ADV_FAQ)}</div>
</div></section>
<section id="bestellen"><div class="wrap narrow">
  <div class="mid"><h2>Bestellen of cijfers aanvragen.</h2><p class="intro">Vul in wat je zoekt. Uiterlijk de volgende werkdag heb je antwoord.</p></div>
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
    <div class="f chk"><input id="p-ok" type="checkbox" required><label for="p-ok">Akkoord met de <span id="p-vw"><a href="/voorwaarden/" target="_blank" rel="noopener">voorwaarden voor adverteren</a> en de </span><a href="/privacy/" target="_blank" rel="noopener">privacyverklaring</a></label></div>
    <button class="btn" type="submit">Bestel en ontvang factuur</button>
    <p class="msg" id="pmsg" role="status"></p>
  </form>
</div></section>
<script>
(function(){{var f=document.getElementById('pform'),m=document.getElementById('pmsg'),k=document.getElementById('p-pakket'),b=f.querySelector('button');
function cijfers(){{return k.options[k.selectedIndex].dataset.p==='cijfers'}}
function knop(){{b.textContent=cijfers()?'Vraag de cijfers aan':'Bestel en ontvang factuur';document.getElementById('p-vw').hidden=cijfers();if(k.options[k.selectedIndex].dataset.p==='drie')f.elements.site.value='Meerdere sites'}}
k.addEventListener('change',knop);try{{var v=k.querySelector('[data-p="'+(new URLSearchParams(location.search).get('pakket')||'').replace(/[^a-z]/g,'')+'"]');if(v)v.selected=true}}catch(e){{}}knop();
document.querySelectorAll('a[data-pakket]').forEach(function(a){{a.addEventListener('click',function(){{var o=k.querySelector('[data-p="'+a.dataset.pakket+'"]');if(o){{o.selected=true;knop()}}}})}});
f.addEventListener('submit',function(e){{e.preventDefault();
if(!f.checkValidity()){{m.className='msg err';m.textContent='Vul naam, e-mail, bedrijf en product in en zet het vinkje voor akkoord.';return}}
var d=Object.fromEntries(new FormData(f)),c=cijfers();d.taak='Site: '+d.site+'. '+d.taak+(c?'':' [Akkoord met voorwaarden versie {VW_VERSIE}]');delete d.site;b.disabled=true;m.className='msg';m.textContent='Versturen…';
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
<div class="paginakop"><div class="wrap">
  <h1>Over Matchcheck.</h1>
  <p class="intro">Wij maken lastige keuzes simpel. Met eerlijke vergelijkingen, actuele cijfers en keuzehulpen die rekening houden met jouw situatie.</p>
  <div class="acties"><a class="btn" href="/#sites">Bekijk onze sites</a><a class="meer" href="#methode">Zo vergelijken we</a></div>
</div></div>
<section class="kort" id="dave"><div class="wrap dave">{DAVE_FOTO}<div>
  <h2>Hoi, ik ben Dave.</h2>
  <p>Matchcheck is mijn bedrijf. Ik maak en onderhoud alle sites die je hier ziet, van warmtepompen tot simracen. Stuur je een bericht, dan krijg je antwoord van mij.</p>
  <p>Ik hou van kort en duidelijk. Een vergelijking moet je in een paar minuten verder helpen, ook op je telefoon. Vermeldt een aanbieder iets niet, dan zet ik dat er gewoon bij.</p>
  <p>En ik ben eerlijk over geld. Een partner die betaalt, krijgt een label. Een betere uitslag krijgt hij nooit.</p>
  <p>In mijn vrije tijd zit ik graag in de racesimulator. Daar heb ik dus ook een site over.</p>
</div></div></section>
<section class="vlak"><div class="wrap rijen">
  <div class="lees"><h2>Wat is Matchcheck?</h2><div class="prose">
  <p>Matchcheck is een Nederlands bedrijf. We bouwen en onderhouden acht vergelijkingssites: van een warmtepomp of thuisbatterij tot een boekhoudprogramma, kassasysteem of simracingrig. Daarnaast maken we met ToolMatch websites en tools op maat voor bedrijven.</p>
  </div></div>
  <div class="lees"><h2>Waarom we dit doen</h2><div class="prose">
  <p>Wie een warmtepomp, een kassasysteem of een boekhoudpakket zoekt, verdrinkt in aanbiedingen, kortingen en verkooppraatjes. Wij zetten de feiten op een rij: wat kost het, wat levert het op, welke subsidie krijg je en wat past bij jouw huis of bedrijf. Zo kies je met vertrouwen.</p>
  </div></div>
  <div class="lees" id="methode"><h2>Hoe we vergelijken{beeld("vergelijken", True, "leesb")}</h2><div class="prose">
  <ul>
    <li><strong>Prijzen komen van de bron.</strong> We halen prijzen en functies van de site van de aanbieder zelf en subsidies van de overheid, zoals RVO. Noemt een aanbieder iets niet, dan staat er "niet vermeld".</li>
    <li><strong>De keuzehulp volgt vaste regels.</strong> Je antwoorden leggen we naast de gegevens van elk product. Eerst telt wat bij jouw situatie past. Welke merken ons betalen, speelt daarin geen rol.</li>
    <li><strong>We houden het bij.</strong> Elke week controleren we alle sites op fouten en kapotte links. Verandert er een prijs, subsidie of regel, dan passen we de pagina aan. De laatste controle van alle prijzen was in december 2026.</li>
  </ul>
  <p>We vergelijken op papier en testen producten niet zelf. Daarom vind je bij ons geen sterren of verzonnen reviews. Zie je een fout? <a href="/contact/">Laat het weten</a>, dan zetten we het recht.</p>
  </div></div>
  <div class="lees" id="verdienen"><h2>Hoe we geld verdienen{beeld("rekenen", True, "leesb")}</h2><div class="prose">
  <p>Onze sites zijn gratis. We verdienen een vergoeding als je via een link iets koopt of een offerte aanvraagt, en via gesponsorde artikelen. Daar betaal jij niets extra voor.</p>
  <p>Een vergoeding koopt nooit een betere uitslag. Partners die betalen staan herkenbaar met het label Official Partner in de overzichten, maar de uitkomst van een keuzehulp hangt alleen af van jouw antwoorden.</p>
  </div></div>
  <div class="lees"><h2>Bedrijfsgegevens</h2><div class="prose">
  <dl class="facts">
    <dt>Bedrijf</dt><dd>Matchcheck</dd>
    <dt>Vestiging</dt><dd>Nederland</dd>
    <dt>KvK</dt><dd>42213411</dd>
    <dt>Samenwerken</dt><dd><a href="mailto:partners@matchcheck.nl">partners@matchcheck.nl</a></dd>
  </dl>
  CONTACTZIN
  </div></div>
  <div class="lees"><h2>Veelgestelde vragen</h2>{faq_html(OVER_FAQ)}</div>
</div></section>
<section class="mid" data-pos="cta"><div class="wrap">{beeld("offerte", True, "slotb")}<h2>Samenwerken met Matchcheck?</h2><p class="intro">Een gesponsord artikel, Official Partner of offerteaanvragen.</p><div class="acties"><a class="btn" href="/adverteren-en-samenwerken/">Bekijk de mogelijkheden</a></div></div></section>
""" + foot()
over = over.replace("  CONTACTZIN\n", '  <p>Een vraag? <a href="/contact/">Stuur ons een bericht via het contactformulier</a>.</p>\n' if CONTACT_LIVE else "")
write("/over-matchcheck/", over)

# ---------- blog (onderwerpen op zoekvolume, regel Dave 21-12-2026) ----------
# 21-12: Ahrefs NL: advertorial >100, advertorial betekenis >100, wat is een advertorial >100 (KD Easy).
# 1-1-2027: GSC 28 d: "advertorial plaatsen" 17 van de 35 vertoningen (plek 10,9). Prijstabel: elk tarief zelf op de tariefkaart nagekeken op 1-1-2027; jaarlijks in januari herhalen.
BLOGS = [
 dict(pad="/blog/wat-is-een-advertorial/", datum="2026-12-21", gewijzigd="2027-01-01", gewijzigd_nl="1 januari 2027", auteur="Sophie Vermeer",
  title="Wat is een advertorial? Betekenis, voorbeeld en kosten",
  desc="Wat is een advertorial? De betekenis, een voorbeeld en de regels. Plus wat een advertorial plaatsen kost: echte tarieven van € 295 tot € 2.500.",
  h1="Wat is een advertorial? Betekenis, voorbeeld en kosten",
  kort="De betekenis, een voorbeeld, de regels en echte tarieven van zeven titels.",
  antwoord="Een advertorial is een betaald artikel dat eruitziet als een gewoon redactioneel stuk, maar herkenbaar is als reclame. Het woord is een samenvoeging van advertisement en editorial. Een adverteerder betaalt een website of krant om een informatief artikel over zijn product te plaatsen, meestal met een link, en het artikel krijgt een label zoals gesponsord of advertorial.",
  faq=[
   ("Wat is de betekenis van advertorial?", "Advertorial is een samenvoeging van advertisement (advertentie) en editorial (redactioneel artikel). Het is een betaald artikel in de stijl van de site of krant waarin het staat, herkenbaar als reclame."),
   ("Wat is het verschil tussen een advertorial en een advertentie?", "Een advertentie is een banner of opvallend reclamevlak. Een advertorial is een volledig artikel met uitleg en voorbeelden, geschreven in de toon van het medium, en gelabeld als reclame."),
   ("Moet een advertorial als reclame herkenbaar zijn?", "Ja. Volgens de Nederlandse Reclame Code moet reclame als reclame herkenbaar zijn. Daarom krijgt een advertorial een duidelijk label, zoals gesponsord of advertorial."),
   ("Wat kost een advertorial plaatsen?", "Op een nichesite betaal je een paar honderd euro, bij een regionale krant of vakblad € 1.250 tot € 2.500 (excl. btw). Op de sites van Matchcheck kost een advertorial € 295 excl. btw, 12 maanden online met 1 link naar je productpagina."),
   ("Hoe snel staat een advertorial online?", "Op de sites van Matchcheck binnen 5 werkdagen nadat je tekst en betaling binnen zijn. Bij een gedrukt blad ben je gebonden aan de verschijningsdatum."),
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
  <p>De prijs hangt vooral af van het bereik, de doelgroep en wie de tekst schrijft. Een plek op een nichesite kost een paar honderd euro, een artikel bij een regionale krant of vakblad al snel €&nbsp;1.250 tot €&nbsp;2.500. Dit zijn tarieven die de media zelf publiceren, exclusief btw, bekeken op 1 januari 2027:</p>
  <div class="tabel"><table><thead><tr><th>Waar</th><th>Prijs</th><th>Soort</th><th>Wat je krijgt</th></tr></thead><tbody>
  <tr><td><a href="/adverteren-en-samenwerken/?pakket=artikel#bestellen">Matchcheck</a></td><td>€&nbsp;295</td><td>Vergelijkingssite</td><td>12 maanden online, 1 link, wij redigeren je tekst</td></tr>
  <tr><td><a href="https://www.duurzaamnieuws.nl/advertising-rates/" rel="noopener nofollow" target="_blank">DuurzaamNieuws</a></td><td>€&nbsp;395 of €&nbsp;695</td><td>Nieuwssite</td><td>Blog of advertorial, schrijven kost €&nbsp;75 extra</td></tr>
  <tr><td><a href="https://irp.cdn-website.com/fb1a018d/files/uploaded/RON_Tarievenkaart+januari+2026+02-06-26+digitaal.pdf" rel="noopener nofollow" target="_blank">Rondom Valkenswaard</a></td><td>€&nbsp;595 of €&nbsp;795</td><td>Lokaal blad</td><td>Halve of hele pagina met interview, foto’s en vormgeving</td></tr>
  <tr><td><a href="https://www.mediahuis.nl/files/_nederland/files/rate-card-online-direct-2027-v1.02.pdf" rel="noopener nofollow" target="_blank">De Limburger</a></td><td>€&nbsp;1.250 of €&nbsp;1.990</td><td>Regionale krant, online</td><td>Artikel, plus 150.000 of 250.000 vertoningen van de aankondiging</td></tr>
  <tr><td><a href="https://solarmagazine.nl/u/files/SSTM-mediakit2027.pdf" rel="noopener nofollow" target="_blank">Solar &amp; Storage Magazine</a></td><td>€&nbsp;1.890</td><td>Vakblad, gedrukt</td><td>Hele pagina met ongeveer 450 woorden</td></tr>
  <tr><td><a href="https://www.mediahuis.nl/files/_nederland/files/rate-card-online-direct-2027-v1.02.pdf" rel="noopener nofollow" target="_blank">Dagblad van het Noorden, Leeuwarder Courant</a></td><td>€&nbsp;2.000 tot €&nbsp;2.500</td><td>Regionale krant, online</td><td>Schrijven en plaatsen, plus 200.000 tot 339.000 vertoningen van de aankondiging</td></tr>
  </tbody></table></div>
  <p>Er zijn ook goedkopere plekken, bijvoorbeeld via linkplatforms. Kijk daarom niet alleen naar het bedrag, maar vraag vooraf na:</p>
  <ul>
    <li><strong>Wie leest de site?</strong> Een installateur heeft meer aan lezers die een warmtepomp zoeken dan aan willekeurige bezoekers.</li>
    <li><strong>Hoe lang blijft het artikel online?</strong> Een paar weken, een jaar of langer.</li>
    <li><strong>Wie schrijft de tekst?</strong> Schrijven kost vaak extra.</li>
    <li><strong>Hoeveel links krijg je, en krijgen ze het juiste label?</strong> Een betaalde link hoort <code>rel="sponsored"</code> te hebben.</li>
    <li><strong>Is de prijs met of zonder btw?</strong></li>
  </ul>
  <h2>Een advertorial plaatsen in 4 stappen</h2>
  <p>Zo gaat het op de sites van Matchcheck:</p>
  <ol>
    <li><strong>Kies de site die bij je product past</strong> en <a href="/adverteren-en-samenwerken/?pakket=artikel#bestellen">bestel via het formulier</a>. Wil je eerst cijfers zien, dan <a href="/adverteren-en-samenwerken/?pakket=cijfers#bestellen">vraag je die aan</a>.</li>
    <li><strong>Je krijgt de factuur met betaallink</strong>, uiterlijk de volgende werkdag.</li>
    <li><strong>Je stuurt je tekst en beeld.</strong> Wij redigeren het artikel en jij keurt het goed.</li>
    <li><strong>Het artikel gaat online</strong>, binnen 5 werkdagen nadat je tekst en betaling binnen zijn. Het staat er 12 maanden, met het label gesponsord.</li>
  </ol>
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
      {"@type": "Article", "headline": b["h1"], "description": b["desc"], "datePublished": b["datum"], "dateModified": b["gewijzigd"],
       "author": {"@type": "Person", "name": b["auteur"]}, "publisher": {"@id": BASE + "/#org"}, "image": BASE + "/og.png",
       "mainEntityOfPage": url, "inLanguage": "nl-NL"},
      faq_schema(b["faq"]),
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Matchcheck", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
        {"@type": "ListItem", "position": 3, "name": b["h1"], "item": url}]}]}
    html = head(b["title"], b["desc"], b["pad"], schema, "article") + f"""
<article>
<div class="paginakop smalkop"><div class="wrap narrow">
  <p class="kruimel"><a href="/blog/">Blog</a></p>
  <h1>{b["h1"]}</h1>
  <p class="intro">{b["antwoord"]}</p>
  <p class="byline">Door {b["auteur"]}, bijgewerkt <time datetime="{b["gewijzigd"]}">{b["gewijzigd_nl"]}</time></p>
  <div class="acties"><a class="btn" href="/adverteren-en-samenwerken/#bestellen">Advertorial plaatsen voor € 295</a></div>
</div>{beeld("blog", False, "kopb")}</div>
<section class="kort"><div class="wrap narrow prose">
{b["body"]}
</div></section></article>
<section class="vlak"><div class="wrap rijen"><div class="lees"><h2>Veelgestelde vragen</h2>{faq_html(b["faq"])}</div>
  <div class="lees"><h2>Meer lezen</h2><ul class="lijst"><li><a href="/adverteren-en-samenwerken/">Adverteren en samenwerken: prijzen en bestellen</a></li><li><a href="/over-matchcheck/">Over Matchcheck en hoe we geld verdienen</a></li><li><a href="/#sites">Onze acht vergelijkingssites</a></li></ul></div>
</div></section>
<section class="mid" data-pos="cta"><div class="wrap">{beeld("offerte", True, "slotb")}<h2>Een advertorial plaatsen?</h2><p class="intro">€ 295 voor 12 maanden, exclusief btw.</p><div class="acties"><a class="btn" href="/adverteren-en-samenwerken/?pakket=artikel#bestellen">Bestel direct</a></div></div></section>
""" + foot()
    write(b["pad"], html)

for _b in BLOGS:
    blog_pagina(_b)

blog_schema = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "Blog", "name": "Blog Matchcheck", "url": BASE + "/blog/",
  "blogPost": [{"@type": "BlogPosting", "headline": b["h1"], "url": BASE + b["pad"], "datePublished": b["datum"]} for b in BLOGS]}]}
blog_idx = head("Blog over adverteren en vergelijken | Matchcheck", "Artikelen van Matchcheck over adverteren, advertorials en vergelijken: helder uitgelegd voor bedrijven die online gevonden en gekozen willen worden.", "/blog/", blog_schema) + """
<div class="paginakop"><div class="wrap">
  <h1>Blog.</h1>
  <p class="intro">Uitleg over adverteren, advertorials en vergelijken, voor bedrijven die gevonden en gekozen willen worden.</p>
</div>""" + beeld("gidsen", False, "kopb") + """</div>
<section class="vlak"><div class="wrap narrow"><ul class="wensen blogs">""" + "".join(f'<li><a href="{b["pad"]}">{beeld("blog")}<div><strong>{b["h1"]}</strong><span>{b["kort"]}</span></div></a></li>' for b in BLOGS) + """</ul></div></section>
""" + foot()
write("/blog/", blog_idx)

# ---------- contact ----------
OPTS = "<option>Algemene vraag</option><option>Adverteren of samenwerken</option>" + "".join(f"<option>{sn}</option>" for v in SITES.values() for sn,_,_ in v[4]) + "<option>Iets anders</option>"
con = head("Contact | Matchcheck", "Een vraag over Matchcheck of een van onze sites? Stuur een bericht via het contactformulier. Je krijgt binnen twee werkdagen antwoord.", "/contact/", {"@context": "https://schema.org", "@graph": [ORG, {"@type": "ContactPage", "name": "Contact Matchcheck", "url": BASE + "/contact/"}]}) + f"""
<div class="paginakop metding"><div class="wrap"><h1>Stel je vraag.</h1><p class="intro">Je krijgt binnen twee werkdagen antwoord van Dave.</p></div>{ding("ai", "340px", lui=False)}</div>
<section class="vlak"><div class="wrap narrow">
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
    <button class="btn" type="submit">Verstuur bericht</button>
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
<div class="paginakop smalkop"><div class="wrap narrow"><h1>Privacy.</h1><p class="intro">Kort en duidelijk: meetcookies plaatsen we alleen als jij dat goed vindt.</p></div>""" + beeld("privacy", False, "kopb") + """</div>
<section class="kort"><div class="wrap narrow prose">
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
<div class="paginakop metding"><div class="wrap"><h1>Deze pagina bestaat niet.</h1><p class="intro">Misschien is hij verhuisd. Kies op de homepage waar je hulp bij zoekt.</p><div class="acties"><a class="btn" href="/#sites">Naar onze sites</a></div></div>""" + ding("huis", "340px", lui=False) + """</div>
""" + foot()
with open(os.path.join(ROOT, "404.html"), "w") as f:
    f.write(nf)

# ---------- sitemap / robots ----------
urls = ["/", "/adverteren-en-samenwerken/", "/blog/"] + [b["pad"] for b in BLOGS] + ["/over-matchcheck/"] + (["/contact/"] if CONTACT_LIVE else []) + ["/voorwaarden/", "/privacy/"]
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
# robots.txt wordt met de hand bijgehouden (AI-crawlers, ronde 17-12); niet overschrijven.
print("klaar")

