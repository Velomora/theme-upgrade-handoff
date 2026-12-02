import json, pathlib
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).parent / "_shots" / "skims"
URL = "https://skims.com/en-in/collections/bras"
JS = r"""() => {
  const rect = (el) => { const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)]; };
  const cs = (el) => { const c = getComputedStyle(el); return {font: c.fontFamily.split(',')[0], size: c.fontSize, weight: c.fontWeight, ls: c.letterSpacing, lh: c.lineHeight, color: c.color, tt: c.textTransform, deco: c.textDecorationLine}; };
  const find = (txt) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (n.textContent.trim().toLowerCase().includes(txt.toLowerCase()) && n.parentElement.offsetHeight) return n.parentElement; return null; };
  const name = find('Unlined Scoop');
  let tile = name; for (let i = 0; i < 12; i++) { tile = tile.parentElement; const r = tile.getBoundingClientRect(); if (r.width > 300 && r.width < innerWidth * .6 && tile.querySelector('img')) break; }
  const items = {};
  for (const t of ['Best Seller', 'FITS EVERYBODY LACE', 'Unlined Scoop', '5,500', '3,850', '30% OFF']) { const e = find(t) || [...tile.querySelectorAll('*')].find(x => x.children.length === 0 && x.textContent.trim().toLowerCase() === t.toLowerCase()); if (e) items[t] = {r: rect(e), cs: cs(e)}; }
  const img = tile.querySelector('img');
  const dots = [...tile.querySelectorAll('button')].map(b => ({aria: b.getAttribute('aria-label'), r: rect(b), bg: getComputedStyle(b).backgroundColor, br: getComputedStyle(b).borderRadius, border: getComputedStyle(b).border})).slice(0, 12);
  const lis = document.querySelectorAll('li, article'); 
  const grid = (() => { let p = tile.parentElement; for (let i = 0; i < 4; i++) { const c = getComputedStyle(p); if (c.display === 'grid') return {cls: p.className.toString().slice(0, 120), cols: c.gridTemplateColumns, gap: c.gap, pad: c.padding, rect: rect(p)}; p = p.parentElement; } return null; })();
  return {tile: rect(tile), img: rect(img), imgcs: {fit: getComputedStyle(img).objectFit, ar: getComputedStyle(img).aspectRatio}, items, dots, grid, html: tile.outerHTML.replace(/\s+/g, ' ').replace(/srcset="[^"]*"/g, '').slice(0, 3500)};
}"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh, mob in (("desk", 1440, 900, False), ("phone", 390, 844, True)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob)
        pg = ctx.new_page()
        pg.goto(URL, wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(5000)
        pg.evaluate("""() => { document.querySelectorAll('[role=dialog]').forEach(e => e.remove()); document.querySelectorAll('div').forEach(d => { const s = getComputedStyle(d); if (s.position === 'fixed' && d.offsetHeight > innerHeight * .8) d.remove(); }); document.body.style.overflow = 'auto'; }""")
        pg.evaluate("window.scrollTo(0, 300)"); pg.wait_for_timeout(1200)
        r = pg.evaluate(JS)
        (out / f"p3_{name}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf8")
        print("==", name, "tile", r["tile"], "img", r["img"], r["imgcs"], "grid", r["grid"])
        for k, v in r["items"].items(): print(k, v["r"], v["cs"])
        print("buttons", r["dots"][:3])
        ctx.close()
    b.close()
