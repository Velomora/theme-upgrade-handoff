"""Shoot every home section (header, each main section, footer) at phone and tablet sizes, then build review sheets.
python -X utf8 resp_shots.py TAG [vw,vh ...]    e.g.  resp_shots.py a 390,844 820,1180"""
from playwright.sync_api import sync_playwright
from PIL import Image
import sys, os, json

TAG = sys.argv[1] if len(sys.argv) > 1 else "a"
VPS = [tuple(int(n) for n in a.split(",")) for a in sys.argv[2:]] or [(390, 844), (820, 1180)]
OUT = "_shots/resp"
os.makedirs(OUT, exist_ok=True)
HIDE = ".sk-lay-toggle,.sk-lay-panel,.sk-lay-chip{display:none !important} html{scroll-behavior:auto !important}"

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in VPS:
        ctx = b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=1, has_touch=vw < 1000, is_mobile=vw < 1000)
        pg = ctx.new_page()
        pg.goto("http://localhost:4361/", wait_until="load")
        pg.add_style_tag(content=HIDE)
        pg.wait_for_timeout(800)
        h = pg.evaluate("document.documentElement.scrollHeight")
        y = 0
        while y < h:                                       # scroll through so reveals and lazy images fire
            pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(180); y += int(vh * 0.7)
            h = pg.evaluate("document.documentElement.scrollHeight")
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(700)
        names = pg.evaluate("[...document.querySelectorAll('main>.shopify-section')].map(s=>s.id.replace('shopify-section-','').split('__').pop())")
        info = {"vw": vw, "vh": vh, "docOverflow": pg.evaluate("document.documentElement.scrollWidth-innerWidth"), "sections": {}}
        # top screen = what a visitor sees first
        pg.screenshot(path=f"{OUT}/{TAG}_{vw}_00_first.jpg", type="jpeg", quality=80)
        for i, n in enumerate(names, 1):
            el = pg.query_selector(f"main>.shopify-section:nth-child({i})")
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
            el.screenshot(path=f"{OUT}/{TAG}_{vw}_{i:02d}_{n}.jpg", type="jpeg", quality=78)
            bb = el.bounding_box()
            info["sections"][n] = {"h": round(bb["height"]), "w": round(bb["width"])}
        ft = pg.query_selector("footer")
        ft.scroll_into_view_if_needed(); pg.wait_for_timeout(1500)
        ft.screenshot(path=f"{OUT}/{TAG}_{vw}_99_footer.jpg", type="jpeg", quality=78)
        print(json.dumps(info))
        ctx.close()
    b.close()
