"""Measure header + footer wordmark at several desktop widths and screenshot them. python -X utf8 header_probe.py [tag]"""
from playwright.sync_api import sync_playwright
import json, sys

TAG = sys.argv[1] if len(sys.argv) > 1 else "x"
JS = """() => {
  const q = s => document.querySelector(s);
  const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.right), Math.round(b.width), Math.round(b.height)]; };
  const nav = q('.vm-header__nav');
  const g = q('.vm-footer__giant'), gm = q('.vm-footer__giantmark'), rd = q('.vm-footer__roundel');
  return {
    vw: innerWidth, docOverflow: document.documentElement.scrollWidth - innerWidth,
    header: r(q('.vm-header')), logo: r(q('.vm-header__logo img')), nav: r(nav), navScroll: nav ? nav.scrollWidth : 0, actions: r(q('.vm-header__actions')),
    navClipped: nav ? nav.scrollWidth > nav.clientWidth + 1 : null,
    giant: r(g), giantmark: r(gm), roundel: r(rd),
  };
}"""
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((990, 800), (1100, 800), (1280, 800), (1440, 900), (1920, 1000)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load")
        pg.wait_for_timeout(900)
        pg.add_style_tag(content="html{scroll-behavior:auto !important}")
        out[vw] = {"top": pg.evaluate(JS)}
        pg.screenshot(path=f"_shots/hdr_{TAG}_{vw}_top.jpg", type="jpeg", quality=80, clip={"x": 0, "y": 0, "width": vw, "height": min(vh, 420)})
        pg.evaluate("window.scrollTo(0, 400)"); pg.wait_for_timeout(700)
        pg.screenshot(path=f"_shots/hdr_{TAG}_{vw}_scrolled.jpg", type="jpeg", quality=80, clip={"x": 0, "y": 0, "width": vw, "height": 140})
        # footer giant wordmark
        pg.evaluate("document.querySelector('.vm-footer__giant').scrollIntoView({block:'end'})"); pg.wait_for_timeout(1600)
        out[vw]["footer"] = pg.evaluate(JS)
        if vw in (1440, 1920):
            pg.screenshot(path=f"_shots/ftr_{TAG}_{vw}.jpg", type="jpeg", quality=80)
        pg.close()
    b.close()
print(json.dumps(out, indent=0))
