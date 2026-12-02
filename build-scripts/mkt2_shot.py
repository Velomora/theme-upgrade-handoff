from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    for n,w,h in (('d',1440,900),('m',390,844)):
        pg=b.new_page(viewport={"width":w,"height":h}); pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(500)
        y=pg.evaluate("document.querySelector('.vm-logostrip--band').getBoundingClientRect().top+scrollY")
        pg.evaluate(f"window.scrollTo(0,{y-60})"); pg.wait_for_timeout(2200)
        pg.screenshot(path=f"_shots/mk_{n}.jpg",type="jpeg",quality=80)
        print(n, pg.evaluate("document.documentElement.scrollWidth")); pg.close()
    b.close()
a=Image.open('_shots/mk_d.jpg').resize((1000,625)); m=Image.open('_shots/mk_m.jpg').resize((300,650))
s=Image.new('RGB',(1000+16+300,650),'white'); s.paste(a,(0,0)); s.paste(m,(1016,0)); s.save('_shots/mk_pair.jpg',quality=80)
