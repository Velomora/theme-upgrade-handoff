import pathlib
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).parent / "_shots" / "fix4"
B = "http://localhost:4361"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ph = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True).new_page()
    ph.goto(B + "/products/strapless-adhesive-bra", wait_until="load"); ph.wait_for_timeout(900)
    y = ph.evaluate("document.querySelector('.sk-tabs').getBoundingClientRect().top + scrollY - 140")
    ph.evaluate(f"window.scrollTo(0, {y})"); ph.wait_for_timeout(600)
    ph.screenshot(path=str(out / "pdp_tabs_phone.png"))
    ph.goto(B + "/collections/all", wait_until="load"); ph.wait_for_timeout(800)
    ph.evaluate("window.scrollTo(0, 330)"); ph.wait_for_timeout(400)
    ph.screenshot(path=str(out / "coll_phone2.png"))
    d = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    d.goto(B + "/collections/all", wait_until="load"); d.wait_for_timeout(800)
    d.evaluate("window.scrollTo(0, 330)"); d.wait_for_timeout(400)
    d.screenshot(path=str(out / "coll_desk2.png"), clip={"x": 0, "y": 520, "width": 1440, "height": 380})
    b.close()
