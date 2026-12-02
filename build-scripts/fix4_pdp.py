import pathlib
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).parent / "_shots" / "fix4"
B = "http://localhost:4361"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pg.goto(B + "/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('.vm-buy').scrollTo(0, 99999)"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(out / "pdp_tabs_desk.png"))
    print(pg.evaluate("[...document.querySelectorAll('.sk-tabs__tab')].map(t => t.textContent + ':' + t.getAttribute('aria-selected'))"))
    pg.click(".sk-tabs__tab:nth-child(2)"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('.vm-buy').scrollTo(0, 99999)"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(out / "pdp_tabs_desk2.png"))
    print(pg.evaluate("[...document.querySelectorAll('.sk-tabs__panel')].map(t => !t.hidden)"))
    ph = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True).new_page()
    ph.goto(B + "/products/strapless-adhesive-bra", wait_until="load"); ph.wait_for_timeout(900)
    ph.evaluate("document.querySelector('.sk-tabs').scrollIntoView({block:'start'}); window.scrollBy(0,-120)"); ph.wait_for_timeout(500)
    ph.screenshot(path=str(out / "pdp_tabs_phone.png"))
    ph.evaluate("window.scrollTo(0,0)"); ph.wait_for_timeout(300)
    ph.screenshot(path=str(out / "pdp_top_phone.png"))
    b.close()
