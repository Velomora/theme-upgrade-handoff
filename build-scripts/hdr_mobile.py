"""Phone + tablet check of the new header: top (transparent), scrolled (solid), menu open. python -X utf8 hdr_mobile.py"""
from playwright.sync_api import sync_playwright
from PIL import Image
import json

res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    shots = []
    for name, vw, vh in (("m", 390, 844), ("t", 1024, 800)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load")
        pg.wait_for_timeout(900)
        pg.add_style_tag(content="html{scroll-behavior:auto !important}")
        pg.screenshot(path=f"_shots/hm_{name}_top.jpg", type="jpeg", quality=80, clip={"x": 0, "y": 0, "width": vw, "height": 520})
        res[f"{name}_top_class"] = pg.evaluate("document.body.classList.contains('sk-top')")
        res[f"{name}_hdr_bg_top"] = pg.evaluate("getComputedStyle(document.querySelector('.vm-header')).backgroundColor")
        pg.evaluate("window.scrollTo(0,500)"); pg.wait_for_timeout(700)
        res[f"{name}_top_class_scrolled"] = pg.evaluate("document.body.classList.contains('sk-top')")
        res[f"{name}_hdr_bg_scrolled"] = pg.evaluate("getComputedStyle(document.querySelector('.vm-header')).backgroundColor")
        pg.screenshot(path=f"_shots/hm_{name}_scrolled.jpg", type="jpeg", quality=80, clip={"x": 0, "y": 0, "width": vw, "height": 200})
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(600)
        pg.click("[data-vm-burger]"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"_shots/hm_{name}_menu.jpg", type="jpeg", quality=80, clip={"x": 0, "y": 0, "width": vw, "height": 560})
        res[f"{name}_overflow"] = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
        pg.close()
    b.close()
print(json.dumps(res, indent=1))
