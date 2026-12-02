"""Screenshot named PDP sections. python -X utf8 sec_shot.py tag handle sel1,sel2 [w]"""
from playwright.sync_api import sync_playwright
import sys
tag, handle, sels = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
vw = int(sys.argv[4]) if len(sys.argv) > 4 else 1440
mob = vw < 1000
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": vw, "height": 900 if not mob else 844}, is_mobile=mob, has_touch=mob)
    pg = ctx.new_page(); pg.goto(f"http://localhost:4361/products/{handle}", wait_until="load")
    pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc,header,.sk-top,.vm-wa-float{visibility:hidden !important} html{scroll-behavior:auto !important}"); pg.wait_for_timeout(700)
    for s in sels:
        el = pg.query_selector(s)
        if not el: print("missing", s); continue
        el.scroll_into_view_if_needed(); pg.wait_for_timeout(1800)
        f = f"_shots/resp/{tag}_{s.strip('.').replace('.','_').replace(' ','_')}_{vw}.jpg"
        el.screenshot(path=f, type="jpeg", quality=80); print(f, el.bounding_box())
    b.close()
