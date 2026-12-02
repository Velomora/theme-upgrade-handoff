from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    files = []
    for name, vw, vh, mob in (("d", 1440, 900, False), ("t", 820, 1180, True), ("m", 390, 844, True)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob)
        pg = ctx.new_page(); pg.goto("http://localhost:4361/products/strapless-adhesive-bra", wait_until="load")
        pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc{display:none !important} html{scroll-behavior:auto !important}"); pg.wait_for_timeout(900)
        el = pg.query_selector("section.vm-wwc"); el.scroll_into_view_if_needed(); pg.wait_for_timeout(2600)
        f = f"_shots/resp/wwc_{name}.jpg"; el.screenshot(path=f, type="jpeg", quality=82); files.append(f)
        if name == "d":
            pg.hover(".vm-wwc__item:nth-child(2)"); pg.wait_for_timeout(800)
            f2 = "_shots/resp/wwc_d_hover.jpg"; el.screenshot(path=f2, type="jpeg", quality=82)
            print("overflow", pg.evaluate("document.documentElement.scrollWidth-innerWidth"))
        ctx.close()
    b.close()
