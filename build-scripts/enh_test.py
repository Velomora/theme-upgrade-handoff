from playwright.sync_api import sync_playwright
from PIL import Image
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "favicon" not in m.text else None)
    pg.goto("http://localhost:4361/", wait_until="load")
    pg.wait_for_timeout(600)
    # 1 hero
    pg.screenshot(path="_shots/e1.jpg", type="jpeg", quality=70)
    # 2 mega menu
    pg.hover("a.vm-header__link:has-text('Stick-On')")
    pg.wait_for_timeout(500)
    pg.screenshot(path="_shots/e2.jpg", type="jpeg", quality=70, clip={"x": 0, "y": 0, "width": 1440, "height": 520})
    # 3 quick add popover
    pg.evaluate("window.scrollTo(0, 780)")
    pg.wait_for_timeout(500)
    card = pg.locator(".vm-pcard").first
    card.hover()
    pg.wait_for_timeout(500)
    card.locator(".vm-pcard__add button").click()
    pg.wait_for_timeout(500)
    box = pg.locator(".vm-product-grid").bounding_box()
    pg.screenshot(path="_shots/e3.jpg", type="jpeg", quality=70)
    # choose a size -> drawer
    pg.locator(".sk-quick__opt").nth(2).click()
    pg.wait_for_timeout(600)
    pg.screenshot(path="_shots/e4.jpg", type="jpeg", quality=70)
    print("cart count:", pg.evaluate("document.querySelector('.vm-header__count').textContent"))
    # pdp
    pg.goto("http://localhost:4361/products/strapless-adhesive-bra", wait_until="load")
    pg.wait_for_timeout(600)
    pg.mouse.move(300, 400)
    pg.wait_for_timeout(500)
    print("progress:", pg.evaluate("document.querySelector('.sk-progress span').style.width"),
          "| zoom class:", pg.evaluate("document.querySelector('.vm-gallery__stage').classList.contains('sk-zooming')"),
          "| sticky:", pg.evaluate("document.querySelector('.sk-sticky-opt').textContent"))
    pg.screenshot(path="_shots/e5.jpg", type="jpeg", quality=70)
    b.close()
print("errors:", errs[:5])
ims = [Image.open(f"_shots/e{i}.jpg") for i in (1, 2, 3, 4, 5)]
W = 720
ims = [im.resize((W, int(im.height * W / im.width))) for im in ims]
H = max(i.height for i in ims)
sheet = Image.new("RGB", (W * 3 + 20, H * 2 + 10), "white")
for k, im in enumerate(ims):
    sheet.paste(im, ((k % 3) * (W + 10), (k // 3) * (H + 10)))
sheet.save("_shots/enh_sheet.jpg", quality=72)
print(sheet.size)
