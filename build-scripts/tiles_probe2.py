from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((390, 844), (1440, 900)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(900)
        r = pg.evaluate("""() => {
          const t = document.querySelector('.vm-collections__tile'); const tb = t.getBoundingClientRect();
          return [...t.children].map(c => { const b = c.getBoundingClientRect(), s = getComputedStyle(c); return [c.className || c.tagName, Math.round(b.top - tb.top), Math.round(b.height), s.position, s.height, s.aspectRatio, s.zIndex]; }).concat([['TILE', Math.round(tb.height), getComputedStyle(t).aspectRatio, getComputedStyle(t).minHeight]]);
        }""")
        print(vw, r)
        pg.close()
    b.close()
