"""Strapless bra gallery: size the generated photos to 1400x1750 (4:5) and draw the detailing callouts (hairline leaders + tags, the brand's own claims) in HTML. No AI text.
python -X utf8 make_pdp_slides.py"""
from PIL import Image
import base64, io, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
OUT = H.parent.parent / "PDP-image-plan"
S = 1400 / 1611.0     # my reading coordinates were taken on a 1611-wide preview of the 1856-wide originals

def pt(x, y): return (round(x * S), round(y * S))

def overlay(src, tags, name):
    im = Image.open(H / "out" / src).convert("RGB").resize((1400, 1750), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=94); b64 = base64.b64encode(buf.getvalue()).decode()
    items = ""
    for t in tags:
        text, side, y, target = t[:4]
        anchor = t[4] if len(t) > 4 else ""
        px, py = target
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
document.querySelectorAll('.tag').forEach(t=>{{const r=t.getBoundingClientRect(),px=+t.dataset.px,py=+t.dataset.py,side=t.dataset.side;
 let ax=side==='l'?r.right:r.left,ay=r.top+r.height/2,bx=side==='l'?ax+56:ax-56;
 let pts=ax+','+ay+' '+bx+','+ay+' '+px+','+py;
 if(t.dataset.anchor==='top'){{ax=r.left+r.width/2;ay=r.top;pts=ax+','+ay+' '+px+','+py;}}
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

plain("pdp_front_1.png", "01_front-full-length.jpg")
plain("pdp_close_0.png", "02_closeup.jpg")
plain("pdp_side_0.png", "03_side-full-length.jpg")
plain("pdp_back_0.png", "04_back-full-length.jpg")
overlay("pdp_close_0.png", [
    ("3D moulded cup", "l", 760, pt(620, 1190)),
    ("Ultra-thin 0.3 mm edge", "l", 1230, pt(700, 1318)),
    ("Deep V cleavage", "r", 760, pt(880, 1040)),
    ("Strong front clasp", "r", 1230, pt(868, 1236)),
], "05_detail-closeup.jpg")
overlay("pdp_prod_1.png", [
    ("Lycra fabric, not easily deformed", "r", 300, (450, 800)),
    ("Glue-free nipple area", "l", 1480, (485, 1285), "top"),
    ("4-layer adhesive coating", "r", 1480, (1050, 1090), "top"),
], "06_detail-product.jpg")
# overview sheet
names = ["01_front-full-length.jpg", "02_closeup.jpg", "03_side-full-length.jpg", "04_back-full-length.jpg", "05_detail-closeup.jpg", "06_detail-product.jpg"]
ims = [Image.open(OUT / n).resize((420, 525)) for n in names]
sh = Image.new("RGB", (420 * 3 + 40, 525 * 2 + 30), "#faf8f4")
for k, i in enumerate(ims): sh.paste(i, (10 + (k % 3) * 430, 10 + (k // 3) * 535))
sh.save(OUT / "_overview.jpg", quality=88); print("done")
