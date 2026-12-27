// Homepage: draaiplateau, filter op de lijst, voorbeeld "Betalen koopt geen uitslag" en de adverteerprijzen.
// Alle teksten, links en prijzen staan in de html (scripts/bouw.py); dit script verplaatst en verwisselt alleen.
{
const $ = (i) => document.getElementById(i);
const stil = matchMedia('(prefers-reduced-motion: reduce)').matches;
const knoppen = (el, kies) => el.addEventListener('click', (e) => {
  const b = e.target.closest('button'); if (!b) return;
  [...el.children].forEach((x) => x.setAttribute('aria-pressed', x === b)); kies([...el.children].indexOf(b));
});

// Draaiplateau: voorwerpen op een ellips, het voorste is het grootst. Slepen, pijlen of tikken draait door.
{
  const p = $('plateau'), el = [...p.children], n = el.length, bij = $('bij');
  let stand = 0, doel = 0, voor = 0, raf = 0, klok = 0, zicht = true, zelf = !stil;
  const laad = () => p.querySelectorAll('[data-src]').forEach((i) => { i.srcset = i.dataset.srcset; i.src = i.dataset.src; i.removeAttribute('data-src'); });
  if (document.readyState === 'complete') laad(); else addEventListener('load', laad);
  const mod = (x) => ((x % n) + n) % n;
  const bijschrift = (d) => {
    const blok = document.createElement('div'), kop = document.createElement('strong'), zin = document.createElement('p'), a = document.createElement('a');
    blok.className = 'in'; kop.textContent = d.kort; zin.textContent = d.zin; a.className = 'btn'; a.href = d.url; a.textContent = 'Naar ' + d.naam;
    blok.append(kop, zin, a); bij.replaceChildren(blok);
  };
  const teken = () => {
    const z = el[0].offsetWidth, R = Math.max(z * 1.06, Math.min(p.clientWidth * .5, z * 1.36)), ry = z * .17;
    el.forEach((e, i) => {
      const a = (i - stand) * 2 * Math.PI / n, k = (Math.cos(a) + 1) / 2, s = .34 + .66 * k ** 1.5;
      e.style.transform = `translate3d(${(R * Math.sin(a)).toFixed(1)}px,${(-(1 - k) * ry * 2).toFixed(1)}px,0) scale(${s.toFixed(4)})`;
      e.style.zIndex = Math.round(k * 100); e.style.opacity = Math.max(0, Math.min(1, (k - .3) * 2.1)).toFixed(3); e.style.visibility = k < .3 ? 'hidden' : '';
    });
    const v = mod(Math.round(stand));
    if (v !== voor) { voor = v; bijschrift(el[v].dataset); }
    el.forEach((e, i) => { e.tabIndex = i === v ? 0 : -1; });
  };
  const stap = () => { const d = doel - stand; stand = Math.abs(d) < .002 || stil ? doel : stand + d * .085; teken(); raf = stand === doel ? 0 : requestAnimationFrame(stap); };
  const naar = (x) => { laad(); doel = x; if (!raf) raf = requestAnimationFrame(stap); };
  const loop = () => { clearInterval(klok); if (zelf && zicht) klok = setInterval(() => naar(Math.round(doel) + 1), 3000); };
  const stop = () => { zelf = false; clearInterval(klok); };
  $('verder').onclick = () => { stop(); naar(Math.round(doel) + 1); };
  $('terug').onclick = () => { stop(); naar(Math.round(doel) - 1); };
  // Wie de link onder het voorwerp met muis of toetsenbord benadert, moet hem niet zien wegdraaien.
  bij.addEventListener('pointerenter', stop); bij.addEventListener('focusin', stop); p.addEventListener('focusin', stop);
  let x0 = null, s0 = 0, ver = 0;
  p.addEventListener('pointerdown', (e) => { stop(); x0 = e.clientX; s0 = stand; ver = 0; });
  addEventListener('pointermove', (e) => { if (x0 === null) return; ver = e.clientX - x0; if (Math.abs(ver) > 5) { p.classList.add('pak'); naar(s0 - ver / (el[0].offsetWidth * .72)); } });
  const los = () => { if (x0 === null) return; x0 = null; p.classList.remove('pak'); if (Math.abs(ver) > 5) naar(Math.round(doel - Math.sign(ver) * .22)); };
  addEventListener('pointerup', los); addEventListener('pointercancel', los);
  p.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b || Math.abs(ver) > 5) return;
    let d = el.indexOf(b) - mod(Math.round(doel)); if (d > n / 2) d -= n; if (d < -n / 2) d += n;
    if (d) naar(Math.round(doel) + d); else bij.querySelector('a').click();
  });
  new IntersectionObserver(([e]) => { zicht = e.isIntersecting; loop(); }).observe(p);
  document.addEventListener('visibilitychange', () => { zicht = !document.hidden; loop(); });
  addEventListener('resize', teken); teken(); p.classList.add('klaar');
}

// Lijst met wensen, zelfde volgorde als FILTERS in bouw.py
{
  const G = ['', 'wonen', 'ondernemen', 'simracing'];
  knoppen($('filter'), (i) => [...$('wensen').children].forEach((li) => { li.hidden = i > 0 && li.dataset.g !== G[i]; li.classList.remove('in'); if (!li.hidden) { void li.offsetWidth; li.classList.add('in'); } }));
}

// Betalen koopt geen uitslag: het overzicht zet de partner bovenaan, de keuzehulp blijft op volgorde van antwoorden
{
  const M = ['A', 'B', 'C', 'D'], PLEK = ['eerste', 'tweede', 'derde', 'laatste'], l1 = $('lijst1'), l2 = $('lijst2');
  const UIT = [...l2.children].map((e) => e.dataset.m), label = l1.querySelector('.tag').cloneNode(true);
  knoppen($('wie'), (nr) => {
    const p = M[nr];
    [l1, l2].forEach((l) => {
      const was = new Map([...l.children].map((e) => [e, e.offsetTop]));
      if (l === l1) (p ? [p, ...M.filter((m) => m !== p)] : M).forEach((m) => l.append(l.querySelector(`[data-m=${m}]`)));
      [...l.children].forEach((e) => {
        const aan = e.dataset.m === p; e.classList.toggle('p', aan); e.style.zIndex = aan ? 2 : 1;
        e.querySelector('span').replaceWith(aan ? label.cloneNode(true) : document.createElement('span'));
        const d = was.get(e) - e.offsetTop;
        if (d && !stil) e.animate([{ transform: `translateY(${d}px)` }, { transform: 'none' }], { duration: 650, easing: 'cubic-bezier(.25,.9,.25,1)' });
      });
    });
    $('gevolg').textContent = p ? `Merk ${p} krijgt een label en staat bovenaan in het overzicht. In je keuzehulp blijft het op de ${PLEK[UIT.indexOf(p)]} plek.` : 'Niemand betaalt. Je keuzehulp geeft precies dezelfde uitslag.';
  });
}

// Adverteerprijzen
{
  const P = [...$('plekken').children], B = [...$('beeld').children]; let nu = +P[0].querySelector('.bedrag').dataset.n, raf = 0;
  knoppen($('plek'), (i) => {
    P.forEach((e, j) => e.classList.toggle('uit', i !== j)); B.forEach((e, j) => e.classList.toggle('uit', +P[i].dataset.beeld !== j));
    $('plekknop').href = `/adverteren-en-samenwerken/?pakket=${P[i].dataset.pakket}#bestellen`;
    const el = P[i].querySelector('.bedrag'), prijs = +el.dataset.n, van = nu, t0 = performance.now(), zet = (v) => { el.textContent = '€\u00a0' + Math.round(v); };
    nu = prijs; cancelAnimationFrame(raf); if (stil || van === prijs) return zet(prijs);
    const tel = (t) => { const f = Math.min(1, Math.max(0, t - t0) / 600); zet(van + (prijs - van) * (1 - (1 - f) ** 3)); if (f < 1) raf = requestAnimationFrame(tel); }; zet(van); raf = requestAnimationFrame(tel);
  });
}
}
