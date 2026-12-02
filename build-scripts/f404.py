from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900}); bad = []
    pg.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    pg.goto("http://localhost:4361/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(800)
    pg.click(".vm-buynow"); pg.wait_for_timeout(800)
    print(bad)
    b.close()
