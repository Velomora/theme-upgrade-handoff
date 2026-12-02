"""Whole product page in slices. python -X utf8 full_shot.py tag width [handle] [slice_px]"""
from playwright.sync_api import sync_playwright
from PIL import Image
import sys
tag, vw = sys.argv[1], int(sys.argv[2])
handle = sys.argv[3] if len(sys.argv) > 3 else "strapless-adhesive-bra"
sl = int(sys.argv[4]) if len(sys.argv) > 4 else 1700
mob = vw < 1000
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": vw, "height": 900 if not mob else 844}, is_mobile=mob, has_touch=mob)
    pg = ctx.new_page(); pg.goto(f"http://localhost:4361/products/{handle}", wait_until="load")
    pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc{display:none !important} html{scroll-behavior:auto !important} *{animation-duration:0s !important;animation-delay:0s !important}")
    pg.wait_for_timeout(700)
    h = pg.evaluate("document.body.scrollHeight")
    for y in range(0, h, 500):
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(140)
    pg.wait_for_timeout(900); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    pg.screenshot(path=f"_shots/resp/{tag}_full.png", full_page=True)
    print("height", pg.evaluate("document.body.scrollHeight"), "ovf", pg.evaluate("document.documentElement.scrollWidth-innerWidth"))
    print(pg.evaluate("[...document.querySelectorAll('main>.shopify-section')].map(s=>s.id.split('__').pop()+':'+Math.round(s.getBoundingClientRect().top+scrollY)+'+'+Math.round(s.getBoundingClientRect().height)).join('  ')"))
    b.close()
im = Image.open(f"_shots/resp/{tag}_full.png"); W, H = im.size
sc = 0.62 if vw >= 1000 else 0.9
n = 0
for y in range(0, H, sl):
    c = im.crop((0, y, W, min(H, y + sl))); c = c.resize((int(c.width * sc), int(c.height * sc)))
    c.convert("RGB").save(f"_shots/resp/{tag}_s{n:02d}.jpg", quality=80); n += 1
print("slices", n, im.size)
