from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(900)
    print(pg.evaluate("""() => [...document.querySelectorAll('body *')].filter(e => getComputedStyle(e).position === 'fixed').map(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return [e.tagName, e.id, String(e.className).slice(0,50), Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height), s.zIndex]; })"""))
    b.close()
