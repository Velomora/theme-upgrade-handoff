"""Full-length overview of several pages side by side. python -X utf8 page_sheet.py tag width scale /path1 /path2 ...
Writes _shots/resp/<tag>.jpg (pages left to right, each scaled)."""
from playwright.sync_api import sync_playwright
from PIL import Image
import sys, io
tag, vw, sc = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
paths = sys.argv[4:]
mob = vw < 1000
ims = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for path in paths:
        ctx = b.new_context(viewport={"width": vw, "height": 900 if not mob else 844}, is_mobile=mob, has_touch=mob)
        pg = ctx.new_page(); pg.goto("http://localhost:4361" + path, wait_until="load")
        pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc{display:none !important} html{scroll-behavior:auto !important} *{animation-duration:0s !important;animation-delay:0s !important}")
        pg.wait_for_timeout(600)
        h = pg.evaluate("document.body.scrollHeight")
        for y in range(0, h, 600):
            pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(90)
        pg.wait_for_timeout(500); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
        png = pg.screenshot(full_page=True)
        im = Image.open(io.BytesIO(png)).convert("RGB")
        ovf = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
        print(path, im.size, "overflow", ovf, "slots", pg.evaluate("document.querySelectorAll('img[data-slot]').length"))
        ims.append(im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)); ctx.close()
    b.close()
H = max(i.height for i in ims); W = sum(i.width for i in ims) + 12 * (len(ims) + 1)
sh = Image.new("RGB", (W, H + 24), "#ffffff"); x = 12
for i in ims: sh.paste(i, (x, 12)); x += i.width + 12
sh.save(f"_shots/resp/{tag}.jpg", quality=80); print("sheet", sh.size)
