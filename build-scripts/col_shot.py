from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    pg=b.new_page(viewport={"width":1440,"height":900},reduced_motion="reduce")
    pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(600)
    pg.screenshot(path="_shots/col1.jpg",type="jpeg",quality=78)
    y=pg.evaluate("document.querySelector('.vm-steps').getBoundingClientRect().top+scrollY")
    pg.evaluate(f"window.scrollTo(0,{y-80})"); pg.wait_for_timeout(500)
    pg.screenshot(path="_shots/col2.jpg",type="jpeg",quality=78)
    pg.goto("http://localhost:4361/products/strapless-adhesive-bra",wait_until="load"); pg.wait_for_timeout(600)
    pg.screenshot(path="_shots/col3.jpg",type="jpeg",quality=78)
    b.close()
ims=[Image.open(f"_shots/col{i}.jpg").resize((720,450)) for i in (1,2,3)]
s=Image.new('RGB',(720*3+20,450),'white')
for k,im in enumerate(ims): s.paste(im,(k*730,0))
s.save("_shots/col_sheet.jpg",quality=78)
