from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    pg=b.new_page(viewport={"width":1440,"height":900},reduced_motion="no-preference")
    pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(600)
    y=pg.evaluate("document.querySelector('.vm-collections').getBoundingClientRect().top+scrollY")
    pg.evaluate(f"window.scrollTo(0,{y-70})"); pg.wait_for_timeout(900)
    pg.screenshot(path="_shots/rev1.jpg",type="jpeg",quality=78)
    pg.locator(".vm-collections__tile").nth(1).hover(); pg.wait_for_timeout(900)
    pg.locator(".vm-collections__tile").nth(2).hover(); pg.wait_for_timeout(100)
    pg.mouse.move(380,400); pg.wait_for_timeout(900)
    pg.screenshot(path="_shots/rev2.jpg",type="jpeg",quality=78)
    b.close()
a=Image.open('_shots/rev1.jpg').resize((960,600)); c=Image.open('_shots/rev2.jpg').resize((960,600))
s=Image.new('RGB',(960*2+16,600),'white'); s.paste(a,(0,0)); s.paste(c,(976,0)); s.save('_shots/rev_sheet.jpg',quality=80)
