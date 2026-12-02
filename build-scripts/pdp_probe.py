"""Read-only look at a product page: section list + screenshots (desktop top, phone top, desktop overview). python -X utf8 pdp_probe.py [handle]"""
from playwright.sync_api import sync_playwright
from PIL import Image
import sys, json
H = sys.argv[1] if len(sys.argv) > 1 else "strapless-adhesive-bra"
URL = f"http://localhost:4361/products/{H}"
HIDE = ".sk-lay-toggle,.sk-lay-panel,.sk-lay-chip{display:none !important} html{scroll-behavior:auto !important}"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900}); pg.goto(URL, wait_until="load"); pg.add_style_tag(content=HIDE); pg.wait_for_timeout(1000)
    secs = pg.evaluate("""() => [...document.querySelectorAll('main>.shopify-section')].map(s => [s.id.replace('shopify-section-','').split('__').pop(), Math.round(s.getBoundingClientRect().height), (s.querySelector('h1,h2,.vm-eyebrow')||{}).textContent?.trim().slice(0,50)])""")
    print(json.dumps(secs, ensure_ascii=False))
    pg.screenshot(path="_shots/resp/pdp_d_top.jpg", type="jpeg", quality=80)
    h = pg.evaluate("document.documentElement.scrollHeight"); y = 0
    while y < h:
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(120); y += 700
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    full = "_shots/resp/pdp_d_full.png"; pg.screenshot(path=full, full_page=True)
    im = Image.open(full); w, hh = im.size
    print("full page", w, hh)
    sc = 520 / w; im = im.resize((520, round(hh * sc)))
    # split tall overview into 3 columns
    n = 3; seg = -(-im.size[1] // n)
    sheet = Image.new("RGB", (520 * n + 8 * (n - 1), seg), (200, 40, 40))
    for i in range(n):
        sheet.paste(im.crop((0, i * seg, 520, min((i + 1) * seg, im.size[1]))), (i * 528, 0))
    sheet.save("_shots/resp/pdp_d_overview.jpg", quality=80)
    pg.close()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pm = ctx.new_page(); pm.goto(URL, wait_until="load"); pm.add_style_tag(content=HIDE); pm.wait_for_timeout(1000)
    pm.screenshot(path="_shots/resp/pdp_m_top.jpg", type="jpeg", quality=80)
    h = pm.evaluate("document.documentElement.scrollHeight"); y = 0
    while y < h:
        pm.evaluate(f"window.scrollTo(0,{y})"); pm.wait_for_timeout(100); y += 600
    pm.evaluate("window.scrollTo(0,0)"); pm.wait_for_timeout(400)
    pm.screenshot(path="_shots/resp/pdp_m_full.png", full_page=True)
    im = Image.open("_shots/resp/pdp_m_full.png"); print("phone full", im.size)
    b.close()
