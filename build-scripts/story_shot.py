"""Check the 'Made with love' statement section: count-up, phone layout, overflow. python -X utf8 story_shot.py"""
from playwright.sync_api import sync_playwright
from PIL import Image
import json

OUT = "_shots"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    res = {}
    for name, vw, vh in (("m", 390, 844), ("d", 1440, 900)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load")
        pg.wait_for_timeout(900)
        pg.add_style_tag(content="html{scroll-behavior:auto !important}")
        # scroll in two steps so lazy images settle, then land on the section
        for _ in range(3):
            y = pg.evaluate("document.querySelector('.sk-story-real').getBoundingClientRect().top+scrollY")
            pg.evaluate(f"window.scrollTo(0,{y}-40)")
            pg.wait_for_timeout(350 if _ < 2 else 250)
        mid = pg.evaluate("[...document.querySelectorAll('.sk-story-real .vm-story__num')].map(e=>e.textContent)")
        pg.screenshot(path=f"{OUT}/story_{name}_a.jpg", type="jpeg", quality=82)
        pg.wait_for_timeout(2300)
        end = pg.evaluate("[...document.querySelectorAll('.sk-story-real .vm-story__num')].map(e=>e.textContent)")
        h = pg.evaluate("document.querySelector('.sk-story-real').getBoundingClientRect().height")
        # screenshot the whole section
        el = pg.query_selector(".sk-story-real")
        el.screenshot(path=f"{OUT}/story_{name}_full.jpg", type="jpeg", quality=82)
        over = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
        res[name] = dict(mid=mid, end=end, section_h=round(h), overflow=over)
        pg.close()
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
