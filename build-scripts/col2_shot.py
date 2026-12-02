from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    pg=b.new_page(viewport={"width":1440,"height":900},reduced_motion="reduce")
    pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(700)
    pg.screenshot(path="_shots/c1.jpg",type="jpeg",quality=80)
    y=pg.evaluate("document.querySelector('.vm-band').getBoundingClientRect().top+scrollY")
    pg.evaluate(f"window.scrollTo(0,{y-70})"); pg.wait_for_timeout(500)
    pg.screenshot(path="_shots/c2.jpg",type="jpeg",quality=80)
    b.close()
ims=[Image.open(f"_shots/c{i}.jpg").resize((960,600)) for i in (1,2)]
s=Image.new('RGB',(960*2+16,600),'white')
for k,im in enumerate(ims): s.paste(im,(k*976,0))
s.save("_shots/c_sheet.jpg",quality=80)
