"""Free detailing overlay (no AI): crop a chest detail out of the full-length photo and draw hairline callouts with the brand's own claims. python -X utf8 make_detail_sample.py"""
from PIL import Image
import base64, io, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
SRC = H / "out" / "pdp_front_1.png"
OUT = pathlib.Path(H.parent.parent / "PDP-image-plan")
im = Image.open(SRC).convert("RGB")            # 1856 x 2304
crop = im.crop((522, 430, 1322, 1430))          # 800 x 1000 chest-to-waist, no face
crop = crop.resize((1400, 1750), Image.LANCZOS)
buf = io.BytesIO(); crop.save(buf, "JPEG", quality=94); b64 = base64.b64encode(buf.getvalue()).decode()
# points on the product, in the 1400 x 1750 frame
P = dict(cup=(548, 437), vee=(705, 369), clasp=(705, 483), edge=(507, 537))
TAGS = [
    ("3D moulded cup", (70, 130), "l", P["cup"]),
    ("Deep V cleavage", (1330, 130), "r", P["vee"]),
    ("Ultra-thin 0.3 mm edge", (70, 760), "l", P["edge"]),
    ("Strong front clasp", (1330, 760), "r", P["clasp"]),
]
svg, tags = "", ""
for text, (x, y), side, (px, py) in TAGS:
    # leader: from the tag's inner edge to the point, one bend (horizontal then straight)
    ax = x + (300 if side == "l" else -300) if False else None
    tags += f'<div class="tag {side}" style="{"left" if side=="l" else "right"}:{x if side=="l" else 1400-x}px;top:{y}px" data-px="{px}" data-py="{py}" data-y="{y}" data-side="{side}">{text}</div>'
html = f"""<html><head><style>
@font-face{{font-family:Inter;src:url(http://localhost:4361/assets/fonts/inter-latin.woff2);font-weight:400 700}}
body{{margin:0}}
#f{{position:relative;width:1400px;height:1750px;overflow:hidden;background:#d9d4cc}}
#f img{{position:absolute;inset:0;width:1400px;height:1750px}}
svg{{position:absolute;inset:0}}
.tag{{position:absolute;display:flex;align-items:center;gap:12px;padding:15px 20px;background:rgba(250,248,244,.96);color:#2a2829;font:600 21px/1 Inter,sans-serif;letter-spacing:.13em;text-transform:uppercase;white-space:nowrap}}
.tag::before{{content:"";width:9px;height:9px;background:#6a1228;flex:none}}
</style></head><body><div id="f"><img src="data:image/jpeg;base64,{b64}"><svg id="s" width="1400" height="1750"></svg>{tags}</div>
<script>
const s=document.getElementById('s');let out='';
document.querySelectorAll('.tag').forEach(t=>{{
  const r=t.getBoundingClientRect(), px=+t.dataset.px, py=+t.dataset.py, side=t.dataset.side;
  const ax=side==='l'?r.right:r.left, ay=r.top+r.height/2;
  out+='<polyline points="'+ax+','+ay+' '+(side==='l'?ax+60:ax-60)+','+ay+' '+px+','+py+'" fill="none" stroke="#faf8f4" stroke-width="2.2"/>';
  out+='<circle cx="'+px+'" cy="'+py+'" r="9" fill="#faf8f4" stroke="#2a2829" stroke-width="2"/>';
}});
s.innerHTML=out;
</script></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1400, "height": 1750})
    pg.set_content(html); pg.wait_for_timeout(900)
    pg.locator("#f").screenshot(path=str(OUT / "detail-sample_front-chest.jpg"), type="jpeg", quality=92)
    b.close()
# the full-length photo itself, sized for the gallery (1400 x 1750, 4:5)
im.resize((1400, 1750), Image.LANCZOS).save(OUT / "01_front-full-length.jpg", quality=92)
print("done")
