"""Maakt de pdf van de voorwaarden voor adverteren uit voorwaarden/index.html. Eerst scripts/bouw.py draaien."""
import os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, "voorwaarden/index.html"), encoding="utf8").read()
art = re.search(r'id="voorwaarden">([\s\S]*?)</div></section>', h).group(1)
art = re.sub(r' <a href="[^"]*\.pdf">[^<]*</a>', "", art).replace('href="/', 'href="https://matchcheck.nl/')
doc = f'''<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Voorwaarden voor adverteren Matchcheck</title><style>body{{font:10.5pt/1.5 Arial,sans-serif;color:#1a1a1a}}h1{{font-size:20pt;margin:0 0 6pt}}h2{{font-size:12.5pt;margin:14pt 0 4pt;break-after:avoid}}p,ul{{margin:0 0 6pt}}li{{margin:0 0 3pt;break-inside:avoid}}a{{color:#1a1a1a}}</style></head><body><h1>Voorwaarden voor adverteren op de sites van Matchcheck</h1>{art}</body></html>'''
js = "const{chromium}=require('playwright');let h='';process.stdin.on('data',d=>h+=d).on('end',async()=>{const b=await chromium.launch(),p=await b.newPage();await p.setContent(h);await p.pdf({path:process.argv[1],format:'A4',margin:{top:'18mm',bottom:'18mm',left:'18mm',right:'18mm'}});await b.close()})"
subprocess.run(["node", "-e", js, os.path.join(ROOT, "voorwaarden/voorwaarden-adverteren-matchcheck.pdf")], input=doc, text=True, check=True)
print("pdf klaar")
