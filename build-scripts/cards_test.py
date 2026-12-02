"""Product card behaviours: slider arrows, colour dots, quick shop, cart drawer recommendations. python -X utf8 cards_test.py"""
from playwright.sync_api import sync_playwright
import json
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name, vw, vh, mob in (("desk", 1440, 900, False), ("phone", 390, 844, True)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob)
        pg = ctx.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("http://localhost:4361/collections/all", wait_until="load"); pg.wait_for_timeout(700)
        pg.add_style_tag(content=".sk-lay-toggle{display:none !important} html{scroll-behavior:auto !important}")
        r = {}
        cards = pg.query_selector_all(".vm-pcard")
        r["cards"] = len(cards)
        r["all_first_are_card_photos"] = pg.evaluate("[...document.querySelectorAll('.vm-pcard .sk-cs__slide:first-child img')].every(i=>i.getAttribute('src').indexOf('/assets/img/card/')>-1)")
        r["media_ratio_ok"] = pg.evaluate("[...document.querySelectorAll('.vm-pcard__media')].every(m=>{const b=m.getBoundingClientRect();return Math.abs(b.width/b.height-0.8)<0.01})")
        # slider arrow (desktop: hover then click; phone: swipe via scroll)
        c0 = cards[0]; c0.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
        before = pg.evaluate("document.querySelector('.vm-pcard .sk-cs__track').scrollLeft")
        if not mob:
            c0.hover(); pg.wait_for_timeout(250)
            pg.click(".vm-pcard .sk-cs__next", force=True)
        else:
            pg.evaluate("document.querySelector('.vm-pcard .sk-cs__track').scrollBy({left:document.querySelector('.vm-pcard .sk-cs__track').clientWidth})")
        pg.wait_for_timeout(700)
        r["slider_moved"] = pg.evaluate("document.querySelector('.vm-pcard .sk-cs__track').scrollLeft") > before + 5
        # colour dot: legging card (brown)
        leg = pg.query_selector('.vm-pcard[data-sk-h="one-seam-shaping-fleece-legging-brown-color"]')
        leg.scroll_into_view_if_needed(); pg.wait_for_timeout(200)
        f0 = leg.query_selector(".sk-cs__slide img").get_attribute("src")
        dots = leg.query_selector_all(".sk-sw"); r["legging_dots"] = len(dots)
        leg.query_selector(".sk-sw[data-c='Brown']").click(force=True); pg.wait_for_timeout(300)
        f1 = leg.query_selector(".sk-cs__slide img").get_attribute("src")
        r["colour_dot_changes_photo"] = (f0 != f1)
        r["colour_selected"] = leg.get_attribute("data-sk-colour")
        # quick shop
        leg.hover() if not mob else None
        leg.query_selector(".vm-pcard__add .vm-btn, .vm-pcard__add button").click(force=True); pg.wait_for_timeout(500)
        qs = pg.query_selector(".sk-qs__panel"); r["quick_shop_open"] = bool(qs)
        r["quick_options"] = pg.evaluate("[...document.querySelectorAll('.sk-qs__opt')].map(o=>o.dataset.n+':'+o.querySelectorAll('.sk-qs__chip').length)")
        r["add_label_before"] = pg.inner_text(".sk-qs__add")
        pg.screenshot(path=f"_shots/resp/qs_{name}.jpg", type="jpeg", quality=70)
        pg.click(".sk-qs__opt[data-n='Size'] .sk-qs__chip >> nth=2"); pg.wait_for_timeout(200)
        r["add_label_after"] = pg.inner_text(".sk-qs__add"); r["add_enabled"] = pg.is_enabled(".sk-qs__add")
        pg.click(".sk-qs__add"); pg.wait_for_timeout(700)
        r["drawer_open"] = pg.evaluate("document.getElementById('VmCartDrawer').classList.contains('is-open')")
        r["drawer_title"] = pg.inner_text(".vm-drawer__title")
        r["bag_variant"] = pg.evaluate("(document.querySelector('.vm-drawer__itemmeta')||{}).textContent")
        r["recs"] = pg.evaluate("[...document.querySelectorAll('.sk-recs__name')].map(a=>a.textContent.trim().slice(0,32))")
        r["checkout_enabled"] = pg.evaluate("!document.querySelector('.vm-drawer__foot button[name=checkout]').disabled")
        pg.screenshot(path=f"_shots/resp/drawer2_{name}.jpg", type="jpeg", quality=70)
        # add a recommended product through the sheet from the drawer
        pg.click(".sk-recs__add >> nth=0"); pg.wait_for_timeout(500)
        r["rec_sheet_over_drawer"] = bool(pg.query_selector(".sk-qs__panel"))
        r["errors"] = errs
        res[name] = r
        ctx.close()
    b.close()
print(json.dumps(res, indent=1))
