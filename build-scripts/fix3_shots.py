"""2 Dec 2026 fixes: phone shots of (1) product cards, (2) the burger menu, (3) the product page sticky bar.
python -X utf8 fix3_shots.py [tag]   -> _shots/fix3/<tag>_*.png"""
import sys, os, pathlib
from playwright.sync_api import sync_playwright
tag = sys.argv[1] if len(sys.argv) > 1 else "before"
out = pathlib.Path(__file__).parent / "_shots" / "fix3"; out.mkdir(parents=True, exist_ok=True)
BASE = "http://localhost:4361"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto(BASE + "/collections/all", wait_until="load"); pg.wait_for_timeout(800)
    pg.evaluate("window.scrollTo(0, 420)"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(out / f"{tag}_cards.png"))
    pg.goto(BASE + "/", wait_until="load"); pg.wait_for_timeout(800)
    pg.evaluate("window.scrollTo(0, 1500)"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(out / f"{tag}_home_cards.png"))
    pg.goto(BASE + "/", wait_until="load"); pg.wait_for_timeout(600)
    burger = pg.query_selector(".vm-header__burger")
    if burger:
        burger.click(); pg.wait_for_timeout(900)
        pg.screenshot(path=str(out / f"{tag}_menu.png"))
        # open a sub-section if any accordion
        sub = pg.query_selector_all("[data-vm-mobile-menu] summary, .vm-mobile-menu summary, .vm-drawer--nav summary, .vm-mnav summary")
        print("summaries:", len(sub))
    pg.goto(BASE + "/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(800)
    pg.evaluate("window.scrollTo(0, 1800)"); pg.wait_for_timeout(900)
    pg.screenshot(path=str(out / f"{tag}_sticky.png"))
    b.close()
print("done", out)
