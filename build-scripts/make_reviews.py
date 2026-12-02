"""Home-page review slider data: the real Judge.me photo reviews already on the live /pages/reviews grid.
Reads gen/rev/reviews_raw.json (parsed from raw/pages__reviews.html) + the downloaded gen/rev/r<i>.jpg,
crops each photo to 4:5, writes site/assets/img/rev-<n>.jpg and reviews_home.json (used by build.py).
python -X utf8 make_reviews.py"""
import json, pathlib
from PIL import Image

B = pathlib.Path(__file__).parent
SITE_IMG = B.parent / "site" / "assets" / "img"
raw = json.load(open(B / "gen" / "rev" / "reviews_raw.json", encoding="utf8"))

# index in the live grid -> (position of the crop: x or y offset as a 0..1 fraction of the free space)
ORDER = [0, 11, 1, 9, 2, 10, 3, 8, 4]
FOCUS = {3: (0.12, 0.0), 8: (0.5, 0.42), 4: (0.5, 0.35), 11: (0.5, 0.2)}
PROD = {
    "/products/womens-tummy-butt-lifting-bodysuit": "Butt Lifting Bodysuit",
    "/products/strapless-adhesive-bra": "Strapless Adhesive Bra",
}

out = []
for n, i in enumerate(ORDER, 1):
    d = raw[i]
    im = Image.open(B / "gen" / "rev" / f"r{i}.jpg").convert("RGB")
    w, h = im.size
    tw, th = (w, round(w * 5 / 4)) if w * 5 / 4 <= h else (round(h * 4 / 5), h)
    fx, fy = FOCUS.get(i, (0.5, 0.5))
    x0 = round((w - tw) * fx)
    y0 = round((h - th) * fy)
    c = im.crop((x0, y0, x0 + tw, y0 + th)).resize((900, 1125), Image.LANCZOS)
    c.save(SITE_IMG / f"rev-{n}.jpg", quality=84, optimize=True, progressive=True)
    purl = d.get("purl") if d.get("purl") not in (None, "", "None") else ""
    out.append({
        "name": d["name"], "title": d["title"], "body": d["body"], "rating": int(d["rating"]),
        "img": f"/assets/img/rev-{n}.jpg", "purl": purl, "prod": PROD.get(purl, ""), "uuid": d["uuid"],
    })
    print(n, i, d["name"], (w, h), "crop", (x0, y0, tw, th))
json.dump(out, open(B / "reviews_home.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("wrote", len(out))

# the /pages/reviews grid: the same 12 live photo reviews, uncropped (the grid crops to 3:4, the popup shows the whole photo)
page = {}
for i, d in enumerate(raw):
    im = Image.open(B / "gen" / "rev" / f"r{i}.jpg").convert("RGB")
    if im.size[0] > 900:
        im = im.resize((900, round(im.size[1] * 900 / im.size[0])), Image.LANCZOS)
    im.save(SITE_IMG / f"rv-{i + 1}.jpg", quality=82, optimize=True, progressive=True)
    page[d["uuid"]] = f"/assets/img/rv-{i + 1}.jpg"
json.dump(page, open(B / "reviews_page.json", "w", encoding="utf8"), indent=1)
print("wrote page map", len(page))
