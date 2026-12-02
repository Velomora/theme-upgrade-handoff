from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900}); pg.goto("http://localhost:4361/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(900)
    print(pg.evaluate("""() => { const a = document.querySelector('.vm-wa-float'); const s = a.querySelector('svg'); const cs = getComputedStyle(a), ss = getComputedStyle(s); return JSON.stringify({color: cs.color, bg: cs.backgroundColor, waFg: cs.getPropertyValue('--wa-fg'), fill: ss.fill, w: ss.width, op: ss.opacity, disp: ss.display, aOp: cs.opacity}); }"""))
    b.close()
