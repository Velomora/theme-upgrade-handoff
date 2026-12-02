import sys, pathlib
from playwright.sync_api import sync_playwright
tag = sys.argv[1] if len(sys.argv) > 1 else "a"
out = pathlib.Path(__file__).parent / "_shots" / "fix4"; out.mkdir(parents=True, exist_ok=True)
B = "http://localhost:4361"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pg.goto(B + "/collections/all", wait_until="load"); pg.wait_for_timeout(800)
    pg.evaluate("window.scrollTo(0, 330)"); pg.wait_for_timeout(500)
    pg.hover(".vm-pcard__media"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(out / f"{tag}_coll_desk.png"))
    pg.goto(B + "/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(900)
    pg.screenshot(path=str(out / f"{tag}_pdp_desk.png"))
    pg.evaluate("window.scrollTo(0, 400)"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(out / f"{tag}_pdp_desk2.png"))
    ph = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True).new_page()
    ph.goto(B + "/collections/all", wait_until="load"); ph.wait_for_timeout(800)
    ph.evaluate("window.scrollTo(0, 330)"); ph.wait_for_timeout(500)
    ph.screenshot(path=str(out / f"{tag}_coll_phone.png"))
    ph.goto(B + "/products/strapless-adhesive-bra", wait_until="load"); ph.wait_for_timeout(900)
    ph.evaluate("window.scrollTo(0, 650)"); ph.wait_for_timeout(500)
    ph.screenshot(path=str(out / f"{tag}_pdp_phone.png"))
    b.close()
print("ok")
