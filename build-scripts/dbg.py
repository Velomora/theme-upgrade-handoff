from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True); pg=b.new_page(viewport={"width":1440,"height":900})
    pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(800)
    print(pg.evaluate("""[...document.querySelectorAll('.vm-logostrip--band .vm-logostrip__group:first-child .vm-logostrip__logo img')].map(i=>{const c=getComputedStyle(i);return [i.alt,c.filter,c.opacity,c.height,c.transform]})"""))
    print(pg.evaluate("""(()=>{const g=document.querySelector('.vm-logostrip--band .vm-logostrip__group');const c=getComputedStyle(g.querySelector('.vm-logostrip__logo'));return [c.opacity,c.filter,c.transform]})()"""))
    b.close()
