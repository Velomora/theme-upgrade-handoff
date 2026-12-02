from playwright.sync_api import sync_playwright
import json, sys
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((390, 844), (820, 1180), (1440, 900)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(900)
        r = pg.evaluate("""() => {
          const g = document.querySelector('.vm-collections__grid'); const t = g.querySelector('.vm-collections__tile');
          const r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.width), Math.round(b.height)]; };
          const cs = getComputedStyle(g);
          return { grid: r(g), cols: cs.gridTemplateColumns, tile: r(t),
                   kids: [...t.children].map(c => [c.tagName.toLowerCase(), c.className, r(c), getComputedStyle(c).display, getComputedStyle(c).position]),
                   html: t.outerHTML.replace(/data:image[^"]*/g,'DATA').slice(0, 700) };
        }""")
        print(vw, json.dumps(r, indent=0)[:1500])
        pg.close()
    b.close()
