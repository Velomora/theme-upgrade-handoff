"""Features video section on every product page that has it, desktop + phone, as two contact sheets. python -X utf8 pv_all.py"""
from playwright.sync_api import sync_playwright
from PIL import Image
import glob, os
HS = [os.path.basename(f)[:-5] for f in sorted(glob.glob("../site/products/*.html")) if 'vm-pvideo' in open(f, encoding="utf8").read()]
print(len(HS), HS)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh, mob in (("d", 1440, 900, False), ("m", 390, 844, True)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob)
        files = []
        for h in HS:
            pg = ctx.new_page(); pg.goto(f"http://localhost:4361/products/{h}", wait_until="load")
            pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc,header,.sk-top{visibility:hidden !important} html{scroll-behavior:auto !important}"); pg.wait_for_timeout(600)
            el = pg.query_selector("section.vm-pvideo"); el.scroll_into_view_if_needed(); pg.wait_for_timeout(2400)
            f = f"_shots/resp/pvall_{name}_{h[:18]}.jpg"; el.screenshot(path=f, type="jpeg", quality=78); files.append(f)
            print(name, h[:30], "ovf", pg.evaluate("document.documentElement.scrollWidth-innerWidth"), "h", pg.evaluate("Math.round(document.querySelector('section.vm-pvideo').getBoundingClientRect().height)"))
            pg.close()
        ctx.close()
        ims = [Image.open(f) for f in files]
        sc = 0.42 if name == "d" else 0.5
        ims = [i.resize((int(i.width * sc), int(i.height * sc))) for i in ims]
        cols = 2 if name == "d" else 4
        rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
        W = max(sum(i.width for i in r) for r in rows) + 10 * cols; H = sum(max(i.height for i in r) for r in rows) + 10 * len(rows)
        sheet = Image.new("RGB", (W, H), "#999")
        y = 0
        for r in rows:
            x = 0
            for i in r:
                sheet.paste(i, (x, y)); x += i.width + 10
            y += max(i.height for i in r) + 10
        sheet.save(f"_shots/resp/pvall_{name}.jpg", quality=80); print(sheet.size)
    b.close()
