from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1920, "height": 900})
    pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(700)
    print(pg.evaluate("""() => {
      const it=[...document.querySelectorAll('.vm-header__nav>.vm-header__item')].map(e=>e.getBoundingClientRect());
      return {first:Math.round(it[0].left), last:Math.round(it[it.length-1].right), total:Math.round(it[it.length-1].right-it[0].left), widths:it.map(r=>Math.round(r.width))};
    }"""))
    b.close()
