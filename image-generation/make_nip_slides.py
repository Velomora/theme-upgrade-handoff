"""Medical-grade nipple cover gallery: size the generated photos to 1400x1750 (4:5) and draw the callouts (hairline leaders + tags with the product's own claims) in HTML. No AI text.
Tag = (text, side 'l'|'r', top y, target (x, y) or None for a caption, anchor '' | 'top' | 'bottom'). python -X utf8 make_bunny_slides.py"""
from PIL import Image
import base64, io, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
OUT = H.parent.parent / "PDP-image-plan" / "nipple-cover"
S = 1400 / 1611.0

def fit45(im):
    w, h = im.size
    if abs(w / h - 0.8) < 0.02: return im
    nh = round(w * 1.25)
    return im.crop((0, 0, w, min(h, nh))) if nh <= h else im.crop((0, 0, round(h * 0.8), h))

def pt(x, y): return (round(x * S), round(y * S))

def overlay(src, tags, name):
    im = fit45(Image.open(src if pathlib.Path(src).is_absolute() else H / "out" / src).convert("RGB")).resize((1400, 1750), Image.LANCZOS)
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
    fit45(Image.open(src if pathlib.Path(src).is_absolute() else H / "out" / src).convert("RGB")).resize((1400, 1750), Image.LANCZOS).save(OUT / name, quality=92)

IMG = "C:/Users/HP/Downloads/Velomora GST Report Apr-Sep 2026/Velomora-Skeleton/site/assets/img"
overlay("nip2_front_0.png", [("Nothing shows under thin fabric", "l", 1560, None)], "04_front-full-length.jpg")
plain(IMG + "/card-covers.jpg", "01_model-covers.jpg")
overlay(IMG + "/card-covers-detail.jpg", [("Seamless coverage, grippy not sticky", "l", 1560, None)], "02_closeup-seamless.jpg")
overlay(IMG + "/tile-covers.jpg", [("Nude and Caramel shades", "l", 1560, None)], "03_caramel-shade.jpg")
overlay("nip_prod_0.png", [
    ("Medical-grade silicone", "l", 330, pt(470, 1100), "bottom"),
    ("0.05 mm tapered edge", "r", 330, pt(1060, 1115), "bottom"),
    ("Nude and Caramel shades", "r", 1480, pt(1180, 1300), "top"),
], "05_product-still.jpg")
overlay("nip_sizes_0.png", [
    ("7.7 cm · A cup", "r", 520, pt(360, 740), "straight"),
    ("10 cm · B-C cup", "r", 700, pt(700, 960), "straight"),
    ("13 cm · D-D+ cup", "r", 1450, pt(1160, 1210), "top"),
], "06_three-sizes.jpg")
overlay("nip_edge_0.png", [("0.05 mm ultra-thin tapered edge", "r", 330, pt(1100, 1050), "bottom")], "07_edge-macro.jpg")
names = ["01_model-covers.jpg", "02_closeup-seamless.jpg", "03_caramel-shade.jpg", "04_front-full-length.jpg", "05_product-still.jpg", "06_three-sizes.jpg", "07_edge-macro.jpg"]
ims = [Image.open(OUT / n).resize((420, 525)) for n in names]
sh = Image.new("RGB", (420 * 4 + 50, 525 * 2 + 30), "#faf8f4")
for k, i in enumerate(ims): sh.paste(i, (10 + (k % 4) * 430, 10 + (k // 4) * 535))
sh.save(OUT / "_overview.jpg", quality=88); print("done")
