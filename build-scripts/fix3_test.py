"""Functional + visual check for the 3 Dec fixes. python -X utf8 fix3_test.py"""
import json, pathlib
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).parent / "_shots" / "fix3"; out.mkdir(parents=True, exist_ok=True)
BASE = "http://localhost:4361"; res = {}; errs = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh in (("phone", 390, 844), ("tablet", 820, 1180)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(BASE + "/", wait_until="load"); pg.wait_for_timeout(600)
        pg.click(".vm-header__burger"); pg.wait_for_timeout(500)
        pg.click(".vm-header__mobile summary:has-text('Shapewear')"); pg.wait_for_timeout(600)
        pg.screenshot(path=str(out / f"after_{name}_menu_open.png"))
        res[name + "_tile_visible"] = pg.is_visible(".vm-header__mobile details[open] .sk-mega__tile")
        res[name + "_tile_img_ok"] = pg.evaluate("(() => { const i = document.querySelector('.vm-header__mobile details[open] .sk-mega__tile img'); return !!(i && i.naturalWidth > 0); })()")
        res[name + "_link_click"] = None
        # sticky bar
        pg.goto(BASE + "/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(700)
        pg.evaluate("window.scrollTo(0, 2200)"); pg.wait_for_timeout(900)
        res[name + "_sticky_in"] = pg.evaluate("document.querySelector('.vm-sticky-atc').classList.contains('sk-in')")
        res[name + "_buy_now_in_bar"] = pg.evaluate("!!document.querySelector('.vm-sticky-atc .sk-sticky-buy, .vm-sticky-atc [data-sk-buy]')")
        res[name + "_chip_text"] = pg.inner_text(".sk-sticky-opt")
        pg.screenshot(path=str(out / f"after_{name}_sticky.png"))
        pg.click(".sk-sticky-opt"); pg.wait_for_timeout(600)
        res[name + "_sheet_open"] = pg.is_visible(".sk-qs__panel")
        res[name + "_sheet_preselected"] = pg.evaluate("(() => { const b = document.querySelector('.sk-qs__chip.is-on'); return b ? b.getAttribute('data-v') : null; })()")
        pg.screenshot(path=str(out / f"after_{name}_sheet.png"))
        chip = pg.query_selector_all(".sk-qs__chip:not(.is-on)")
        chip[2].click(); pg.wait_for_timeout(300)
        res[name + "_add_label"] = pg.inner_text(".sk-qs__add")
        pg.click(".sk-qs__add"); pg.wait_for_timeout(700)
        res[name + "_drawer_title"] = pg.evaluate("(document.querySelector('.vm-drawer__title')||{}).textContent")
        res[name + "_bag_variant"] = pg.evaluate("(() => { const el = document.querySelector('#VmCartDrawer .vm-drawer__items'); return el ? el.innerText.slice(0,120).split(String.fromCharCode(10)).join(' | ') : ''; })()")
        ctx.close()
    # plain add to cart from the bar on a product with default selection
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.goto(BASE + "/products/boob-tapes", wait_until="load"); pg.wait_for_timeout(700)
    pg.evaluate("window.scrollTo(0, 2200)"); pg.wait_for_timeout(900)
    pg.click(".sk-sticky-add"); pg.wait_for_timeout(800)
    res["bar_add_drawer"] = pg.evaluate("(document.querySelector('.vm-drawer__title')||{}).textContent")
    ctx.close()
    b.close()
res["errors"] = errs[:6]
print(json.dumps(res, indent=1, ensure_ascii=False))
