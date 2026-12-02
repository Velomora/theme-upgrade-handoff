"""Footer + header dropdowns snapshots. python -X utf8 ftr_dd_shot.py TAG"""
from playwright.sync_api import sync_playwright
from PIL import Image
import sys, json
TAG = sys.argv[1] if len(sys.argv) > 1 else "a"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900}); pg.goto("http://localhost:4361/", wait_until="load")
    pg.add_style_tag(content=".sk-lay-toggle{display:none !important} html{scroll-behavior:auto !important}"); pg.wait_for_timeout(900)
    info = pg.evaluate("""() => [...document.querySelectorAll('.vm-header__nav>.vm-header__item')].map(it => { const a = it.querySelector('.vm-header__link'); const d = it.querySelector('.vm-header__dropdown'); return [a.textContent.trim().replace(/\s+/g, ' '), d ? [...d.querySelectorAll('a')].map(x => x.textContent.trim().replace(/\s+/g, ' ').slice(0, 30)) : null, d ? !!d.querySelector('img') : null, d && d.querySelector('img') ? d.querySelector('img').src.slice(0, 40) : null]; })""")
    print(json.dumps(info, ensure_ascii=False))
    files = []
    for k, label in enumerate(["Stick-On", "Shapewear", "Nipple", "Body Tape", "Kits", "Resources"]):
        pg.evaluate("window.scrollTo(0,0)"); pg.mouse.move(700, 600); pg.wait_for_timeout(150)
        el = pg.locator(".vm-header__nav .vm-header__link", has_text=label).first
        el.hover(); pg.wait_for_timeout(450)
        f = f"_shots/resp/dd_{TAG}_{k}.jpg"
        pg.screenshot(path=f, type="jpeg", quality=80, clip={"x": 0, "y": 0, "width": 1440, "height": 520}); files.append(f)
    pg.mouse.move(700, 700)
    pg.evaluate("document.querySelector('footer').scrollIntoView({block:'start'})"); pg.wait_for_timeout(1700)
    pg.screenshot(path=f"_shots/resp/ftr_{TAG}_1440.jpg", type="jpeg", quality=80)
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(1500)
    pg.screenshot(path=f"_shots/resp/ftr_{TAG}_1440_end.jpg", type="jpeg", quality=80)
    pg.close()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pm = ctx.new_page(); pm.goto("http://localhost:4361/", wait_until="load"); pm.add_style_tag(content=".sk-lay-toggle{display:none !important} html{scroll-behavior:auto !important}"); pm.wait_for_timeout(900)
    pm.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pm.wait_for_timeout(1800)
    ft = pm.query_selector("footer"); ft.screenshot(path=f"_shots/resp/ftr_{TAG}_390.jpg", type="jpeg", quality=78)
    b.close()
# dropdown sheet 3x2
ims = [Image.open(f).resize((720, 260)) for f in files]
s = Image.new("RGB", (720 * 2 + 8, 260 * 3 + 16), (200, 40, 40))
for i, im in enumerate(ims): s.paste(im, ((i % 2) * 728, (i // 2) * 268))
s.save(f"_shots/resp/dd_{TAG}_sheet.jpg", quality=82)
