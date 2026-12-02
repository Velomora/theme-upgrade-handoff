"""Header + hero dock on phones, plus hover/tap checks. python -X utf8 dock_shot.py"""
from playwright.sync_api import sync_playwright
from PIL import Image
import json
files = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((390, 844), (360, 740), (820, 1180)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.goto("http://localhost:4361/", wait_until="load")
        pg.add_style_tag(content=".sk-lay-toggle{display:none !important}")
        pg.wait_for_timeout(1000)
        m = pg.evaluate("""() => { const r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.right)]; };
          const logo = document.querySelector('.vm-header__logo img'), ic = [...document.querySelectorAll('.vm-header__actions svg')].map(e => Math.round((e.getBoundingClientRect().left + e.getBoundingClientRect().right) / 2));
          const lb = logo.getBoundingClientRect();
          const btn = [...document.querySelectorAll('.vm-hero__ctas .vm-btn')].map(e => { const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.width), Math.round(b.height)]; });
          const chips = [...document.querySelectorAll('.vm-hero__chip')].map(e => { const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.width)]; });
          return { vw: innerWidth, logoCentre: Math.round((lb.left + lb.right) / 2), iconCentres: ic, burger: r(document.querySelector('.vm-header__burger svg')), btn, chips, overflow: document.documentElement.scrollWidth - innerWidth }; }""")
        print(vw, json.dumps(m))
        f = f"_shots/resp/dock_{vw}.jpg"; pg.screenshot(path=f, type="jpeg", quality=82); files.append(f)
        ctx.close()
    b.close()
ims = [Image.open(f) for f in files]; H = max(i.size[1] for i in ims); W = sum(i.size[0] for i in ims) + 10 * 2
s = Image.new("RGB", (W, H), (200, 40, 40)); x = 0
for i in ims: s.paste(i, (x, 0)); x += i.size[0] + 10
s.save("_shots/resp/dock_sheet.jpg", quality=82)
