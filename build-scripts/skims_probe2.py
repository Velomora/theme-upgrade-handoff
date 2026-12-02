import json, pathlib, re, sys
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).parent / "_shots" / "skims"
URL = "https://skims.com/en-in/collections/bras"
JS = r"""() => {
  const q = (s, r=document) => r.querySelector(s);
  const cs = (el) => { if (!el) return null; const c = getComputedStyle(el); return {font: c.fontFamily.split(',')[0], size: c.fontSize, weight: c.fontWeight, ls: c.letterSpacing, lh: c.lineHeight, color: c.color, tt: c.textTransform, mt: c.marginTop, mb: c.marginBottom, pt: c.paddingTop}; };
  const rect = (el) => { if (!el) return null; const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)]; };
  const links = [...document.querySelectorAll('a[href*="/products/"]')];
  const tiles = [];
  for (const a of links) { let t = a; for (let i = 0; i < 8 && t.parentElement; i++) { t = t.parentElement; if (t.querySelectorAll('a[href*="/products/"]').length >= 1 && t.offsetHeight > 300 && t.offsetWidth < innerWidth * .6) break; } if (!tiles.includes(t)) tiles.push(t); }
  const t0 = tiles[0];
  const imgs = tiles.slice(0, 8).map(t => { const im = t.querySelector('img'); return {tile: rect(t), img: rect(im)}; });
  const texts = [];
  const walker = document.createTreeWalker(t0, NodeFilter.SHOW_TEXT);
  let n; while ((n = walker.nextNode())) { const s = n.textContent.trim(); if (s) { const el = n.parentElement; texts.push({t: s.slice(0, 40), r: rect(el), cs: cs(el)}); } }
  const btns = [...t0.querySelectorAll('button, [role=button]')].map(b => ({label: b.getAttribute('aria-label') || b.innerText.slice(0, 20), r: rect(b), html: b.outerHTML.slice(0, 600)}));
  const dots = [...t0.querySelectorAll('[class*=swatch], [class*=Swatch], [class*=color], [class*=Color]')].slice(0, 3).map(d => ({cls: d.className.toString().slice(0, 80), r: rect(d)}));
  return {vw: innerWidth, nTiles: tiles.length, imgs, texts, btns, dots, t0html: t0.outerHTML.replace(/\s+/g, ' ').slice(0, 2400), gridcss: (() => { let p = t0.parentElement; const c = getComputedStyle(p); return {cls: p.className.toString().slice(0, 100), display: c.display, cols: c.gridTemplateColumns, gap: c.gap}; })()};
}"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh, mob in (("desk", 1440, 900, False), ("phone", 390, 844, True)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob)
        pg = ctx.new_page()
        pg.goto(URL, wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(5000)
        pg.evaluate("""() => { document.querySelectorAll('[role=dialog], [class*=modal], [class*=Modal], [id*=onetrust], [class*=cookie], [class*=Cookie]').forEach(e => e.remove()); document.querySelectorAll('div').forEach(d => { const s = getComputedStyle(d); if (s.position === 'fixed' && (parseFloat(s.opacity) < 1 || s.backgroundColor.includes('rgba')) && d.offsetHeight > innerHeight * .8) d.remove(); }); document.body.style.overflow = 'auto'; }""")
        pg.wait_for_timeout(500)
        pg.evaluate("window.scrollTo(0, 300)"); pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / f"clean_{name}.png"))
        r = pg.evaluate(JS)
        (out / f"probe_{name}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf8")
        print(name, r["vw"], r["nTiles"], r["gridcss"], r["imgs"][:4])
        ctx.close()
    b.close()
