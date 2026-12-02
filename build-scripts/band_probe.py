from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((390, 844), (820, 1180)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(800)
        print(vw, pg.evaluate("""() => { const pn = document.querySelector('.vm-band__panel'), c = document.querySelector('.vm-band__content'), m = document.querySelector('.vm-band__media'); const r = e => Math.round(e.getBoundingClientRect().height); const cs = getComputedStyle(pn); return [r(m), r(pn), r(c), cs.minHeight, cs.paddingTop, cs.paddingBottom, getComputedStyle(c).marginTop]; }"""))
        ctx.close()
    b.close()
