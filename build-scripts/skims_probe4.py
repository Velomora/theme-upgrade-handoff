import json, pathlib
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).parent / "_shots" / "skims"
JS = r"""() => {
  const rect = (el) => { const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)]; };
  const card = document.querySelector('[data-testid=product-card]');
  const media = card.querySelector('[data-testid=product-card-media]');
  const prev = [...card.querySelectorAll('button')].find(b => b.getAttribute('aria-label') === 'Previous image');
  const rail = card.querySelector('[data-testid=floating-action-rail]');
  const res = {card: rect(card), media: rect(media), rail: rect(rail), railcs: (c => ({bg: c.backgroundColor, blur: c.backdropFilter, br: c.borderRadius, pad: c.padding, right: c.right, bottom: c.bottom}))(getComputedStyle(rail))};
  res.prevHtml = prev ? prev.outerHTML.replace(/\s+/g, ' ').slice(0, 1200) : null;
  res.prevcs = prev ? (c => ({bg: c.backgroundColor, color: c.color, shadow: c.boxShadow, op: c.opacity, w: c.width}))(getComputedStyle(prev)) : null;
  const quick = card.querySelector('[data-testid=quick-add-button]'); res.quickHtml = quick.outerHTML.replace(/\s+/g, ' ').slice(0, 900);
  const kids = [...card.children].map(c => ({cls: c.className.toString().slice(0, 140), r: rect(c), pad: getComputedStyle(c).padding, tag: c.tagName}));
  res.kids = kids;
  const info = [...card.children][1]; res.infoHtml = info ? info.outerHTML.replace(/\s+/g, ' ').replace(/<svg.*?<\/svg>/g, '<svg/>').slice(0, 3000) : null;
  return res;
}"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    pg.goto("https://skims.com/en-in/collections/bras", wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(5000)
    pg.evaluate("""() => { document.querySelectorAll('[role=dialog]').forEach(e => e.remove()); document.querySelectorAll('div').forEach(d => { const s = getComputedStyle(d); if (s.position === 'fixed' && d.offsetHeight > innerHeight * .8) d.remove(); }); document.body.style.overflow = 'auto'; }""")
    pg.evaluate("window.scrollTo(0, 300)"); pg.wait_for_timeout(1200)
    pg.hover('[data-testid=product-card-media]'); pg.wait_for_timeout(700)
    pg.screenshot(path=str(out / "hover_desk.png"), clip={"x": 0, "y": 270, "width": 740, "height": 760})
    r = pg.evaluate(JS)
    (out / "p4.json").write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf8")
    for k in ("card", "media", "rail", "railcs", "prevcs", "prevHtml", "quickHtml"): print(k, r[k])
    for k in r["kids"]: print(k)
    print(r["infoHtml"])
    b.close()
