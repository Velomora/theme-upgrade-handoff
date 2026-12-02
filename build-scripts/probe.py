"""python -I -X utf8 probe.py <path> [width] : list elements that stick out to the right"""
import sys
from playwright.sync_api import sync_playwright
path = sys.argv[1]
w = int(sys.argv[2]) if len(sys.argv) > 2 else 1440
js = """
() => {
  const W = window.innerWidth; const out = [];
  document.querySelectorAll('body *').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.right > W + 4 && r.width > 0 && !e.closest('.vm-drawer,.vm-dialog-overlay,.vm-search,.vm-header__mobile')) out.push([Math.round(r.right), Math.round(r.width), e.tagName + '.' + (e.className && e.className.baseVal === undefined ? e.className : '').toString().split(' ').slice(0,2).join('.'), (e.parentElement && e.parentElement.className || '').toString().slice(0,40)]);
  });
  out.sort((a,b) => b[0]-a[0]);
  const g = document.querySelector('.vm-pdp__grid');
  return {docW: document.documentElement.scrollWidth, n: out.length, top: out.slice(0,14), grid: g ? getComputedStyle(g).gridTemplateColumns : null};
}
"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": w, "height": 900})
    pg.goto("http://localhost:4361" + path, wait_until="load")
    pg.wait_for_timeout(600)
    r = pg.evaluate(js)
    print(r["docW"], r["n"], r["grid"])
    for t in r["top"]:
        print(t)
    b.close()
