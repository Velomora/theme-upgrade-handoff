"""Overflow sweep of the home page across widths (portrait). python -X utf8 sweep.py"""
from playwright.sync_api import sync_playwright
W = [320, 360, 375, 390, 412, 430, 480, 600, 700, 749, 750, 768, 820, 900, 989, 990, 1024, 1100, 1180, 1279, 1280]
bad = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for w in W:
        h = int(w * 1.9) if w < 800 else int(w * 0.75)
        ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=w < 1000, has_touch=w < 1000)
        pg = ctx.new_page(); pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(700)
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(300); pg.evaluate("window.scrollTo(0,0)")
        r = pg.evaluate("""() => { const vw = document.documentElement.clientWidth; const wide = [...document.querySelectorAll('main *, header *, footer *')].filter(e => { const b = e.getBoundingClientRect(); return b.width > 0 && b.right > vw + 2 && !e.closest('.sk-rev__track,.vm-steps__grid,.vm-logostrip__viewport,.sk-mkt-win,.vm-header__dropdown,.vm-header__mobile,.vm-footer__giantmark,.sk-lay-panel'); }).slice(0, 3).map(e => (e.className && String(e.className).slice(0, 40)) + '@' + Math.round(e.getBoundingClientRect().right)); return [document.documentElement.scrollWidth - innerWidth, wide]; }""")
        print(w, r)
        if r[0] > 0 or r[1]: bad.append((w, r))
        ctx.close()
    b.close()
print("PROBLEMS:", bad)
