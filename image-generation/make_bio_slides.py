"""Bio-Glue nipple cover gallery: size the generated photos to 1400x1750 (4:5) and draw the callouts (hairline leaders + tags with the product's own claims) in HTML. No AI text.
Tag = (text, side 'l'|'r', top y, target (x, y) or None for a caption, anchor '' | 'top' | 'bottom'). python -X utf8 make_bunny_slides.py"""
from PIL import Image
import base64, io, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
OUT = H.parent.parent / "PDP-image-plan" / "bio-glue"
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

def compare(src, name):
    """A real comparison layout: header, two column titles over the two covers, a divider with a VS badge, one line of facts under each."""
    im = fit45(Image.open(src if pathlib.Path(src).is_absolute() else H / "out" / src).convert("RGB")).resize((1400, 1750), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=94); b64 = base64.b64encode(buf.getvalue()).decode()
    html = f"""<html><head><style>
@font-face{{font-family:Inter;src:url(http://localhost:4361/assets/fonts/inter-latin.woff2);font-weight:400 700}}
body{{margin:0}}#f{{position:relative;width:1400px;height:1750px;overflow:hidden;font-family:Inter,sans-serif;color:#2a2829}}
#f>img{{position:absolute;inset:0;width:1400px;height:1750px}}
.hd{{position:absolute;left:0;right:0;top:250px;text-align:center;font:600 22px/1 Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase}}
.hd span{{display:inline-block;padding:16px 26px;background:rgba(250,248,244,.96)}}
.hd span::before{{content:"";display:inline-block;width:9px;height:9px;background:#6a1228;margin-right:14px}}
.col{{position:absolute;width:520px;text-align:center}}
.col h3{{margin:0;font:600 42px/1 Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase}}
.col h3::after{{content:"";display:block;width:64px;height:3px;background:#6a1228;margin:20px auto 0}}
.col p{{margin:0;font:500 26px/1.45 Inter,sans-serif;color:#3d3a3b}}
.col.b h3{{color:#6a1228}}
.div{{position:absolute;left:697px;top:520px;width:2px;height:760px;background:rgba(42,40,41,.38)}}
.vs{{position:absolute;left:652px;top:835px;width:92px;height:92px;border-radius:50%;background:#faf8f4;border:2px solid rgba(42,40,41,.38);display:flex;align-items:center;justify-content:center;font:600 24px/1 Inter,sans-serif;letter-spacing:.12em}}
</style></head><body><div id="f"><img src="data:image/jpeg;base64,{b64}">
<div class="hd"><span>Glue vs no glue</span></div>
<div class="col a" style="left:160px;top:470px"><h3>No glue</h3></div>
<div class="col b" style="left:715px;top:470px"><h3>Bio-Glue</h3></div>
<div class="div"></div><div class="vs">VS</div>
<div class="col a" style="left:160px;top:1170px"><p>Plain, smooth inside<br>Grippy, not sticky</p></div>
<div class="col b" style="left:715px;top:1170px"><p>Plant-based adhesive ring<br>Adhesive-free centre</p></div>
</div></body></html>"""
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        pg = b.new_page(viewport={"width": 1400, "height": 1750}); pg.set_content(html); pg.wait_for_timeout(900)
        pg.locator("#f").screenshot(path=str(OUT / name), type="jpeg", quality=92); b.close()

def plain(src, name):
    fit45(Image.open(src if pathlib.Path(src).is_absolute() else H / "out" / src).convert("RGB")).resize((1400, 1750), Image.LANCZOS).save(OUT / name, quality=92)

overlay("bio_H_0.png", [("Plant-based bio-glue · adhesive-free centre", "l", 1620, None)], "02_model-presenting.jpg")
overlay("bio_A_0.png", [
    ("Plant-based bio-glue ring", "l", 330, pt(420, 1050), "bottom"),
    ("Adhesive-free centre", "l", 1450, pt(610, 1085), "top"),
    ("Plain matte outside", "r", 330, pt(1150, 900), "bottom"),
], "03_inside-outside.jpg")
compare("bio_B_1.png", "04_glue-vs-no-glue.jpg")
overlay("bio_D_0.png", [("Stays in place all day", "l", 1560, None)], "05_active-model.jpg")
names = ["02_model-presenting.jpg", "03_inside-outside.jpg", "04_glue-vs-no-glue.jpg", "05_active-model.jpg"]
ims = [Image.open(OUT / n).resize((420, 525)) for n in names]
sh = Image.new("RGB", (420 * 4 + 50, 525 + 20), "#faf8f4")
for k, i in enumerate(ims): sh.paste(i, (10 + k * 430, 10))
sh.save(OUT / "_overview.jpg", quality=88); print("done")
