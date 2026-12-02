from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900}); pg.goto("http://localhost:4361/", wait_until="load")
    pg.add_style_tag(content=".sk-lay-toggle{display:none !important} html{scroll-behavior:auto !important}"); pg.wait_for_timeout(800)
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(1800)
    pg.screenshot(path="_shots/resp/giant_1440.jpg", type="jpeg", quality=82, clip={"x":0,"y":380,"width":1440,"height":520})
    print(pg.evaluate("[getComputedStyle(document.querySelector('.vm-footer__giantmark svg path')).fill, document.querySelectorAll('.vm-footer__giantmark radialGradient').length]"))
    b.close()
