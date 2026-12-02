"""Product page: top screen, buy box, sticky bar, overview; desktop and phone. python -X utf8 pdp_shot.py TAG [handle]"""
from playwright.sync_api import sync_playwright
from PIL import Image
import sys, json
TAG = sys.argv[1] if len(sys.argv) > 1 else "a"
H = sys.argv[2] if len(sys.argv) > 2 else "strapless-adhesive-bra"
URL = f"http://localhost:4361/products/{H}"
HIDE = ".sk-lay-toggle,.sk-lay-panel,.sk-lay-chip{display:none !important} html{scroll-behavior:auto !important}"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900}); errs = []
    pg.on("console", lambda m: errs.append(m.text[:140]) if m.type == "error" else None)
    pg.goto(URL, wait_until="load"); pg.add_style_tag(content=HIDE); pg.wait_for_timeout(1100)
    print("sections", pg.evaluate("[...document.querySelectorAll('main>.shopify-section')].map(s=>s.id.split('__').pop())"))
    pg.screenshot(path=f"_shots/resp/pdp_{TAG}_d_top.jpg", type="jpeg", quality=82)
    pg.evaluate("window.scrollTo(0,1400)"); pg.wait_for_timeout(900)
    pg.screenshot(path=f"_shots/resp/pdp_{TAG}_d_sticky.jpg", type="jpeg", quality=82, clip={"x": 0, "y": 560, "width": 1440, "height": 340})
    print("sticky on?", pg.evaluate("document.querySelector('.vm-sticky-atc').classList.contains('sk-in')"), "overflow", pg.evaluate("document.documentElement.scrollWidth-innerWidth"))
    pg.evaluate("window.scrollTo(0,0)")
    hh = pg.evaluate("document.documentElement.scrollHeight"); y = 0
    while y < hh:
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(110); y += 700
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    pg.screenshot(path=f"_shots/resp/pdp_{TAG}_d_full.png", full_page=True)
    im = Image.open(f"_shots/resp/pdp_{TAG}_d_full.png"); sc = 520 / im.size[0]; im = im.resize((520, round(im.size[1] * sc)))
    n = 3; seg = -(-im.size[1] // n); sh = Image.new("RGB", (520 * n + 16, seg), (200, 40, 40))
    for i in range(n): sh.paste(im.crop((0, i * seg, 520, min((i + 1) * seg, im.size[1]))), (i * 528, 0))
    sh.save(f"_shots/resp/pdp_{TAG}_d_overview.jpg", quality=80)
    print("errors", errs[:4])
    pg.close()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pm = ctx.new_page(); pm.goto(URL, wait_until="load"); pm.add_style_tag(content=HIDE); pm.wait_for_timeout(1100)
    pm.screenshot(path=f"_shots/resp/pdp_{TAG}_m_top.jpg", type="jpeg", quality=82)
    pm.evaluate("document.querySelector('.vm-buy').scrollIntoView({block:'start'})"); pm.evaluate("window.scrollBy(0,-70)"); pm.wait_for_timeout(500)
    pm.screenshot(path=f"_shots/resp/pdp_{TAG}_m_buy.jpg", type="jpeg", quality=82)
    pm.evaluate("window.scrollBy(0,900)"); pm.wait_for_timeout(900)
    pm.screenshot(path=f"_shots/resp/pdp_{TAG}_m_sticky.jpg", type="jpeg", quality=82)
    print("phone overflow", pm.evaluate("document.documentElement.scrollWidth-innerWidth"))
    b.close()
ims = [Image.open(f"_shots/resp/pdp_{TAG}_m_{k}.jpg") for k in ("top", "buy", "sticky")]
W = sum(i.size[0] for i in ims) + 20; Hh = max(i.size[1] for i in ims)
s = Image.new("RGB", (W, Hh), (200, 40, 40)); x = 0
for i in ims: s.paste(i, (x, 0)); x += i.size[0] + 10
s.save(f"_shots/resp/pdp_{TAG}_m_sheet.jpg", quality=82)
