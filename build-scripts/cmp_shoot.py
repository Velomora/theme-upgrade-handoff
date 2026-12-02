import sys
from playwright.sync_api import sync_playwright
tag=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    ctx=b.new_context(viewport={"width":1440,"height":900},reduced_motion="reduce")
    pg=ctx.new_page()
    pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(500)
    h=pg.evaluate("document.documentElement.scrollHeight"); y=0
    while y<h:
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(50); y+=700
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    pg.screenshot(path=f"_shots/cmp_{tag}_home.jpg",full_page=True,type="jpeg",quality=72)
    pg.goto("http://localhost:4361/products/strapless-adhesive-bra",wait_until="load"); pg.wait_for_timeout(500)
    pg.screenshot(path=f"_shots/cmp_{tag}_pdp.jpg",type="jpeg",quality=72)
    b.close()
print('ok')
