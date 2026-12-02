"""Marketplace band: infinite slider + fixed colour box. Samples frames over time at desktop and phone widths. python -X utf8 mkt_probe.py"""
from playwright.sync_api import sync_playwright
from PIL import Image
import json

res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh in (("d", 1440, 900), ("w", 2560, 1200), ("m", 390, 844)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load")
        pg.wait_for_timeout(900)
        pg.add_style_tag(content="html{scroll-behavior:auto !important}")
        # the band can sit anywhere on the page (order is editable): scroll its strip to the lower middle of the screen
        for _ in range(3):
            pg.evaluate("(()=>{const e=document.querySelector('.vm-logostrip--band .vm-logostrip__viewport'); window.scrollTo(0, e.getBoundingClientRect().top+scrollY-innerHeight*0.55)})()")
            pg.wait_for_timeout(450)
        info = pg.evaluate("""() => {
          const vp = document.querySelector('.vm-logostrip--band .vm-logostrip__viewport');
          const win = vp.querySelector('.sk-mkt-win'); const tr = vp.querySelector(':scope>.vm-logostrip__track');
          const r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.right), Math.round(b.top), Math.round(b.bottom)]; };
          return { slide: vp.classList.contains('sk-slide'), vp: r(vp), win: r(win), groups: tr.children.length, trackW: Math.round(tr.getBoundingClientRect().width), vpW: vp.clientWidth,
                   logos: tr.querySelectorAll('.vm-logostrip__logo').length, over: document.documentElement.scrollWidth - innerWidth };
        }""")
        shots = []
        for k in range(4):
            vpbox = pg.evaluate("(()=>{const b=document.querySelector('.vm-logostrip--band .vm-logostrip__viewport').getBoundingClientRect(); return [b.left,b.top,b.width,b.height]})()")
            f = f"_shots/mkt_{name}_{k}.jpg"
            pg.screenshot(path=f, type="jpeg", quality=82, clip={"x": 0, "y": max(0, vpbox[1] - 30), "width": vw, "height": vpbox[3] + 60})
            shots.append(f)
            pg.wait_for_timeout(1700)
        # position of the window never changes; strip moves
        info["win_after"] = pg.evaluate("(()=>{const b=document.querySelector('.sk-mkt-win').getBoundingClientRect(); return [Math.round(b.left),Math.round(b.right)]})()")
        info["x_moved"] = pg.evaluate("document.querySelector(':scope .vm-logostrip--band .vm-logostrip__viewport>.vm-logostrip__track').style.transform")
        res[name] = info
        ims = [Image.open(f) for f in shots]
        W = ims[0].size[0]; H = sum(i.size[1] for i in ims) + 8 * (len(ims) - 1)
        s = Image.new("RGB", (W, H), (255, 255, 255)); y = 0
        for i in ims:
            s.paste(i, (0, y)); y += i.size[1] + 8
        s.save(f"_shots/mkt_{name}_sheet.jpg", quality=84)
        pg.close()
    b.close()
print(json.dumps(res, indent=1))
