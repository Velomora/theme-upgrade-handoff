"""Double-sided tape gallery: size the generated photos to 1400x1750 (4:5) and draw the callouts (hairline leaders + tags with the product's own claims) in HTML. No AI text.
Tag = (text, side 'l'|'r', top y, target (x, y) or None for a caption, anchor '' | 'top' | 'bottom'). python -X utf8 make_dtape_slides.py"""
from PIL import Image
import base64, io, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
OUT = H.parent.parent / "PDP-image-plan" / "double-side-tape"
S = 1400 / 1611.0

def fit45(im):
    w, h = im.size
    if abs(w / h - 0.8) < 0.02: return im
    nh = round(w * 1.25)
    return im.crop((0, 0, w, min(h, nh))) if nh <= h else im.crop((0, 0, round(h * 0.8), h))

def pt(x, y): return (round(x * S), round(y * S))
def fr(x, y): return (x, y)   # coordinates already in the 1400x1750 slide frame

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

OUT.mkdir(exist_ok=True)
overlay("dtape_G_0.png", [
    ("Tape on the skin", "r", 100, fr(817, 700), "bottom"),
    ("Sticks to skin and fabric", "l", 100, None),
], "01_tape-worn-dress-stuck.jpg")
overlay("dtape_A3_0.png", [("Neckline stays flat", "l", 1620, None)], "02_full-length.jpg")
overlay("dtape_H_0.png", [("It stays put when you bend", "l", 1620, None)], "03_bending.jpg")
overlay("dtape_C_0.png", [("Tab holds the neckline to your skin", "l", 1620, None)], "04_tab-proof.jpg")
overlay("dtape_D_0.png", [
    ("Sticks to the fabric", "r", 330, fr(813, 903), "straight"),
    ("Sticks to your skin", "l", 1450, fr(982, 1034), "top"),
], "05_skin-and-fabric.jpg")
overlay("dtape_E_0.png", [("Pallu stays put, no pins", "l", 1620, None)], "06_saree.jpg")
overlay("dtape_F_0.png", [
    ("Adhesive on both sides", "l", 1450, fr(463, 1140), "top"),
    ("Nude, Brown and Black", "r", 330, fr(1061, 813), "straight"),
    ("5 cm wide, 5 m roll", "r", 1450, fr(1140, 1030), "top"),
], "07_rolls.jpg")
names = ["01_tape-worn-dress-stuck.jpg", "02_full-length.jpg", "03_bending.jpg", "04_tab-proof.jpg", "05_skin-and-fabric.jpg", "06_saree.jpg", "07_rolls.jpg"]
ims = [Image.open(OUT / n).resize((420, 525)) for n in names]
sh = Image.new("RGB", (420 * 7 + 80, 525 + 20), "#faf8f4")
for k, i in enumerate(ims): sh.paste(i, (10 + k * 430, 10))
sh.save(OUT / "_overview.jpg", quality=88); print("done")
