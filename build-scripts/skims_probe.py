"""Measure skims.com collection cards at 1440 and 390 (read-only). python -X utf8 skims_probe.py"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).parent / "_shots" / "skims"
URL = sys.argv[1] if len(sys.argv) > 1 else "https://skims.com/en-us/collections/bras"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh, mob in (("desk", 1440, 900, False), ("phone", 390, 844, True)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob, device_scale_factor=1)
        pg = ctx.new_page()
        try:
            pg.goto(URL, wait_until="domcontentloaded", timeout=45000)
        except Exception as e:
            print("goto err", e)
        pg.wait_for_timeout(5000)
        for sel in ("button:has-text('Accept')", "button:has-text('Close')", "[aria-label='Close']"):
            try:
                pg.click(sel, timeout=800)
            except Exception:
                pass
        pg.evaluate("window.scrollTo(0, 500)"); pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / f"collection_{name}.png"))
        print(name, pg.title(), pg.url)
        ctx.close()
    b.close()
