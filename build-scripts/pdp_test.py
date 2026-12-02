"""Functional test of the product page. Desktop: stacked photos scrolled by the page, counter follows, click opens the enlarged view, buy box pinned and scrollable inside, buy now, sticky bar.
Phone/tablet: swipeable slider, counter, thumbnails. python -X utf8 pdp_test.py [handle]"""
from playwright.sync_api import sync_playwright
import sys, json
H = sys.argv[1] if len(sys.argv) > 1 else "strapless-adhesive-bra"
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    # ---- desktop ----
    pg = b.new_page(viewport={"width": 1366, "height": 768})
    errs = []
    pg.on("console", lambda m: errs.append(m.text[:120]) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("PAGEERR " + str(e)[:120]))
    pg.goto(f"http://localhost:4361/products/{H}", wait_until="load")
    pg.add_style_tag(content=".sk-lay-toggle{display:none !important} html{scroll-behavior:auto !important}"); pg.wait_for_timeout(900)
    n = pg.locator("[data-vm-slide]").count()
    res["desktop slides"] = n
    res["desktop stacked"] = pg.evaluate("(()=>{const s=[...document.querySelectorAll('[data-vm-slide]')].map(e=>e.getBoundingClientRect());return s.length<2||s[1].top>s[0].bottom-2&&Math.abs(s[1].left-s[0].left)<2})()")
    res["counter at top"] = pg.inner_text(".sk-gcount")
    pg.evaluate("document.querySelectorAll('[data-vm-slide]')[2].scrollIntoView({block:'center'})"); pg.wait_for_timeout(500)
    res["counter on 3rd photo"] = pg.inner_text(".sk-gcount")
    box = pg.locator("[data-vm-slide]").nth(2).bounding_box()
    pg.mouse.click(box["x"] + box["width"] / 2, min(max(box["y"] + 200, 200), 600)); pg.wait_for_timeout(600)
    res["click opens enlarged view"] = not pg.evaluate("document.getElementById('VmLightbox').hidden")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    pg.evaluate("window.scrollTo(0,1500)"); pg.wait_for_timeout(500)
    res["buy box pinned (top, bottom in screen)"] = pg.evaluate("(()=>{const r=document.querySelector('.vm-buy').getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom),innerHeight]})()")
    res["add to cart visible while photos scroll"] = pg.evaluate("(()=>{const r=document.querySelector('.vm-buy [data-vm-atc-btn]').getBoundingClientRect();return r.top>0&&r.bottom<innerHeight})()")
    pg.evaluate("document.querySelector('.vm-buy').scrollTo(0,99999)"); pg.wait_for_timeout(300)
    res["end of buy box reachable"] = pg.evaluate("(()=>{const e=document.querySelector('.vm-buy');return Math.abs(e.scrollTop+e.clientHeight-e.scrollHeight)<3})()")
    pg.evaluate("document.querySelector('.vm-buy').scrollTo(0,0)"); pg.wait_for_timeout(200)
    res["sticky bar shown"] = pg.evaluate("document.querySelector('.vm-sticky-atc').classList.contains('sk-in')")
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(700)
    res["sticky bar hidden at top"] = not pg.evaluate("document.querySelector('.vm-sticky-atc').classList.contains('sk-in')")
    lab = lambda: pg.inner_text("[data-vm-option-value]")
    res["size start"] = lab()
    if pg.locator(".vm-buy .vm-option__btn, .vm-buy [data-vm-option-btn]").count() > 1:
        pg.locator(".vm-buy .vm-option__btn, .vm-buy [data-vm-option-btn]").nth(1).click(); pg.wait_for_timeout(250); res["size after click"] = lab()
    pg.evaluate("document.querySelector('.vm-buynow').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    pg.click(".vm-buynow"); pg.wait_for_timeout(700)
    res["buy now -> cart open"] = pg.evaluate("document.querySelector('.vm-drawer')?.classList.contains('is-open')")
    res["cart text"] = (pg.evaluate("document.querySelector('.vm-drawer')?.innerText || ''")[:80]).replace("\n", " | ")
    pg.close()
    # ---- phone ----
    ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.goto(f"http://localhost:4361/products/{H}", wait_until="load")
    pg.add_style_tag(content=".sk-lay-toggle,.vm-sticky-atc{display:none !important}"); pg.wait_for_timeout(700)
    res["phone counter start"] = pg.inner_text(".sk-gcount")
    pg.evaluate("document.querySelector('[data-vm-gallery-track]').scrollTo({left:390*2})"); pg.wait_for_timeout(700)
    res["phone counter after swipe to 3"] = pg.inner_text(".sk-gcount")
    nt = pg.locator("[data-vm-thumb]").count(); k = min(4, nt - 1)
    pg.locator("[data-vm-thumb]").nth(k).tap(); pg.wait_for_timeout(900)
    res[f"phone counter after thumb {k + 1}"] = pg.inner_text(".sk-gcount")
    res["phone arrows hidden"] = pg.evaluate("getComputedStyle(document.querySelector('.vm-gallery__arrows')).display") == "none"
    res["phone overflow"] = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
    res["errors"] = errs[:5]
    print(json.dumps(res, ensure_ascii=False, indent=1))
    b.close()
