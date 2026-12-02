from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(900)
    print(pg.evaluate("""() => {
      const g = document.querySelector('.vm-collections__grid'), t = g.querySelector('.vm-collections__tile'), im = t.querySelector('img');
      const gs = getComputedStyle(g), ts = getComputedStyle(t), is = getComputedStyle(im);
      return JSON.stringify({gridRows: gs.gridTemplateRows, gridH: gs.height, align: gs.alignItems, autoRows: gs.gridAutoRows, tileH: ts.height, tileMax: ts.maxHeight, tileMin: ts.minHeight, tileOverflow: ts.overflow, tileBox: ts.boxSizing, imgH: is.height, imgW: is.width, imgMax: is.maxHeight, imgAttrH: im.getAttribute('height'), imgOF: is.objectFit});
    }"""))
    b.close()
