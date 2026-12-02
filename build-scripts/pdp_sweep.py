"""All 13 product pages at phone / tablet / desktop: overflow, console errors, failed requests, sticky bar (Add to cart + option chip, no Buy now) and size picker present. python -X utf8 pdp_sweep.py"""
from playwright.sync_api import sync_playwright
import glob, os, json
HANDLES = sorted(os.path.basename(f)[:-5] for f in glob.glob("../site/products/*.html"))
bad = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((390, 844), (820, 1180), (1440, 900)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=vw < 1000, has_touch=vw < 1000)
        for h in HANDLES:
            pg = ctx.new_page(); errs = []; fails = []
            pg.on("console", lambda m: errs.append(m.text[:100]) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append("PAGEERR " + str(e)[:100]))
            pg.on("response", lambda r: fails.append(r.url[-70:]) if r.status >= 400 else None)
            pg.goto(f"http://localhost:4361/products/{h}", wait_until="load"); pg.wait_for_timeout(500)
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(250); pg.evaluate("window.scrollTo(0,0)")
            r = pg.evaluate("""() => ({ovf: document.documentElement.scrollWidth - innerWidth, buy: !!document.querySelector('.vm-buynow'), atc: !!document.querySelector('[data-vm-atc-btn]'),
                size: !!document.querySelector('.sk-size'), cnt: !!document.querySelector('.sk-gcount'), sticky: !!document.querySelector('.vm-sticky-atc .sk-sticky-add') && !!document.querySelector('.vm-sticky-atc .sk-sticky-opt') && !document.querySelector('.vm-sticky-atc [data-sk-buy], .vm-sticky-atc .sk-sticky-buy'),
                order: [...document.querySelectorAll('main>.shopify-section')].map(s => s.id.split('__').pop()).join(','), recs: document.querySelectorAll('.vm-recs .vm-pcard').length})""")
            line = (vw, h[:34], r["ovf"], r["buy"], r["atc"], r["size"], r["cnt"], r["sticky"], r["recs"], errs[:1], fails[:2])
            if r["ovf"] > 0 or errs or fails or not r["buy"] or not r["cnt"] or not r["sticky"] or r["recs"] != 4:
                bad.append(line)
            pg.close()
        ctx.close()
    b.close()
print("pages:", len(HANDLES))
for x in bad: print("CHECK", x)
print("ok" if not bad else f"{len(bad)} rows to look at")
