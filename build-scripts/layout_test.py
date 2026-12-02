"""End-to-end test of the layout editor: drag a row, arrows, save, rebuild, reload, reset. python -X utf8 layout_test.py"""
from playwright.sync_api import sync_playwright
import json, os, time, re

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = os.path.join(HERE, "section_order.json")
INDEX = os.path.join(os.path.dirname(HERE), "site", "index.html")


def names(pg):
    return pg.eval_on_selector_all(".sk-lay-row .sk-lay-name", "els=>els.map(e=>e.textContent)")


def dom_keys(pg):
    return pg.evaluate("[...document.querySelector('main').children].filter(c=>c.classList.contains('shopify-section')).map(c=>c.id.replace('shopify-section-','').split('__').pop())")


def baked(order_len=10):
    h = open(INDEX, encoding="utf8").read()
    ids = re.findall(r'<div id="shopify-section-template--\d+__([a-z_]+)" class="shopify-section', h)
    return ids[:order_len]


# the test drags sections about and ends with "reset": keep the founder's real saved order safe and put it back afterwards
BACKUP = open(ORDER, encoding="utf8").read() if os.path.exists(ORDER) else None
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errs = []
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto("http://localhost:4361/", wait_until="load")
    pg.wait_for_timeout(800)
    res["toggle_visible"] = pg.is_visible(".sk-lay-toggle")
    res["panel_closed"] = not pg.is_visible(".sk-lay-panel")
    pg.click(".sk-lay-toggle")
    pg.wait_for_timeout(300)
    res["panel_open"] = pg.is_visible(".sk-lay-panel")
    res["rows_before"] = names(pg)
    res["chips"] = pg.locator(".sk-lay-chip").count()
    pg.screenshot(path="_shots/layout_panel.jpg", type="jpeg", quality=80)

    # 1. real drag: "Made with love" (last row) above "New arrivals" (2nd row)
    src = pg.locator(".sk-lay-row", has_text="Made with love")
    dst = pg.locator(".sk-lay-row", has_text="New arrivals")
    src.drag_to(dst, target_position={"x": 120, "y": 4})
    pg.wait_for_timeout(900)
    res["rows_after_drag"] = names(pg)
    res["dom_after_drag"] = dom_keys(pg)
    res["status_after_drag"] = pg.inner_text(".sk-lay-status")
    time.sleep(2.5)  # server rebuilds the page in the background
    res["json_after_drag"] = json.load(open(ORDER, encoding="utf8")) if os.path.exists(ORDER) else None
    res["baked_after_drag"] = baked()

    # 2. arrow: move "Hero" down one step
    pg.locator(".sk-lay-row", has_text="Hero").locator('[data-mv="1"]').click()
    pg.wait_for_timeout(900)
    res["dom_after_arrow"] = dom_keys(pg)

    # 3. chip arrow on the page itself: move "Reviews" up
    pg.locator('.sk-lay-chip[data-id$="__reviews"] [data-mv="-1"]').click(force=True)
    pg.wait_for_timeout(900)
    res["dom_after_chip"] = dom_keys(pg)
    time.sleep(2.5)

    # 4. reload: the saved order must come back, with no editor state
    pg.reload(wait_until="load")
    pg.wait_for_timeout(800)
    res["dom_after_reload"] = dom_keys(pg)
    res["baked_after_reload"] = baked()

    # 5. reset
    pg.click(".sk-lay-toggle")
    pg.wait_for_timeout(300)
    pg.click('[data-act="reset"]')
    pg.wait_for_timeout(900)
    res["dom_after_reset"] = dom_keys(pg)
    time.sleep(2.5)
    res["json_after_reset"] = json.load(open(ORDER, encoding="utf8")) if os.path.exists(ORDER) else None
    res["baked_after_reset"] = baked()
    pg.screenshot(path="_shots/layout_after_reset.jpg", type="jpeg", quality=80)
    res["console_errors"] = errs
    b.close()
if BACKUP is not None:
    open(ORDER, "w", encoding="utf8").write(BACKUP)
    import urllib.request, json as _j
    for page, order in _j.loads(BACKUP).items():   # re-bake the page(s) from the restored order
        req = urllib.request.Request("http://localhost:4361/__layout", data=_j.dumps({"page": page, "order": order}).encode(), headers={"Content-Type": "application/json", "Origin": "http://localhost:4361"})
        urllib.request.urlopen(req).read()
print(json.dumps(res, ensure_ascii=False, indent=1))
