"""Reference screenshots of the finished design (desktop 1440 and phone 390) for the 'live visual preview' artifact prompt.
Needs the preview server on http://localhost:4361. python -X utf8 make_visual_pack.py <output_dir>"""
import io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
B = "http://localhost:4361"


def save(pg, name, full=False, clip=None):
    png = pg.screenshot(full_page=full, clip=clip)
    im = Image.open(io.BytesIO(png)).convert("RGB")
    im.save(OUT / name, "JPEG", quality=82, optimize=True, progressive=True)
    print(name, im.size)


def pick_options(pg):
    for box in pg.query_selector_all(".sk-qs__opt"):
        if not box.query_selector(".sk-qs__chip.is-on"):
            chips = box.query_selector_all(".sk-qs__chip")
            if chips:
                chips[min(1, len(chips) - 1)].click(); pg.wait_for_timeout(150)


with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    # ---------------- desktop 1440 x 900
    pg = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pg.goto(B + "/", wait_until="load"); pg.wait_for_timeout(1200)
    save(pg, "d01-home-top.jpg")
    pg.evaluate("window.scrollTo(0, 1000)"); pg.wait_for_timeout(900)
    save(pg, "d02-home-new-arrivals.jpg")
    pg.goto(B + "/collections/all", wait_until="load"); pg.wait_for_timeout(900)
    pg.evaluate("window.scrollTo(0, 240)"); pg.wait_for_timeout(400)
    pg.hover(".vm-pcard__media"); pg.wait_for_timeout(500)
    save(pg, "d03-collection-cards.jpg")
    # quick shop + cart drawer
    pg.click(".vm-pcard__add .vm-btn"); pg.wait_for_selector(".sk-qs__panel"); pg.wait_for_timeout(500)
    save(pg, "d07-quick-shop.jpg")
    pick_options(pg)
    pg.click(".sk-qs__add"); pg.wait_for_timeout(900)
    save(pg, "d09-cart-drawer.jpg")
    # dropdown
    pg = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pg.goto(B + "/collections/all", wait_until="load"); pg.wait_for_timeout(700)
    pg.hover("header >> text=Shapewear"); pg.wait_for_timeout(700)
    save(pg, "d08-desktop-dropdown.jpg", clip={"x": 0, "y": 0, "width": 1440, "height": 560})
    # product page
    pg.goto(B + "/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(1000)
    save(pg, "d05-product-top.jpg")
    pg.evaluate("document.querySelector('.vm-buy').scrollTo(0, 99999)"); pg.wait_for_timeout(500)
    save(pg, "d06-product-buybox-tabs.jpg")
    # ---------------- phone 390 x 844
    ph = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1, is_mobile=True, has_touch=True).new_page()
    ph.goto(B + "/", wait_until="load"); ph.wait_for_timeout(1200)
    save(ph, "p01-home-top.jpg")
    ph.click(".vm-header__burger"); ph.wait_for_timeout(500)
    ph.click(".vm-header__mobile summary:has-text('Shapewear')"); ph.wait_for_timeout(700)
    save(ph, "p07-burger-menu.jpg")
    ph.goto(B + "/collections/all", wait_until="load"); ph.wait_for_timeout(900)
    ph.evaluate("window.scrollTo(0, 330)"); ph.wait_for_timeout(500)
    save(ph, "p02-collection-cards.jpg")
    ph.goto(B + "/products/strapless-adhesive-bra", wait_until="load"); ph.wait_for_timeout(1000)
    ph.evaluate("window.scrollTo(0, 560)"); ph.wait_for_timeout(500)
    save(ph, "p03-product-top.jpg")
    ph.evaluate("window.scrollTo(0, 2300)"); ph.wait_for_timeout(900)
    save(ph, "p05-product-sticky-bar.jpg")
    ph.click(".sk-sticky-opt"); ph.wait_for_selector(".sk-qs__panel"); ph.wait_for_timeout(500)
    save(ph, "p06-option-sheet.jpg")
    b.close()
