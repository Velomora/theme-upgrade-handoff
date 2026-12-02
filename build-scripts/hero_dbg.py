from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True, device_scale_factor=1)
    pg = ctx.new_page(); pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(900)
    print(pg.evaluate("""() => { const i = document.querySelector('.vm-hero__media img'); const cs = getComputedStyle(i), r = i.getBoundingClientRect(); const m = i.closest('.vm-hero__media').getBoundingClientRect();
      return JSON.stringify({src: i.currentSrc.split('/').pop(), nat: [i.naturalWidth, i.naturalHeight], objPos: cs.objectPosition, objFit: cs.objectFit, box: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)], media: [Math.round(m.top), Math.round(m.height)], pos: cs.position, filter: cs.filter}); }"""))
    b.close()
