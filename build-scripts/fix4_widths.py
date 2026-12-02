from playwright.sync_api import sync_playwright
B = "http://localhost:4361"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for w in (320, 390, 600, 768, 820, 1024, 1280, 1440, 1920):
        ctx = b.new_context(viewport={"width": w, "height": 900}, is_mobile=w < 1000, has_touch=w < 1000)
        row = []
        for u in ("/collections/all", "/", "/collections/shapewear", "/products/boob-tapes"):
            pg = ctx.new_page(); pg.goto(B + u, wait_until="load"); pg.wait_for_timeout(500)
            r = pg.evaluate("""() => { const c = document.querySelector('.vm-pcard'); const m = c && c.querySelector('.vm-pcard__media'); const r = m && m.getBoundingClientRect(); return {ovf: document.documentElement.scrollWidth - innerWidth, cols: c ? getComputedStyle(c.parentElement).gridTemplateColumns.split(' ').length : null, w: r ? Math.round(r.width) : null, h: r ? Math.round(r.height) : null}; }""")
            row.append((u, r["ovf"], r["cols"], r["w"], r["h"])); pg.close()
        print(w, row)
        ctx.close()
    b.close()
