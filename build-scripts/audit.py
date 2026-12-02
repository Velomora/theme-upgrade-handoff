"""Overflow + console-error audit. python -I -X utf8 audit.py [all]"""
import os, sys, json
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(os.path.dirname(HERE), "site")
pages = []
for root, _, files in os.walk(SITE):
    for f in files:
        if f.endswith(".html"):
            p = os.path.relpath(os.path.join(root, f), SITE).replace("\\", "/")
            url = "/" if p == "index.html" else "/" + p[:-5]
            pages.append(url)
pages.sort()
arts = [u for u in pages if u.startswith("/blogs/journal/")]
if "all" not in sys.argv:
    pages = [u for u in pages if not u.startswith("/blogs/journal/")] + arts[:6]
bad = []
errs = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for w in (390, 1440):
        pg = b.new_page(viewport={"width": w, "height": 900})
        msgs = []
        pg.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: msgs.append("PAGEERROR " + str(e)))
        for u in pages:
            del msgs[:]
            try:
                pg.goto("http://localhost:4361" + u, wait_until="load", timeout=20000)
            except Exception as e:
                bad.append((w, u, "load fail"))
                continue
            sw = pg.evaluate("document.documentElement.scrollWidth")
            if sw > w + 2:
                off = pg.evaluate("""() => {const W=innerWidth;let o=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>W+4&&r.width>0&&getComputedStyle(e).position!=='fixed')o.push(e.tagName+'.'+(typeof e.className==='string'?e.className:'').split(' ')[0])});return [...new Set(o)].slice(0,4)}""")
                bad.append((w, u, sw, off))
            real = [m for m in msgs if "favicon" not in m and "ERR_" not in m]
            if real:
                errs[u] = real[:2]
        pg.close()
    b.close()
print("pages checked:", len(pages))
for x in bad:
    print("OVERFLOW", x)
for u, m in list(errs.items())[:10]:
    print("ERR", u, m)
print("overflow:", len(bad), "errors:", len(errs))
