from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    files = []
    for name, vw, vh in (("m", 390, 844), ("t", 820, 1180)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load"); pg.wait_for_timeout(1000)
        pg.screenshot(path=f"_shots/hero_{name}.jpg", type="jpeg", quality=80)
        print(name, pg.evaluate("[document.querySelector('.vm-hero').getBoundingClientRect().height, document.documentElement.scrollWidth-innerWidth, getComputedStyle(document.querySelector('.vm-hero__media img')).objectPosition]"))
        files.append(f"_shots/hero_{name}.jpg"); pg.close()
    b.close()
ims = [Image.open(f) for f in files]
H = max(i.size[1] for i in ims)
s = Image.new("RGB", (sum(i.size[0] for i in ims) + 16, H), "white")
x = 0
for i in ims:
    s.paste(i, (x, 0)); x += i.size[0] + 16
s.save("_shots/hero_mt.jpg", quality=82)
