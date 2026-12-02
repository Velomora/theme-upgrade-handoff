from playwright.sync_api import sync_playwright
from PIL import Image
files=[]
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh in ((844, 390), (667, 375)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.goto("http://localhost:4361/", wait_until="load")
        pg.add_style_tag(content=".sk-lay-toggle{display:none !important}")
        pg.wait_for_timeout(900)
        f=f"_shots/resp/land_{vw}x{vh}.jpg"; pg.screenshot(path=f, type="jpeg", quality=80); files.append(f)
        print(vw, vh, pg.evaluate("[document.documentElement.scrollWidth-innerWidth, Math.round(document.querySelector('.vm-hero').getBoundingClientRect().height), getComputedStyle(document.querySelector('.vm-hero__media img')).objectPosition, document.querySelector('.vm-hero__media img').currentSrc.split('/').pop()]"))
        ctx.close()
    b.close()
ims=[Image.open(f) for f in files]; W=sum(i.size[0] for i in ims)+10; H=max(i.size[1] for i in ims)
s=Image.new("RGB",(W,H),(200,40,40)); x=0
for i in ims: s.paste(i,(x,0)); x+=i.size[0]+10
s.save("_shots/resp/land_sheet.jpg",quality=82)
