from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    for tag,sel in (('sig','.vm-signature'),('band','.vm-band')):
        pg=b.new_page(viewport={"width":1440,"height":900},reduced_motion="reduce"); pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(600)
        y=pg.evaluate(f"document.querySelector('{sel}').getBoundingClientRect().top+scrollY")
        pg.evaluate(f"window.scrollTo(0,{y-60})"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"_shots/{tag}_d.jpg",type="jpeg",quality=78); pg.close()
    pg=b.new_page(viewport={"width":390,"height":844},reduced_motion="reduce"); pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(600)
    y=pg.evaluate("document.querySelector('.vm-signature').getBoundingClientRect().top+scrollY")
    pg.evaluate(f"window.scrollTo(0,{y-60})"); pg.wait_for_timeout(500); pg.screenshot(path="_shots/sig_m.jpg",type="jpeg",quality=78)
    b.close()
a=Image.open('_shots/sig_d.jpg').resize((960,600)); c=Image.open('_shots/band_d.jpg').resize((960,600)); m=Image.open('_shots/sig_m.jpg').resize((290,628))
s=Image.new('RGB',(960*2+290+32,628),'white'); s.paste(a,(0,0)); s.paste(c,(976,0)); s.paste(m,(1952,0)); s.save('_shots/sig_sheet.jpg',quality=80)
