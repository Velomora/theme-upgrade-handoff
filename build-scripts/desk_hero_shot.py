from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900}); pg.goto("http://localhost:4361/", wait_until="load"); pg.add_style_tag(content=".sk-lay-toggle{display:none !important}"); pg.wait_for_timeout(1000)
    pg.screenshot(path="_shots/resp/desk_hero_a.jpg", type="jpeg", quality=80, clip={"x":0,"y":330,"width":760,"height":300})
    pg.hover(".vm-hero__ctas .vm-btn--accent"); pg.wait_for_timeout(300)
    pg.screenshot(path="_shots/resp/desk_hero_b.jpg", type="jpeg", quality=80, clip={"x":0,"y":330,"width":760,"height":300})
    print(pg.evaluate("[getComputedStyle(document.querySelector('.vm-hero__ctas .vm-btn--accent')).borderBottomWidth, getComputedStyle(document.querySelector('.vm-hero__ctas .vm-btn--accent')).backgroundImage.slice(0,40), document.documentElement.scrollWidth - innerWidth]"))
    b.close()
