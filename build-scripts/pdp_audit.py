"""Per section on the product page: content left/right margins (off-centre check), anything poking out of the viewport, gaps between sections.
python -X utf8 pdp_audit.py [handle] [widths comma]"""
from playwright.sync_api import sync_playwright
import sys, json
handle = sys.argv[1] if len(sys.argv) > 1 else "strapless-adhesive-bra"
widths = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "1280,1440,1920").split(",")]
JS = """() => {
  const vw = innerWidth, out = [];
  const secs = [...document.querySelectorAll('main>.shopify-section'), ...document.querySelectorAll('footer, .shopify-section-group-footer-group > .shopify-section')];
  const visible = (e) => { const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05; };
  let prevBottom = null;
  for (const s of secs) {
    const sr = s.getBoundingClientRect(); if (sr.height < 2) continue;
    let L = 1e9, R = -1e9, over = [];
    for (const e of s.querySelectorAll('img, svg, p, h1, h2, h3, h4, span, a, button, summary, li, input')) {
      if (!visible(e)) continue;
      if (e.closest('[hidden], [aria-hidden=true]') && !e.closest('.vm-logostrip')) {}
      const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
      const hasText = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || /^(IMG|SVG|INPUT)$/i.test(e.tagName);
      if (!hasText) continue;
      // ignore things clipped by an overflow:hidden ancestor (sliders)
      let clipped = false; for (let a = e.parentElement; a && a !== s; a = a.parentElement) { const o = getComputedStyle(a); if (o.overflowX !== 'visible' && a.scrollWidth > a.clientWidth + 2) { clipped = true; break; } }
      if (clipped) continue;
      if (e.closest('.sk-mkt-media')) continue;
      L = Math.min(L, r.left); R = Math.max(R, r.right);
      if (r.right > vw + 1 || r.left < -1) over.push((e.className && e.className.baseVal === undefined ? e.className : e.tagName).toString().slice(0, 40) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
    }
    const gap = prevBottom === null ? 0 : Math.round(sr.top - prevBottom);
    out.push({ id: (s.id || s.tagName).split('__').pop().slice(0, 18), top: Math.round(sr.top + scrollY), h: Math.round(sr.height), left: Math.round(L), right: Math.round(vw - R), gapAbove: gap, over: over.slice(0, 3) });
    prevBottom = sr.bottom;
  }
  return out;
}"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw in widths:
        mob = vw < 1000
        ctx = b.new_context(viewport={"width": vw, "height": 900 if not mob else 844}, is_mobile=mob, has_touch=mob)
        pg = ctx.new_page(); pg.goto("http://localhost:4361" + (handle if handle.startswith("/") else f"/products/{handle}"), wait_until="load")
        pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc{display:none !important} html{scroll-behavior:auto !important} *{animation-duration:0s !important;animation-delay:0s !important;transition:none !important}")
        pg.wait_for_timeout(600)
        h = pg.evaluate("document.body.scrollHeight")
        for y in range(0, h, 500):
            pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(100)
        pg.wait_for_timeout(700); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
        print(f"== {vw}px  page overflow {pg.evaluate('document.documentElement.scrollWidth-innerWidth')}")
        for r in pg.evaluate(JS):
            flag = ""
            if abs(r["left"] - r["right"]) > 14: flag += "  <-- L/R differ"
            if r["over"]: flag += "  <-- OVER " + str(r["over"])
            print(f"  {r['id']:<18} top {r['top']:>5} h {r['h']:>4}  gap {r['gapAbove']:>4}  L {r['left']:>4}  R {r['right']:>4}{flag}")
        ctx.close()
    b.close()
