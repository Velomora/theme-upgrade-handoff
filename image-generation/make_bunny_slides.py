"""Bunny Ups gallery: size the generated photos to 1400x1750 (4:5) and draw the callouts (hairline leaders + tags with the product's own claims) in HTML. No AI text.
Tag = (text, side 'l'|'r', top y, target (x, y) or None for a caption, anchor '' | 'top' | 'bottom'). python -X utf8 make_bunny_slides.py"""
from PIL import Image
import base64, io, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
OUT = H.parent.parent / "PDP-image-plan" / "bunny-ups"
S = 1400 / 1611.0

def pt(x, y): return (round(x * S), round(y * S))

def overlay(src, tags, name):
    im = Image.open(H / "out" / src).convert("RGB").resize((1400, 1750), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=94); b64 = base64.b64encode(buf.getvalue()).decode()
    items = ""
    for t in tags:
        text, side, y, target = t[:4]; anchor = t[4] if len(t) > 4 else ""
        px, py = target if target else ("", "")
        items += f'<div class="tag {side}" style="{"left:64px" if side=="l" else "right:64px"};top:{y}px" data-px="{px}" data-py="{py}" data-side="{side}" data-anchor="{anchor}">{text}</div>'
    html = f"""<html><head><style>
@font-face{{font-family:Inter;src:url(http://localhost:4361/assets/fonts/inter-latin.woff2);font-weight:400 700}}
body{{margin:0}}#f{{position:relative;width:1400px;height:1750px;overflow:hidden}}
#f img{{position:absolute;inset:0;width:1400px;height:1750px}}svg{{position:absolute;inset:0}}
.tag{{position:absolute;display:flex;align-items:center;gap:12px;padding:15px 20px;background:rgba(250,248,244,.96);color:#2a2829;font:600 21px/1 Inter,sans-serif;letter-spacing:.13em;text-transform:uppercase;white-space:nowrap}}
.tag::before{{content:"";width:9px;height:9px;background:#6a1228;flex:none}}
</style></head><body><div id="f"><img src="data:image/jpeg;base64,{b64}"><svg id="s" width="1400" height="1750"></svg>{items}</div>
<script>
const s=document.getElementById('s');let o='';
document.querySelectorAll('.tag').forEach(t=>{{
 if(t.dataset.px==='')return;
 const r=t.getBoundingClientRect(),px=+t.dataset.px,py=+t.dataset.py,side=t.dataset.side,an=t.dataset.anchor;
 let ax=side==='l'?r.right:r.left,ay=r.top+r.height/2,pts;
 if(an==='top'){{ax=r.left+r.width/2;ay=r.top;pts=ax+','+ay+' '+px+','+py;}}
 else if(an==='bottom'){{ax=r.left+r.width/2;ay=r.bottom;pts=ax+','+ay+' '+px+','+py;}}
 else if(an==='straight'){{pts=ax+','+ay+' '+px+','+py;}}
 else{{const bx=side==='l'?ax+56:ax-56;pts=ax+','+ay+' '+bx+','+ay+' '+px+','+py;}}
 o+='<polyline points="'+pts+'" fill="none" stroke="rgba(42,40,41,.28)" stroke-width="5"/>';
 o+='<polyline points="'+pts+'" fill="none" stroke="#faf8f4" stroke-width="2.2"/>';
 o+='<circle cx="'+px+'" cy="'+py+'" r="9" fill="#faf8f4" stroke="#2a2829" stroke-width="2"/>';}});
s.innerHTML=o;
</script></body></html>"""
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        pg = b.new_page(viewport={"width": 1400, "height": 1750}); pg.set_content(html); pg.wait_for_timeout(900)
        pg.locator("#f").screenshot(path=str(OUT / name), type="jpeg", quality=92); b.close()

def plain(src, name):
    Image.open(H / "out" / src).convert("RGB").resize((1400, 1750), Image.LANCZOS).save(OUT / name, quality=92)

plain("bunny_front_3.png", "01_front-full-length.jpg")
plain("bunny_close_0.png", "02_closeup.jpg")
overlay("bunny_lift_0.png", [("Press the ears up and outward to lift", "l", 1560, None)], "03_lift-demo.jpg")
overlay("bunny_close_0.png", [
    ("Push-up rabbit ear", "r", 760, pt(1040, 1010), "straight"),
    ("Ultra-thin 0.02 inch edge", "l", 1330, (476, 1105), "top"),
    ("Soft fabric, keeps you comfy", "r", 1330, pt(1060, 1180), "top"),
], "04_detail-closeup.jpg")
overlay("bunny_prod_1.png", [
    ("Breathable heart-shaped hole", "r", 150, pt(686, 720), "bottom"),
    ("Push-up lift rabbit ears design", "r", 700, pt(1300, 1060), "bottom"),
    ("Soft fabric, keeps you comfy", "l", 1500, pt(960, 1280), "top"),
], "05_detail-product.jpg")
names = ["01_front-full-length.jpg", "02_closeup.jpg", "03_lift-demo.jpg", "04_detail-closeup.jpg", "05_detail-product.jpg"]
ims = [Image.open(OUT / n).resize((420, 525)) for n in names]
sh = Image.new("RGB", (420 * 3 + 40, 525 * 2 + 30), "#faf8f4")
for k, i in enumerate(ims): sh.paste(i, (10 + (k % 3) * 430, 10 + (k // 3) * 535))
sh.save(OUT / "_overview.jpg", quality=88); print("done")
