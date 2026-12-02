from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pg.goto("https://skims.com/en-in/collections/bras", wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(5000)
    r = pg.evaluate("""() => { const q = document.querySelector('[data-testid=quick-add-button] svg'); const bar = document.querySelector('[data-testid=product-card-media]'); const kids = [...bar.children].map(c => ({cls: c.className.toString().slice(0,200), h: c.outerHTML.replace(/ +/g,' ').slice(0,300), cs: (x => ({bg: x.backgroundColor, h: x.height, pos: x.position, bottom: x.bottom, w: x.width}))(getComputedStyle(c))})); return {svg: q.outerHTML, kids}; }""")
    open("_shots/skims/quickadd.svg","w",encoding="utf8").write(r["svg"]); print(len(r["svg"]))
    for k in r["kids"]: print(k)
    b.close()
