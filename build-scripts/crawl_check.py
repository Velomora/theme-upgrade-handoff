"""Load every built page: JS errors, horizontal overflow, broken images. python -X utf8 crawl_check.py [width]"""
import glob, sys, os
from playwright.sync_api import sync_playwright
vw = int(sys.argv[1]) if len(sys.argv) > 1 else 1440
urls = []
for f in sorted(glob.glob("../site/**/*.html", recursive=True)):
    u = f.replace("\\", "/").split("/site")[-1]
    if u.endswith("/_pages.html") or u.endswith("_pages.html"): continue
    u = u[:-5]
    urls.append("/" if u == "/index" else u)
bad = []; n = 0
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": vw, "height": 900}, is_mobile=vw < 700, has_touch=vw < 700)
    for u in urls:
        pg = ctx.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append("JS:" + str(e)[:80]))
        pg.on("requestfailed", lambda r: errs.append("REQ:" + r.url[-60:]))
        try:
            pg.goto("http://localhost:4361" + u, wait_until="load", timeout=20000)
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(120)
            ovf = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            broken = pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.currentSrc&&!i.currentSrc.startsWith('data:')).map(i=>i.currentSrc.slice(-50))")
            if errs or ovf > 0 or broken: bad.append((u, ovf, broken[:2], errs[:2]))
        except Exception as e:
            bad.append((u, "ERR", str(e)[:80], []))
        pg.close(); n += 1
    b.close()
print("pages", n, "problems", len(bad))
for x in bad[:25]: print(x)
