"""Hero check at common desktop sizes: head visible, copy clear of the header, no overflow. python -X utf8 hero_probe.py [tag]"""
from playwright.sync_api import sync_playwright
import json, sys

TAG = sys.argv[1] if len(sys.argv) > 1 else "x"
JS = """() => {
  const r = e => { const b = e.getBoundingClientRect(); return {top: Math.round(b.top), bottom: Math.round(b.bottom), left: Math.round(b.left), right: Math.round(b.right), h: Math.round(b.height)}; };
  const hero = document.querySelector('.vm-hero'), hdr = document.querySelector('.vm-header'), logo = document.querySelector('.vm-header__logo img');
  const eb = document.querySelector('.vm-hero__eyebrow'), img = document.querySelector('.vm-hero__media img');
  const cs = getComputedStyle(img);
  const box = hero.getBoundingClientRect(), nw = img.naturalWidth, nh = img.naturalHeight;
  const scale = Math.max(box.width / nw, box.height / nh);
  const dispH = nh * scale, dispW = nw * scale;
  const oy = (box.height - dispH) * 0.14;           // object-position y = 14%
  const headTopInImg = 243 + 16;                    // px of the 2600x1346 file where her hair starts (243 px headroom added)
  return {
    vw: innerWidth, vh: innerHeight, heroH: Math.round(box.height), heroTop: Math.round(box.top),
    headY: Math.round(oy + headTopInImg * scale),   // where her hair starts inside the hero box
    hdrBottom: Math.round(hdr.getBoundingClientRect().bottom - box.top),
    eyebrowFromHeader: Math.round(eb.getBoundingClientRect().top - hdr.getBoundingClientRect().bottom),
    contentBottomGap: Math.round(box.bottom - document.querySelector('.vm-hero__chips').getBoundingClientRect().bottom),
    overflow: document.documentElement.scrollWidth - innerWidth, objPos: cs.objectPosition,
    logoColour: getComputedStyle(logo).filter,
  };
}"""
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((1280, 720), (1366, 768), (1440, 900), (1536, 864), (1920, 1080), (2560, 1080)):
        pg = b.new_page(viewport={"width": vw, "height": vh})
        pg.goto("http://localhost:4361/", wait_until="load")
        pg.wait_for_timeout(1100)
        out[f"{vw}x{vh}"] = pg.evaluate(JS)
        pg.screenshot(path=f"_shots/hero_{TAG}_{vw}x{vh}.jpg", type="jpeg", quality=78)
        pg.close()
    b.close()
for k, v in out.items():
    print(k, v)
