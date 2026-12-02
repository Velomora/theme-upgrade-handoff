"""python -I -X utf8 shoot.py <name>=<path> [...]  [--m] [--top]  -> _shots/<name>_<d|m>.jpg"""
import os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_shots")
os.makedirs(OUT, exist_ok=True)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
mobile = "--m" in sys.argv
top = "--top" in sys.argv
both = "--both" in sys.argv
modes = ["d", "m"] if both else (["m"] if mobile else ["d"])
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for mode in modes:
        w, h = (390, 844) if mode == "m" else (1440, 900)
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, reduced_motion="reduce")
        pg = ctx.new_page()
        for a in args:
            name, path = a.split("=", 1)
            pg.goto("http://localhost:4361" + path, wait_until="load")
            pg.wait_for_timeout(500)
            # trigger lazy things
            if not top:
                hgt = pg.evaluate("document.documentElement.scrollHeight")
                y = 0
                while y < hgt:
                    pg.evaluate(f"window.scrollTo(0,{y})")
                    pg.wait_for_timeout(60)
                    y += 700
                pg.evaluate("window.scrollTo(0,0)")
                pg.wait_for_timeout(300)
            fn = os.path.join(OUT, f"{name}_{mode}.jpg")
            pg.screenshot(path=fn, full_page=not top, type="jpeg", quality=70)
            print(fn)
        ctx.close()
    b.close()
