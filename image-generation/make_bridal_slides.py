"""Bridal Confidence Kit gallery: size the generated photos to 1400x1750 (4:5) and draw the callouts (hairline leaders + tags with the product's own claims) in HTML. No AI text.
Tag = (text, side 'l'|'r', top y, target (x, y) or None for a caption, anchor '' | 'top' | 'bottom'). python -X utf8 make_bridal_slides.py"""
from PIL import Image
import base64, io, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
OUT = H.parent.parent / "PDP-image-plan" / "bridal-kit"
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

def crop_b64(box, size=300):
    im = Image.open(H / "out" / "gb_E3_0.png").convert("RGB").crop(box).resize((size, size), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=92); return base64.b64encode(buf.getvalue()).decode()

THUMBS = {
    "shaper": crop_b64((586, 448, 1322, 1185)),
    "bra": crop_b64((103, 1012, 632, 1541)),
    "bunny": crop_b64((1357, 1150, 1817, 1610)),
    "covers": crop_b64((430, 1670, 770, 2010)),
}

CARD_CSS = """
@font-face{font-family:Inter;src:url(http://localhost:4361/assets/fonts/inter-latin.woff2);font-weight:400 700}
body{margin:0}#f{width:1400px;height:1750px;background:#faf8f4;color:#2a2829;font-family:Inter,sans-serif;box-sizing:border-box;padding:96px 96px 80px;display:flex;flex-direction:column}
.eb{font:600 22px/1 Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#6a1228;display:flex;align-items:center;gap:14px}
.eb::before{content:"";width:10px;height:10px;background:#6a1228}
h1{margin:28px 0 0;font:600 68px/1.06 Inter,sans-serif;letter-spacing:-.01em}
.sub{margin:22px 0 0;font:400 30px/1.4 Inter,sans-serif;color:#5a5456}
.rows{margin-top:40px;display:flex;flex-direction:column;flex:1}
.row{display:flex;align-items:center;gap:46px;padding:22px 0;border-top:1.5px solid #e2dacf;flex:1}
.row:last-child{border-bottom:1.5px solid #e2dacf}
.th{width:236px;height:236px;border-radius:26px;overflow:hidden;flex:none;background:#eee8df}
.th img{width:100%;height:100%;display:block}
.lb{font:600 22px/1.2 Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#6a1228}
.hd{margin:10px 0 0;font:600 42px/1.12 Inter,sans-serif}
.dt{margin:12px 0 0;font:400 27px/1.4 Inter,sans-serif;color:#4a4446}
.ft{margin-top:26px;font:500 28px/1.4 Inter,sans-serif;color:#5a5456}
"""

def card(eyebrow, title, sub, rows, footer, name):
    body = ""
    for th, lb, hd, dt in rows:
        body += f'<div class="row"><div class="th"><img src="data:image/jpeg;base64,{THUMBS[th]}"></div><div><div class="lb">{lb}</div><div class="hd">{hd}</div><div class="dt">{dt}</div></div></div>'
    html = f'<html><head><style>{CARD_CSS}</style></head><body><div id="f"><div class="eb">{eyebrow}</div><h1>{title}</h1><div class="sub">{sub}</div><div class="rows">{body}</div><div class="ft">{footer}</div></div></body></html>'
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        pg = b.new_page(viewport={"width": 1400, "height": 1750}); pg.set_content(html); pg.wait_for_timeout(900)
        pg.locator("#f").screenshot(path=str(OUT / name), type="jpeg", quality=92); b.close()

overlay("gb_A_0.png", [
    ("Bridal Confidence Kit", "l", 100, None),
    ("Nipple covers", "l", 330, fr(490, 310), "straight"),
    ("Strapless shaper", "r", 560, fr(850, 575), "straight"),
], "01_getting-ready.jpg")
overlay("gb_B_0.png", [("Backless, no band", "l", 100, None)], "02_backless-choli.jpg")
overlay("gb_C_0.png", [("One smooth line, bust to hip", "l", 100, None)], "03_reception-gown.jpg")
overlay("gb_D_0.png", [("Fitted saree, smooth line", "l", 100, None)], "04_fitted-saree.jpg")
overlay("gb_E3_0.png", [
    ("Full-body shaper", "l", 330, fr(700, 520), "straight"),
    ("Strapless adhesive bra", "l", 1230, fr(250, 1120), "top"),
    ("Rabbit Bunny Ups lift", "r", 780, fr(1129, 1000), "bottom"),
    ("Nipple covers, Nude or Caramel", "l", 1620, None),
], "05_the-four-pieces.jpg")
card("Bridal Confidence Kit", "Which piece, for which function", "Four pieces, chosen for what each function asks of your innerwear.",
     [("covers", "Mehendi and haldi", "Nipple covers on their own", "Long days in the heat, under a cotton kurta or a light lehenga."),
      ("shaper", "Sangeet", "The shaper, covers underneath", "If you plan to dance."),
      ("bunny", "The wedding", "Rabbit Bunny Ups lift", "For a backless or deep-back choli: it holds without a band across your back."),
      ("bra", "Reception", "Adhesive bra and shaper together", "For a reception gown or a fitted saree.")],
     "One kit, every function.", "06_which-piece.jpg")
card("Bridal Confidence Kit", "Pick three sizes", "Each piece is measured differently.",
     [("covers", "Nipple covers", "By diameter", "7.7 cm for an A cup, 10.2 cm for B to C. Nude or Caramel. Between the two? The wider cover has the softer edge."),
      ("bra", "Uplift and adhesive bra", "One size, S to XL", "Both share one size, taken from your usual bra size. The adhesive bra comes in Beige or Black."),
      ("shaper", "Shapewear", "By waist, not dress size", "S-M fits a 26 to 32 inch waist, L fits 33 to 38, XL-XXL starts at 39. Beige or Black.")],
     "A shaper a size too small does not shape more: it leaves a ridge at the edge.", "07_pick-three-sizes.jpg")

names = ["01_getting-ready.jpg", "02_backless-choli.jpg", "03_reception-gown.jpg", "04_fitted-saree.jpg", "05_the-four-pieces.jpg", "06_which-piece.jpg", "07_pick-three-sizes.jpg"]
ims = [Image.open(OUT / n).resize((420, 525)) for n in names]
sh = Image.new("RGB", (420 * 7 + 80, 525 + 20), "#faf8f4")
for k, i in enumerate(ims): sh.paste(i, (10 + k * 430, 10))
sh.save(OUT / "_overview.jpg", quality=88); print("done")
