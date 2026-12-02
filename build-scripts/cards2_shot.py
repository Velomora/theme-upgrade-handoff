from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    pg=b.new_page(viewport={"width":1440,"height":900},reduced_motion="reduce")
    pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(700)
    y=pg.evaluate("document.querySelector('.vm-featured').getBoundingClientRect().top+scrollY")
    pg.evaluate(f"window.scrollTo(0,{y-70})"); pg.wait_for_timeout(500)
    pg.locator(".vm-pcard").nth(1).hover(); pg.wait_for_timeout(600)
    pg.screenshot(path="_shots/cards2.jpg",type="jpeg",quality=80)
    b.close()
