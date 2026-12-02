"""Screenshots of the product-page 'Features of' video section at desktop / tablet / phone. python -X utf8 pv_shot.py [tag]"""
from playwright.sync_api import sync_playwright
import sys
tag = sys.argv[1] if len(sys.argv) > 1 else "pv"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh, mob in (("d", 1440, 900, False), ("t", 820, 1180, True), ("m", 390, 844, True)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob)
        pg = ctx.new_page(); pg.goto("http://localhost:4361/products/strapless-adhesive-bra", wait_until="load")
        pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc,header,.sk-top{visibility:hidden !important} html{scroll-behavior:auto !important}"); pg.wait_for_timeout(900)
        el = pg.query_selector("section.vm-pvideo"); el.scroll_into_view_if_needed(); pg.wait_for_timeout(2600)
        el.screenshot(path=f"_shots/resp/{tag}_{name}.jpg", type="jpeg", quality=82)
        if name == "d":
            pg.hover(".vm-pvideo__frame"); pg.wait_for_timeout(800)
            el.screenshot(path=f"_shots/resp/{tag}_d_hover.jpg", type="jpeg", quality=82)
            print("overflow", pg.evaluate("document.documentElement.scrollWidth-innerWidth"))
            print("centre offset", pg.evaluate("""(()=>{const f=document.querySelector('.vm-pvideo__frame').getBoundingClientRect();return Math.round((f.left+f.width/2)-innerWidth/2)})()"""))
        ctx.close()
    b.close()
