"""Builds the machine-made inventories for the developer handoff (docs/inventories): pages, images, products, design tokens.
python -X utf8 make_handoff_inventory.py <output_dir>"""
import ast, csv, glob, json, os, re, sys, pathlib
from lxml import html as H
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- pages
def kind(u):
    if u == "/": return "home"
    if u.startswith("/products/"): return "product page"
    if u.startswith("/collections/"): return "collection"
    if u.startswith("/blogs/journal/"): return "blog article"
    if u.startswith("/blogs/"): return "blog list"
    if u.startswith("/policies/"): return "policy"
    if u in ("/pages/bra-size-calculator", "/pages/bra-size-converter", "/pages/body-shape-calculator", "/pages/shapewear-size-finder", "/pages/what-to-wear-under"): return "tool page"
    if u.startswith("/pages/"): return "info page"
    return "other"

rows = []
for f in sorted(glob.glob(str(SITE / "**" / "*.html"), recursive=True)):
    u = f.replace("\\", "/").split("/site")[-1][:-5]
    if u.endswith("_pages"): continue
    u = "/" if u == "/index" else u
    try:
        d = H.fromstring(open(f, encoding="utf8").read())
    except Exception:
        continue
    title = (d.xpath("//title/text()") or [""])[0].strip()
    h1 = " ".join((d.xpath("//h1")[0].text_content().split())) if d.xpath("//h1") else ""
    secs = [s.get("id", "").split("__")[-1] for s in d.xpath("//main/div[contains(@class,'shopify-section')] | //main/section[contains(@class,'shopify-section')]")]
    imgs = len([i for i in d.xpath("//main//img") if not (i.get("src") or "").startswith("data:")])
    cards = len(d.xpath("//main//div[contains(@class,'vm-pcard')]"))
    rows.append([u, kind(u), title, h1, len(secs), ", ".join(secs[:14]), imgs, cards, os.path.relpath(f, SITE).replace("\\", "/")])
with open(OUT / "PAGE-INVENTORY.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["url", "type", "title", "h1", "sections", "section ids (first 14)", "photos in main", "product cards", "file in preview-site/"]); w.writerows(rows)
from collections import Counter
cnt = Counter(r[1] for r in rows)

# ---------------------------------------------------------------- images
img_dir = SITE / "assets" / "img"
texts = ""
for pat in ("**/*.html", "**/*.css", "**/*.js"):
    for f in glob.glob(str(SITE / pat), recursive=True):
        try: texts += open(f, encoding="utf8", errors="ignore").read()
        except Exception: pass
irows = []
for f in sorted(img_dir.rglob("*")):
    if not f.is_file() or f.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp", ".svg"): continue
    rel = f.relative_to(img_dir).as_posix()
    if rel.startswith(("_prev", "_taupe")): continue
    try:
        with Image.open(f) as im: wh = f"{im.width}x{im.height}"
    except Exception: wh = ""
    irows.append([rel, wh, round(f.stat().st_size / 1024), texts.count(f.name)])
with open(OUT / "IMAGE-INVENTORY.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["file (preview-site/assets/img/...)", "pixels", "KB", "times referenced in pages / css / js"]); w.writerows(irows)

# ---------------------------------------------------------------- products (data from build.py + products.json)
src = open(ROOT / "_build" / "build.py", encoding="utf8").read()
tree = ast.parse(src)
consts = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ("GALLERY_SETS", "CARD_SETS", "COLOUR_SETS", "DEFAULT_COLOUR", "CARD_IMAGES", "PDP_ORDER", "REC_PRIORITY"):
        try: consts[node.targets[0].id] = ast.literal_eval(node.value)
        except Exception: pass
prod = json.load(open(ROOT / "_build" / "products.json", encoding="utf8"))["products"]
lines = ["# Product data (13 products)", "", "Handles are the site's URLs (`/products/<handle>`). Prices are the first variant in `_build/products.json` (all variants of a product have the same price). Photo lists come from `GALLERY_SETS` / `CARD_SETS` in `_build/build.py`.", ""]
for x in prod:
    h = x["handle"]; v0 = x["variants"][0]
    lines += [f"## {x['title']}", f"- URL: `/products/{h}`", f"- Price: ₹{float(v0['price']):,.0f}" + (f" (MRP ₹{float(v0['compare_at_price']):,.0f})" if v0.get("compare_at_price") else ""), f"- Variants: {len(x['variants'])}"]
    for o in x["options"]:
        lines.append(f"- Option **{o['name'].strip()}**: " + ", ".join(v.strip() for v in o["values"]))
    g = consts.get("GALLERY_SETS", {}).get(h, [])
    lines.append(f"- Product page photos ({len(g)}):")
    for fn, alt in g: lines.append(f"  - `{fn}`: {alt}")
    cs = consts.get("CARD_SETS", {}).get(h, [])
    lines.append(f"- Card slider photos (`assets/img/card/<key>.jpg`): {', '.join(cs)}; first = full-length model")
    cc = consts.get("COLOUR_SETS", {}).get(h)
    if cc: lines.append(f"- Colour dots that swap photos: {json.dumps(cc)}")
    dc = consts.get("DEFAULT_COLOUR", {}).get(h)
    if dc: lines.append(f"- Colour shown by the first photo: {dc}")
    lines.append("")
(OUT / "PRODUCT-DATA.md").write_text("\n".join(lines), encoding="utf-8")

# ---------------------------------------------------------------- design tokens
css = open(SITE / "assets" / "css" / "skims.css", encoding="utf8").read()
m = re.search(r":root\{(.*?)\}", css, flags=re.S)
tok = [t.strip() for t in m.group(1).split(";") if t.strip()] if m else []
tl = ["# CSS design tokens (`site/assets/css/skims.css`, `:root`)", "", "| token | value |", "|---|---|"]
for t in tok:
    if ":" in t:
        k, v = t.split(":", 1); tl.append(f"| `{k.strip()}` | `{v.strip()}` |")
(OUT / "CSS-TOKENS.md").write_text("\n".join(tl) + "\n", encoding="utf-8")

(OUT / "_counts.json").write_text(json.dumps({"pages": len(rows), "by_type": cnt, "images": len(irows)}), encoding="utf-8")
print("pages", len(rows), dict(cnt), "images", len(irows))
