"""Build the Velomora skeleton site from the live server HTML in raw/.
Content stays exactly the live content; only images become labelled placeholders and
the page is wrapped with the new design layer (assets/css/skeleton.css).
Run (needs lxml, so no -I):  python -X utf8 build.py
"""
import csv, json, os, re, sys, urllib.parse, html as htmllib
from lxml import html as H, etree

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
SITE = os.path.join(os.path.dirname(HERE), "site")
sys.path.insert(0, HERE)

TONES = ["#E6DFD2", "#DDD4C4", "#EBE6DB", "#D5CAB8", "#E9E2D5", "#E0D7C8"]
KEEP_ASSET_DIR = os.path.join(SITE, "assets", "svg")
KEEP_ASSETS = set(os.listdir(KEEP_ASSET_DIR)) if os.path.isdir(KEEP_ASSET_DIR) else set()

SLOTS = []          # image table rows
_counter = {"n": 0}


def slug(path):
    p = path.strip("/") or "home"
    p = re.sub(r"[^A-Za-z0-9._-]+", "__", p)
    return p + ".html"


def out_path(url):
    """live url -> (file under site/, skeleton href)"""
    base = url.split("?")[0]
    q = url.split("?", 1)[1] if "?" in url else ""
    if base == "/":
        return "index.html", "/"
    if base == "/blogs/journal" and q.startswith("page="):
        n = q.split("=")[1]
        return f"blogs/journal-page-{n}.html", f"/blogs/journal-page-{n}"
    return base.strip("/") + ".html", base


def placeholder_uri(w, h, label, tone_i, kind="img"):
    vw = 600
    vh = max(120, int(round(vw * h / w)))
    tone = TONES[tone_i % len(TONES)]
    lab = (label or "").replace("&", "and")
    lab = lab[:58] + ("..." if len(lab) > 58 else "")
    lab = lab.replace("<", "").replace(">", "")
    cx, cy = vw / 2, vh / 2 - 6
    if kind == "video":
        icon = (f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="#7b6a58" stroke-width="2.5"/>'
                f'<path d="M{cx-9} {cy-16} L{cx+17} {cy} L{cx-9} {cy+16} Z" fill="#7b6a58"/>')
    else:
        icon = (f'<rect x="{cx-26}" y="{cy-20}" width="52" height="40" rx="6" fill="none" stroke="#7b6a58" stroke-width="2.5"/>'
                f'<circle cx="{cx-9}" cy="{cy-6}" r="5" fill="#7b6a58"/>'
                f'<path d="M{cx-22} {cy+16} L{cx-4} {cy+2} L{cx+6} {cy+10} L{cx+14} {cy+2} L{cx+22} {cy+12}" fill="none" stroke="#7b6a58" stroke-width="2.5" stroke-linejoin="round"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid slice">'
           f'<rect width="{vw}" height="{vh}" fill="{tone}"/>{icon}'
           f'<text x="{cx}" y="{cy+58}" text-anchor="middle" font-family="Hanken Grotesk,Segoe UI,Arial,sans-serif" '
           f'font-size="19" fill="#6b6254">{lab}</text></svg>')
    return "data:image/svg+xml;utf8," + urllib.parse.quote(svg, safe="/:=, ")


def ratio_text(w, h):
    r = w / h
    for (x, y) in ((1, 1), (4, 5), (3, 4), (2, 3), (3, 2), (4, 3), (16, 9), (9, 16), (3, 1), (2, 1), (5, 4), (1, 2), (3, 5), (5, 3)):
        if abs(r - x / y) < 0.05 * (x / y):
            return f"{x}:{y}"
    return f"{r:.2f}:1"


def px(v, default):
    try:
        return float(re.sub(r"[^0-9.]", "", v or "")) or default
    except Exception:
        return default


def context_of(el):
    """short description of where an image sits (for the image table)"""
    chain = []
    p = el.getparent()
    while p is not None and len(chain) < 3:
        c = (p.get("class") or "").split()
        if c:
            chain.append(c[0])
        p = p.getparent()
    return " < ".join(chain)


def fix_img(img, page_key):
    src = img.get("src") or img.get("data-src") or ""
    name = os.path.basename(src.split("?")[0])
    if "/t/62/assets/" in src and name in KEEP_ASSETS:
        img.set("src", "/assets/svg/" + name)
        for a in ("srcset", "sizes", "loading", "fetchpriority"):
            img.attrib.pop(a, None)
        return
    w = px(img.get("width"), 0)
    h = px(img.get("height"), 0)
    m = re.search(r"[?&]width=(\d+)", src)
    if not w and m:
        w = float(m.group(1))
    if not (w and h):
        cls = " ".join(img.xpath("ancestor-or-self::*/@class"))
        if "vm-hero__chip" in cls:
            w, h = 60, 60
        elif "vm-logostrip" in cls:
            w, h = 120, 40
        elif "vm-sticky-atc" in cls:
            w, h = 88, 88
        else:
            w, h = 800, 1000
    _counter["n"] += 1
    n = _counter["n"]
    alt = (img.get("alt") or "").strip()
    rt = ratio_text(w, h)
    sid = f"IMG-{n:04d}"
    label = f"{rt} · {alt}" if alt else rt
    SLOTS.append({"id": sid, "page": page_key, "where": context_of(img), "ratio": rt, "alt": alt})
    img.set("src", placeholder_uri(w, h, label, n))
    img.set("width", str(int(w)))
    img.set("height", str(int(h)))
    img.set("data-slot", sid)
    for a in ("srcset", "sizes", "loading", "fetchpriority", "data-src", "data-srcset"):
        img.attrib.pop(a, None)


def fix_video(v, page_key):
    poster = v.get("poster") or ""
    w, h = 9, 16
    _counter["n"] += 1
    n = _counter["n"]
    sid = f"VID-{n:04d}"
    SLOTS.append({"id": sid, "page": page_key, "where": context_of(v), "ratio": "9:16 video", "alt": v.get("aria-label") or ""})
    img = etree.Element("img")
    img.set("src", placeholder_uri(w, h, "video · poster + clip", n, kind="video"))
    img.set("alt", v.get("aria-label") or "video placeholder")
    img.set("data-slot", sid)
    img.set("class", (v.get("class") or "") + " vm-ph-video")
    par = v.getparent()
    # keep tail text
    img.tail = v.tail
    par.replace(v, img)


def clean_href(a):
    href = a.get("href")
    if not href:
        return
    href = href.replace("https://velomora.com", "").replace("//velomora.com", "")
    if href.startswith("https://account.velomora.com") or "customer_authentication" in href or "shopify.com/" in href and "velomora" not in href:
        href = "#"
    if href == "":
        href = "/"
    # Shopify section-rendering and search suggest not needed
    m = re.match(r"^(/blogs/journal)\?page=(\d+)$", href)
    if m:
        href = f"/blogs/journal-page-{m.group(2)}"
    a.set("href", href)



# ---- ENHANCE-PATCH: product data, swatches, hover photo, mega tiles, hero video ----
PRODUCTS = {}
try:
    for _x in json.load(open(os.path.join(HERE, "products.json"), encoding="utf8"))["products"]:
        PRODUCTS[_x["handle"]] = {
            "title": _x["title"],
            "options": [{"name": o["name"].strip(), "values": [v.strip() for v in o["values"]]} for o in _x["options"]],
        }
except Exception:
    pass
OPTS_JSON = json.dumps({h: {"options": v["options"]} for h, v in PRODUCTS.items()}, ensure_ascii=False).replace("</", "<\\/")


def _clean_opt(name):
    n = re.sub(r"[^\w &/()+.,'-]", "", name, flags=re.U).strip()
    low = n.lower()
    if "nipple cover" in low and len(n) > 24: return "Nipple covers"
    if "uplift" in low and len(n) > 24: return "Uplift and adhesive bra"
    if "shapewear" in low and len(n) > 24: return "Shapewear"
    return re.sub(r"\s+", " ", n)


SWATCH = [("black", "#1f1d1b"), ("brown", "#7a5240"), ("caramel", "#b07c55"), ("beige", "#dcc6ab"), ("nude", "#e3c4a8"),
          ("skin", "#e0b99a"), ("white", "#f3f0ec"), ("grey", "#9a948d"), ("gray", "#9a948d")]


def swatch_hex(name):
    n = name.lower()
    for k, v in SWATCH:
        if k in n:
            return v
    return "#cfc9c2"


def _build_cards_json():
    out = {}
    try:
        raw = json.load(open(os.path.join(HERE, "products.json"), encoding="utf8"))["products"]
    except Exception:
        raw = []
    for x in raw:
        h = x["handle"]
        v0 = (x.get("variants") or [{}])[0]
        opts = []
        for o in x["options"]:
            nm = _clean_opt(o["name"])
            vals = [v.strip() for v in o["values"]]
            od = {"name": nm, "values": vals}
            if nm.lower().startswith(("color", "colour", "shade")):
                od["colour"] = True
                od["hex"] = {v: swatch_hex(v) for v in vals}
            opts.append(od)
        keys = CARD_SETS.get(h, [])
        out[h] = {
            "name": x["title"], "url": "/products/" + h,
            "price": float(v0.get("price") or 0), "compare": float(v0.get("compare_at_price") or 0),
            "imgs": ["/assets/img/card/%s.jpg" % k for k in keys],
            "colours": {c.upper(): ["/assets/img/card/%s.jpg" % k for k in ks] for c, ks in COLOUR_SETS.get(h, {}).items()},
            "options": opts,
            "defaultColour": next((v for o in opts if o.get("colour") for v in o["values"] if v.lower() == DEFAULT_COLOUR.get(h, "")), ""),
        }
    return json.dumps(out, ensure_ascii=False).replace("</", "<\\/")



def mk_img(w, h, label, page_key, where, kind="img", record=True):
    _counter["n"] += 1
    n = _counter["n"]
    sid = ("VID-" if kind == "video" else "IMG-") + f"{n:04d}"
    if record:
        SLOTS.append({"id": sid, "page": page_key, "where": where, "ratio": ratio_text(w, h), "alt": label})
    im = etree.Element("img")
    im.set("src", placeholder_uri(w, h, f"{ratio_text(w, h)} · {label}", n, kind=kind))
    im.set("alt", label)
    im.set("width", str(int(w)))
    im.set("height", str(int(h)))
    im.set("data-slot", sid)
    return im


def has_cls(tok):
    return f'contains(concat(" ", normalize-space(@class), " "), " {tok} ")'


REAL_IMAGES = [  # (container class, file under site/assets/img, width, height)
    ("vm-signature__media", "signature-desktop.jpg", 1500, 1862),
    ("vm-band__media", "band-desktop.jpg", 2000, 1493),
    ("vm-collections__tile#0", "tile-uplift.jpg", 1400, 1737),
    ("vm-collections__tile#1", "tile-tape.jpg", 1400, 1737),
    ("vm-collections__tile#2", "tile-shape.jpg", 1400, 1737),
    ("vm-collections__tile#3", "tile-covers.jpg", 1400, 1737),
]


GALLERY_SETS = {  # product handle -> product-page gallery photos (file under site/assets/img, alt); the live gallery's extra slides are dropped
    "strapless-adhesive-bra": [
        ("bra-g1-front.jpg", "Model wearing the Velomora strapless backless adhesive bra in nude, full length, front view"),
        ("bra-g2-closeup.jpg", "Close-up of the Velomora strapless adhesive bra worn on a model"),
        ("bra-g3-side.jpg", "Side view of the strapless adhesive bra, showing its slim profile"),
        ("bra-g4-back.jpg", "Back view: the strapless backless adhesive bra leaves the back completely bare"),
        ("bra-g5-detail.jpg", "Detail: 3D moulded cup, ultra-thin 0.3 mm edge, deep V cleavage and strong front clasp"),
        ("bra-g6-product-v2.jpg", "Detail: lycra fabric, 4-layer adhesive coating, washable and reusable up to 40+ times"),
    ],
    "bio-glue-silicone-nipple-cover": [
        ("bio-g1-presenting.jpg", "Model presenting a Bio-Glue nipple cover: plant-based adhesive ring and adhesive-free centre"),
        ("bio-g2-inside-outside.jpg", "Bio-Glue nipple cover inside and outside: plant-based glue ring, adhesive-free centre, plain matte outside"),
        ("bio-g3-glue-vs-no-glue.jpg", "Glue vs no glue: a plain smooth silicone cover beside the Bio-Glue cover with its adhesive ring and adhesive-free centre"),
        ("bio-g4-active.jpg", "Model in a fitted sports top: the covers stay in place all day"),
    ],
    "medical-grade-nipple-cover": [
        ("nip-g1-model.jpg", "Model wearing the Velomora medical-grade silicone nipple covers, seamless coverage"),
        ("nip-g2-closeup.jpg", "Close-up of the nipple covers on the chest: seamless coverage, grippy rather than sticky"),
        ("nip-g3-caramel.jpg", "The Caramel shade of the nipple covers on a deeper skin tone"),
        ("nip-g4-front.jpg", "Model in a thin white ribbed top: nothing shows under the fabric"),
        ("nip-g8-glue-vs-no-glue.jpg", "Glue vs no glue: a plain smooth silicone cover beside the Bio-Glue cover with its adhesive ring and adhesive-free centre"),
        ("nip-g5-product.jpg", "The medical-grade silicone nipple covers in Nude and Caramel, with the tapered edge in profile"),
        ("nip-g6-sizes.jpg", "The three sizes: 7.7 cm for A cup, 10 cm for B-C cup and 13 cm for D-D+ cup"),
        ("nip-g7-edge.jpg", "Macro of the 0.05 mm ultra-thin tapered edge of the silicone nipple cover"),
    ],
    "boob-tapes": [
        ("tape-g1-front.jpg", "Model wearing the Velomora boob tape as a lift: shoulder strips and overlapping strips across the bust, no bra"),
        ("tape-g2-closeup.jpg", "Close-up of the boob tape lift: shoulder strips lifting the bust, strips lying flat against the skin"),
        ("tape-g3-brown.jpg", "Model with deeper skin wearing the Brown shade of the Velomora boob tape, holding the roll"),
        ("tape-g4-apply.jpg", "Hands pulling a length of boob tape off the roll: cut it to the length you need"),
        ("tape-g5-plunge.jpg", "Model in a plunge-neck black satin dress: the tape lifts the bust and nothing shows"),
        ("tape-g6-rolls.jpg", "Velomora boob tape, 5 cm wide, 5 m rolls in Nude, Brown and Black, with plant-based adhesive"),
    ],
    "double-side-adhesive-boob-tape": [
        ("dtape-g1-tape-worn.jpg", "Model wearing double-sided tape along the neckline of her dress: it sticks to her skin and holds the fabric"),
        ("dtape-g2-full-length.jpg", "Model in a deep-plunge wrap dress whose neckline stays flat against her chest"),
        ("dtape-g3-bending.jpg", "Model bending forward and the plunge neckline of her dress stays exactly in place"),
        ("dtape-g4-tab.jpg", "A small tab of double-sided tape holding the edge of a neckline to the skin"),
        ("dtape-g5-skin-fabric.jpg", "Demo on a forearm: the tape sticks to the skin on one side and to the fabric on the other"),
        ("dtape-g6-saree.jpg", "Model in a silk saree with the pallu lying flat on the shoulder without pins"),
        ("dtape-g7-rolls.jpg", "Velomora double-sided boob tape in Nude, Brown and Black with the adhesive face and white liner"),
    ],
    "all-in-one-sculpt-bodysuit-detachable-straps": [
        ("sculpt-g1-hero.jpg", "Model wearing the beige all-in-one sculpting bodysuit strapless: seamless, smooth from bust to thigh"),
        ("sculpt-g2-back.jpg", "Back view of the sculpting bodysuit with the straps crossed, showing the seamless back and butt-lift panels"),
        ("sculpt-g3-straps.jpg", "Close-up of clipping a detachable strap onto the ruched bandeau top of the bodysuit"),
        ("sculpt-g4-grip.jpg", "Inside the top edge of the bodysuit: the silicone grip lining that holds it in place without straps"),
        ("sculpt-g5-dress.jpg", "Model in a fitted strapless column dress: a smooth line from bust to hem, nothing shows underneath"),
        ("sculpt-g6-sizes.jpg", "The sculpting bodysuit in Black and Beige with detachable straps, sized by waist 26-32, 33-38 and 39-44 inches"),
    ],
    "womens-tummy-butt-lifting-bodysuit": [
        ("bs1-g1.jpg", "Model wearing the beige seamless scoop-neck bodysuit with thin adjustable straps, smooth from bust to thigh"),
        ("bs1-g2.jpg", "Back view of the bodysuit: adjustable straps, a smooth seamless back and the butt-lift panel"),
        ("bs1-g3.jpg", "Close-up of adjusting a thin shoulder strap on the bodysuit: smooth seamless neckline"),
        ("bs1-g4.jpg", "Side profile of the bodysuit showing smooth tummy control"),
        ("bs1-g5.jpg", "Model in a fitted long dress with the bodysuit underneath: a smooth line with nothing showing"),
        ("bs1-g6.jpg", "The bodysuit in Beige and Black, Sensil blend of 77% nylon and 23% spandex, sizes S, M and L"),
    ],
    "women-body-shaper-camisole": [
        ("sh-g1.jpg", "Model wearing the beige high-waisted thigh shaper shorts: tummy, waist, hips and thighs"),
        ("sh-g2.jpg", "Back view of the shaper shorts: smooth hips and thighs with flat leg hems"),
        ("sh-g3.jpg", "Close-up of the wide high waistband of the shaper shorts, smooth over the tummy"),
        ("sh-g4.jpg", "Model in a fitted pencil skirt with the shaper shorts underneath: a smooth line"),
        ("sh-g5.jpg", "Inside of the shaper shorts showing the soft cotton crotch panel"),
        ("sh-g6.jpg", "The high-waisted shaper shorts in Beige and Black, sizes XS-L and XL-3XL"),
    ],
    "shapewear-kit-bundle": [
        ("gk-g1.jpg", "Model in the black sculpting bodysuit holding up a pair of reusable silicone nipple covers: the Gym Athleisure Set"),
        ("gk-g2.jpg", "Model in a deep yoga lunge wearing the bodysuit: it stays smooth in movement"),
        ("gk-g3.jpg", "Close-up of the bodysuit: adjustable straps, chest support, smooth and seamless"),
        ("gk-g4.jpg", "Back view of the bodysuit showing the smooth back and hip lift support"),
        ("gk-g5.jpg", "A fingertip pressing a soft silicone nipple cover, in Nude and Caramel"),
        ("gk-g6.jpg", "Silicone nipple covers rinsed under running water: washable and reusable 50+ times"),
        ("gk-g7.jpg", "The kit laid flat: the sculpting bodysuit in sizes S to XXL with nipple covers in 8 cm or 10 cm"),
    ],
    "bridal-confidence-kit": [
        ("bk-g1.jpg", "A bride getting ready in a wine-red lehenga skirt and the beige strapless shaper, holding a pair of silicone nipple covers: the Bridal Confidence Kit"),
        ("bk-g2.jpg", "Bride from behind in a backless choli with only dori ties: nothing on the back, no band"),
        ("bk-g3.jpg", "Bride in a fitted champagne reception gown with one smooth line from bust to hip"),
        ("bk-g4.jpg", "Bride in a fitted ivory and gold saree with a smooth line and nothing showing underneath"),
        ("bk-g5.jpg", "The four pieces of the kit laid flat: full-body shaper, strapless adhesive bra, Rabbit Bunny Ups lift and silicone nipple covers in Nude and Caramel"),
        ("bk-g6.jpg", "Which piece for which function: nipple covers for mehendi and haldi, the shaper for sangeet, Bunny Ups for a backless choli, the adhesive bra with the shaper for the reception"),
        ("bk-g7.jpg", "Choose three sizes: nipple covers by diameter, the bra and uplift S to XL, the shapewear by waist"),
    ],
    "one-seam-shaping-fleece-legging-brown-color": [
        ("lg-g1.jpg", "Model in the sheer black fleece-lined legging with a cropped ivory knit sweater: bare-leg look with thermal warmth"),
        ("lg-g2.jpg", "Model walking in a long camel coat over the black fleece-lined legging: warm and smooth"),
        ("lg-g3.jpg", "Model in the Brown fleece-lined legging with a charcoal mini skirt: it blends with her skin tone so the legs look bare"),
        ("lg-g4.jpg", "Close-up of the wide high waistband of the legging lying flat over the tummy: high-waist tummy control"),
        ("lg-g5.jpg", "Back view of the legging showing the V-hip design that lifts and rounds the hips"),
        ("lg-g6.jpg", "The legging turned inside out showing the soft thermal fleece lining under the sheer outer fabric"),
        ("lg-g7.jpg", "The legging in Black and Brown, folded, available in sizes S to 4XL"),
    ],
    "butterfly-lace-up-stick-on-bra": [
        ("lace-g1-front.jpg", "Model wearing the black Velomora butterfly lace-up stick-on bra, full length, front view"),
        ("lace-g2-closeup.jpg", "Model pulling the two drawstring cords of the butterfly lace-up stick-on bra to adjust the fit"),
        ("lace-g3-side-v2.jpg", "Side view of the butterfly lace-up stick-on bra, showing the wing-shaped cup and the hanging cords"),
        ("lace-g4-detail.jpg", "Detail: butterfly-wing cups, strap-free backless support and the adjustable lace-up fit"),
        ("lace-g5-product.jpg", "Detail: black butterfly bra with lace-up and a beige one turned over showing the plant-based glue and the glue-free nipple area"),
    ],
    "breast-uplift": [
        ("bunny-g1-front.jpg", "Model wearing the Velomora Rabbit Bunny Ups breast lift pads, full length, front view"),
        ("bunny-g2-closeup.jpg", "Close-up of the Rabbit Bunny Ups lift pads stuck flat on a model, edges invisible"),
        ("bunny-g3-lift.jpg", "A hand pulling the rabbit ear of the Bunny Ups up and outward to lift the breast"),
        ("bunny-g4-detail.jpg", "Detail: push-up rabbit ear, ultra-thin 0.02 inch edge and soft fabric"),
        ("bunny-g5-product-v2.jpg", "Detail: the Bunny Ups outer fabric and the inside with plant-based adhesive and breathable heart-shaped hole"),
    ],
}


CARD_IMAGES = {  # product handle -> (file, w, h): the first photo of every card (a full-length standing model, 4:5, so the frame never cuts it)
    "strapless-adhesive-bra": ("card/bra1.jpg", 800, 1000),
    "breast-uplift": ("card/bunny1.jpg", 800, 1000),
    "medical-grade-nipple-cover": ("card/nip1.jpg", 800, 1000),
    "boob-tapes": ("card/tape1.jpg", 800, 1000),
    "butterfly-lace-up-stick-on-bra": ("card/lace1.jpg", 800, 1000),
    "bio-glue-silicone-nipple-cover": ("card/bio2.jpg", 800, 1000),
    "double-side-adhesive-boob-tape": ("card/dt3.jpg", 800, 1000),
    "womens-tummy-butt-lifting-bodysuit": ("card/b1.jpg", 800, 1000),
    "all-in-one-sculpt-bodysuit-detachable-straps": ("card/sc1.jpg", 800, 1000),
    "women-body-shaper-camisole": ("card/sh1.jpg", 800, 1000),
    "shapewear-kit-bundle": ("card/gk1.jpg", 800, 1000),
    "bridal-confidence-kit": ("card/gb1.jpg", 800, 1000),
    "one-seam-shaping-fleece-legging-brown-color": ("card/lg1.jpg", 800, 1000),
}
CARD_SETS = {  # the photos a card slides through (keys of site/assets/img/card/*.jpg); the first is always a standing model
    "strapless-adhesive-bra": ["bra1", "bra3", "bra4", "bra2", "bra5"],
    "breast-uplift": ["bunny1", "bunny2", "bunny3", "bunny4"],
    "butterfly-lace-up-stick-on-bra": ["lace1", "lace3", "lace2", "lace4"],
    "medical-grade-nipple-cover": ["nip1", "nip3", "nip4", "nip2"],
    "bio-glue-silicone-nipple-cover": ["bio2", "bio1", "bio3"],
    "boob-tapes": ["tape1", "tape2", "tape3", "tape4", "tape5", "tapes"],
    "double-side-adhesive-boob-tape": ["dt3", "dt1", "dt2", "dt4", "dt5", "dtf"],
    "womens-tummy-butt-lifting-bodysuit": ["b1", "b2", "b3", "b4", "b5", "b6"],
    "all-in-one-sculpt-bodysuit-detachable-straps": ["sc1", "sc2", "sc3", "sc4", "scd", "sf"],
    "women-body-shaper-camisole": ["sh1", "sh2", "sh3", "sh4", "she", "shf"],
    "shapewear-kit-bundle": ["gk1", "gk2", "gk3", "gk4", "gkpress", "gkwash", "gkg"],
    "bridal-confidence-kit": ["gb1", "gb2", "gb3", "gb4", "gbe"],
    "one-seam-shaping-fleece-legging-brown-color": ["lg1", "lg2", "lg3", "lg4", "lgf", "lgg"],
}
COLOUR_SETS = {  # colours that have their own photos: choosing the colour dot swaps the photos (other colours keep the default set)
    "one-seam-shaping-fleece-legging-brown-color": {"BROWN": ["lg3", "lgg", "lg1", "lg4", "lgf"]},
    "boob-tapes": {"BROWN": ["tape3", "tape1", "tape2", "tape4", "tape5", "tapes"]},
}
DEFAULT_COLOUR = {  # the colour that the first (standing model) photo of a card shows
    "one-seam-shaping-fleece-legging-brown-color": "black", "boob-tapes": "nude", "double-side-adhesive-boob-tape": "nude",
    "womens-tummy-butt-lifting-bodysuit": "beige", "all-in-one-sculpt-bodysuit-detachable-straps": "beige", "women-body-shaper-camisole": "beige",
    "butterfly-lace-up-stick-on-bra": "black", "medical-grade-nipple-cover": "nude", "bio-glue-silicone-nipple-cover": "nude",
}
CARDS_JSON = _build_cards_json()

# clean photo pool (site/assets/img/pool/<key>.jpg, from make_pool.py): blog heroes / cards, reels and video posters
POOLS = {
    "bra": ["bra1", "bra2", "bra3", "bra4", "lace1", "lace2", "lace3"],
    "lift": ["bunny1", "bunny2", "bunny3", "bra2", "lace2"],
    "covers": ["nip1", "bio1", "bio2", "gk1", "gkpress", "gkwash", "nip2"],
    "tape": ["tape1", "tape2", "tape3", "tape4", "dt1", "dt2", "dt3", "dt4", "dt5", "dt6"],
    "shape": ["sc1", "sc2", "sc3", "b1", "b2", "b3", "b4", "sh1", "sh2", "sh3", "gk2", "gk3", "gk4", "lg1", "lg3", "lg4"],
    "bridal": ["gb1", "gb2", "gb3", "gb4", "dt6"],
    "outfit": ["dt3", "tape4", "sc4", "b5", "sh4", "gb3", "gb4", "dt6", "lg2", "dt2"],
    "size": ["bra1", "b1", "sh1", "sc1", "lace1", "gk2", "tape1", "nip1", "b4", "bra3", "sc2", "bunny1"],
}
PRODUCT_POOL = {  # product handle -> its own clean photos (reel and video posters)
    "strapless-adhesive-bra": ["bra1", "bra2", "bra3", "bra4"],
    "breast-uplift": ["bunny1", "bunny2", "bunny3"],
    "butterfly-lace-up-stick-on-bra": ["lace1", "lace2", "lace3"],
    "medical-grade-nipple-cover": ["nip1", "gk1", "gkpress", "gkwash"],
    "bio-glue-silicone-nipple-cover": ["bio1", "bio2", "gk1"],
    "boob-tapes": ["tape1", "tape2", "tape3", "tape4"],
    "double-side-adhesive-boob-tape": ["dt1", "dt2", "dt3", "dt4", "dt6"],
    "womens-tummy-butt-lifting-bodysuit": ["b1", "b2", "b3", "b4", "b5"],
    "all-in-one-sculpt-bodysuit-detachable-straps": ["sc1", "sc2", "sc3", "sc4"],
    "women-body-shaper-camisole": ["sh1", "sh2", "sh3", "sh4"],
    "shapewear-kit-bundle": ["gk1", "gk2", "gk3", "gk4"],
    "bridal-confidence-kit": ["gb1", "gb2", "gb3", "gb4"],
    "one-seam-shaping-fleece-legging-brown-color": ["lg1", "lg2", "lg3", "lg4"],
}


def blog_topic(slug):
    if re.search(r"saree|lehenga|choli|blouse|bridal|trousseau|diwali|karwa|kurti|kurta|wedding", slug): return "bridal"
    if re.search(r"what-to-wear-under|how-to-look-slim|bodycon", slug): return "outfit"
    if re.search(r"nipple|pasties", slug): return "covers"
    if "tape" in slug: return "tape"
    if re.search(r"shapewear|bodysuit|tummy|thigh|petticoat|legging|stockings|winter|period|panties|panty|waist|inseam|hip|fit|rise", slug): return "shape"
    if re.search(r"lift|bunny", slug): return "lift"
    if re.search(r"bra|cleavage|strapless|stick-on|adhesive|backless|plunge|racerback|seamless", slug): return "bra"
    if re.search(r"size|chart|measure|meaning|cup|shape|petite", slug): return "size"
    return "outfit"


def pool_pick(slug):
    import hashlib
    pool = POOLS[blog_topic(slug)]
    return pool[int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(pool)]


# photos for the header dropdown tiles, keyed by the first link of each dropdown (make_mega.py)
MEGA_IMAGES = {
    "/products/strapless-adhesive-bra": "mega-bra.jpg",
    "/products/womens-tummy-butt-lifting-bodysuit": "mega-shape.jpg",
    "/products/medical-grade-nipple-cover": "mega-covers.jpg",
    "/products/boob-tapes": "mega-tape.jpg",
    "/products/bridal-confidence-kit": "mega-kit.jpg",
    "/blogs/journal": "mega-guide.jpg",
}
# v1.3: a photo for each other product in a dropdown (make_mega.py), set as data-sk-img; sk-enhance.js swaps it in on hover
MEGA_ITEM_IMAGES = {
    "/products/breast-uplift": "mega-bunny.jpg",
    "/products/butterfly-lace-up-stick-on-bra": "mega-lace.jpg",
    "/products/all-in-one-sculpt-bodysuit-detachable-straps": "mega-sculpt.jpg",
    "/products/bio-glue-silicone-nipple-cover": "mega-bioglue.jpg",
    "/products/double-side-adhesive-boob-tape": "mega-dtape.jpg",
    "/products/shapewear-kit-bundle": "mega-gym.jpg",
}
_CHEV = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'

OUTFIT_TILES = ["uplift", "tape", "shape", "covers"]

# Home reviews slider: real photo reviews from the live /pages/reviews grid (Judge.me), see make_reviews.py
_RV = os.path.join(HERE, "reviews_home.json")
REVIEWS = json.load(open(_RV, encoding="utf8")) if os.path.exists(_RV) else []
_STAR = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><polygon points="12,1.8 15.12,8.12 22.1,9.14 17.05,14.06 18.24,21.01 12,17.73 5.76,21.01 6.95,14.06 1.9,9.14 8.88,8.12"/></svg>'
_ARROW = '<svg class="vm-icon " width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>'


_RP = os.path.join(HERE, "reviews_page.json")
REVIEWS_PAGE = json.load(open(_RP, encoding="utf8")) if os.path.exists(_RP) else {}


def review_slider():
    esc = htmllib.escape
    cards = []
    for r in REVIEWS:
        stars = "".join(f'<span class="{"on" if k < r["rating"] else "off"}">{_STAR}</span>' for k in range(5))
        prod = f'<a class="sk-rev__prod" href="{esc(r["purl"])}">{esc(r["prod"])}</a>' if r["purl"] and r["prod"] else ""
        cards.append(
            '<article class="sk-rev__card">'
            f'<div class="sk-rev__media"><img src="{esc(r["img"])}" alt="Photo from {esc(r["name"])}\'s review" width="900" height="1125" loading="lazy" draggable="false"></div>'
            '<div class="sk-rev__body">'
            f'<span class="sk-rev__stars" role="img" aria-label="Rated {r["rating"]} out of 5 stars">{stars}</span>'
            f'<h3 class="sk-rev__title">{esc(r["title"])}</h3>'
            f'<p class="sk-rev__text">{esc(r["body"])}</p>'
            f'<div class="sk-rev__who"><span class="sk-rev__name">{esc(r["name"])}</span>{prod}</div>'
            '</div></article>'
        )
    prev = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg>'
    nxt = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg>'
    return H.fromstring(
        '<div class="sk-rev" data-sk-rev>'
        '<div class="sk-rev__track" role="region" aria-roledescription="carousel" aria-label="Customer reviews with photos" tabindex="0">'
        + "".join(cards) +
        '</div><div class="sk-rev__ctrl"><div class="sk-rev__bar" aria-hidden="true"><i></i></div>'
        f'<div class="sk-rev__arrows"><button type="button" class="sk-rev__btn sk-rev__prev" aria-label="Previous reviews">{prev}</button>'
        f'<button type="button" class="sk-rev__btn sk-rev__next" aria-label="Next reviews">{nxt}</button></div></div></div>'
    )



# ---------------------------------------------------------------- product page v2 helpers
_SVG_SHIELD = '<svg class="vm-icon" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3 4.5 6v5c0 4.5 3.2 8.3 7.5 10 4.3-1.7 7.5-5.5 7.5-10V6L12 3Z"/><path d="m9 12 2 2 4-4"/></svg>'
_SVG_PKG = '<svg class="vm-icon" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m21 8-9-5-9 5 9 5 9-5Z"/><path d="M3 8v8l9 5 9-5V8"/><path d="M12 13v8"/></svg>'
_SVG_BAG = '<svg class="vm-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>'
# the order sections run in on a product page (reviews moved up, black marketplace band last); the founder can still reorder with the layout editor
PDP_ORDER = ["main", "attributes", "why_women", "features", "popular", "video", "reviews", "press", "faq", "retailers"]   # as arranged by the founder in the layout editor (2 Dec 2026)
REC_PRIORITY = ["strapless-adhesive-bra", "breast-uplift", "medical-grade-nipple-cover", "boob-tapes", "womens-tummy-butt-lifting-bodysuit",
                "double-side-adhesive-boob-tape", "bio-glue-silicone-nipple-cover", "butterfly-lace-up-stick-on-bra",
                "all-in-one-sculpt-bodysuit-detachable-straps", "women-body-shaper-camisole", "shapewear-kit-bundle", "bridal-confidence-kit"]
_ALL_CARDS = {}


def _all_cards():
    """product cards of /collections/all from the live HTML, by handle (used for 'Keep browsing' on product pages)"""
    if not _ALL_CARDS:
        fn = os.path.join(RAW, "collections__all.html")
        if os.path.exists(fn):
            doc = H.fromstring(open(fn, encoding="utf8").read())
            for card in doc.xpath(f".//div[{has_cls('vm-pcard')}]"):
                a = card.xpath('.//a[contains(@href,"/products/")]')
                if a:
                    _ALL_CARDS[a[0].get("href").split("/products/")[-1].split("?")[0]] = card
    return _ALL_CARDS


def pdp_enhance(body, page_key):
    import copy
    handle = page_key.split("/products/")[-1].split("?")[0]
    # the two trust tags under the price ("Skin-safe adhesive", "Reusable and washable") are on every product except tape and shapewear (founder's rule)
    _TRUST_FIRST = {"breast-uplift": "Skin-safe adhesive", "bio-glue-silicone-nipple-cover": "Skin-safe adhesive", "bridal-confidence-kit": "Skin-safe adhesive",
                    "medical-grade-nipple-cover": "Skin-safe silicone", "shapewear-kit-bundle": "Skin-safe silicone"}
    if handle in _TRUST_FIRST and not body.xpath(f".//ul[{has_cls('vm-buy__trust')}]"):
        _ico = lambda path: ('<svg class="vm-icon " width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + path + '</svg>')
        _shield = '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1 1 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"></path><path d="m9 12 2 2 4-4"></path>'
        _drop = '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"></path>'
        ul = H.fromstring('<ul class="vm-buy__trust" role="list"><li>' + _ico(_shield) + _TRUST_FIRST[handle] + '</li><li>' + _ico(_drop) + 'Reusable and washable</li></ul>')
        anchor = body.xpath(".//p[contains(@class,'vm-buy__prepaid')]") or body.xpath(f".//div[{has_cls('vm-buy__pricerow')}]")
        if anchor:
            anchor[0].addnext(ul)
    # delivery and trust lines: four short lines in a 2 x 2 block under the buy buttons
    for ship in body.xpath(f".//div[{has_cls('vm-buy__ship')}]"):
        if not ship.xpath(".//*[@data-sk-assure]"):
            for svg, txt in ((_SVG_SHIELD, "Secure payment: UPI, cards, partial COD"), (_SVG_PKG, "Discreet packaging: plain box, no product names")):
                ship.append(H.fromstring(f'<span data-sk-assure>{svg} {txt}</span>'))
    # title first: the SALE badge moves from above the title onto the first photo
    for bd in body.xpath(f".//div[{has_cls('vm-buy__badges')}]"):
        stg = body.xpath(f".//div[{has_cls('vm-gallery__stage')}]")
        if stg and bd.getparent() is not stg[0]:
            bd.getparent().remove(bd)
            stg[0].insert(0, bd)
    # sticky bar: only the live "Add to cart" button (no Buy now). An option chip (added by sk-enhance.js) opens the option sheet so size / colour can be chosen from the bar
    for row in body.xpath(f".//div[{has_cls('vm-sticky-atc__row')}]"):
        btn = row.xpath(".//button[@data-vm-sticky-add]")
        if btn:
            btn[0].set("class", "vm-btn vm-btn--accent vm-btn--md sk-sticky-add")
        if handle in CARD_IMAGES:
            for im in row.xpath("./img"):
                sid = im.get("data-slot")
                SLOTS[:] = [r for r in SLOTS if r["id"] != sid]
                im.attrib.pop("data-slot", None)
                im.set("src", "/assets/img/" + CARD_IMAGES[handle][0])
    # why women love us: headline in two weights + the brand roundel (the words are the footer's own)
    for sec in body.xpath(f".//section[{has_cls('vm-wwc')}]"):
        for h2 in sec.xpath(".//h2"):
            t = (h2.text or "").strip()
            if t.lower().startswith("why women ") and not len(h2):
                h2.text = None
                a1 = etree.SubElement(h2, "span"); a1.text = "Why women"
                a2 = etree.SubElement(h2, "span"); a2.set("class", "sk-outline"); a2.text = t[len("Why women "):]
                a1.tail = " "
        if not sec.xpath(".//*[@data-sk-ring]"):
            ring = H.fromstring(
                '<div class="sk-wwc__ring" data-sk-ring aria-hidden="true"><svg viewBox="0 0 120 120">'
                '<defs><path id="sk-wwc-arc" d="M60,60 m-46,0 a46,46 0 1,1 92,0 a46,46 0 1,1 -92,0"/></defs>'
                '<g class="sk-wwc__ringtext"><text><textPath href="#sk-wwc-arc" textLength="286">BE YOU. BE BOLD. BE UNAPOLOGETIC.</textPath></text></g>'
                '</svg><span>VM</span></div>')
            for cont in sec.xpath(f"./div[{has_cls('vm-container')}]"):
                cont.append(ring)
    # features video: heading in two tones, features marked as numbered items (not one word is added, removed or reworded)
    import re as _re
    for sec in body.xpath(f".//section[{has_cls('vm-pvideo')}]"):
        if sec.get("data-sk-pv"):
            continue
        sec.set("data-sk-pv", "1")
        for h2 in sec.xpath(f".//h2[{has_cls('vm-pvideo__title')}]"):
            t = h2.text or ""
            if len(h2) or not t.strip():
                continue
            m = _re.match(r"^(\s*features of\s+)(\S.*)$", t, _re.I | _re.S)
            if not m:
                m = _re.match(r"^(\s*[^.!?]+[.!?]\s+)([^.!?]+[.!?]\s*)$", t, _re.S)   # two short sentences: second one in wine
            if m:
                h2.text = None
                a1 = etree.SubElement(h2, "span"); a1.text = m.group(1)
                a2 = etree.SubElement(h2, "span"); a2.set("class", "sk-pv-name"); a2.text = m.group(2)
        for fld in sec.xpath(f".//div[{has_cls('metafield-rich_text_field')}]"):
            ps = fld.xpath("./p")
            words = lambda e: len(e.text_content().split())
            i = 0
            while i < len(ps):
                p = ps[i]
                if p.xpath("./strong[1]") and p[0] is p.xpath("./strong[1]")[0] and not (p.text or "").strip():
                    p.set("class", "sk-pv-i")                       # already has its own bold lead
                elif i + 1 < len(ps) and words(p) <= 6 and not p.xpath(".//strong") and words(ps[i + 1]) > words(p):
                    p.set("class", "sk-pv-i sk-pv-h"); ps[i + 1].set("class", "sk-pv-b"); i += 1   # short heading line + its text
                else:
                    p.set("class", "sk-pv-i")
                    if len(p) == 0 and p.text:                       # plain sentence text: the short opening sentence(s) become the bold lead
                        txt, lead, k = p.text, "", 0
                        for s in _re.finditer(r"[^.!?]+[.!?]+\s*", txt):
                            if len(s.group(0).split()) > 4 or k == 3:
                                break
                            lead += s.group(0); k += 1
                        if lead and len(lead) < len(txt) and lead.strip():
                            p.text = None
                            st = etree.SubElement(p, "strong"); st.text = lead.rstrip()
                            st.tail = txt[len(lead.rstrip()):]
                i += 1
    # as seen on: the live strip lists 5 press logos, the theme ships 11; show all of them (name, file, width, height, logo-h)
    _press_more = [("99 News", "velomora-press-99-news.png", 360, 109, 36), ("Daily Hunt", "velomora-press-daily-hunt.svg", 138, 36, 32),
                   ("India Forbes", "velomora-press-india-forbes.png", 291, 43, 28), ("Insider News", "velomora-press-insider-news.png", 444, 263, 52),
                   ("Republic News", "velomora-press-republic-news.png", 300, 145, 46), ("Times Express", "velomora-press-times-express.png", 433, 342, 56)]
    for sec in body.xpath(f".//section[{has_cls('vm-logostrip--plain')}]"):
        for track in sec.xpath(f".//div[{has_cls('vm-logostrip__track')}]"):
            track.set("style", "--vm-logos-count: 11")
            for grp in track.xpath(f"./div[{has_cls('vm-logostrip__group')}]"):
                if grp.xpath(".//span[@title='Daily Hunt']"):
                    continue
                n = len(grp.xpath(f"./span[{has_cls('vm-logostrip__logo')}]"))
                for k, (nm, fn, w, h_, lh) in enumerate(_press_more):
                    grp.append(H.fromstring(
                        f'<span class="vm-logostrip__logo" style="--i: {n + k}; --logo-h: {lh}px" title="{nm}"> '
                        f'<img src="/assets/svg/{fn}" alt="{nm}" width="{w}" height="{h_}"> </span>'))
    # reviews: link to the page with every review
    for head in body.xpath(f".//section[{has_cls('vm-reviews')}]//div[{has_cls('vm-section-head')}]"):
        if not head.xpath(".//a[@href='/pages/reviews']"):
            head.append(H.fromstring(f'<a href="/pages/reviews" class="vm-btn vm-btn--ghost vm-btn--sm vm-section-head__action">View all reviews {_ARROW}</a>'))
    # "Keep browsing": real product cards instead of the loading skeletons
    for sec in body.xpath(f".//section[{has_cls('vm-recs')}]"):
        grid = sec.xpath(f".//div[{has_cls('vm-product-grid')}]")
        cards = _all_cards()
        if grid and cards and not grid[0].xpath(f".//div[{has_cls('vm-pcard')}][not({has_cls('vm-pcard--skeleton')})]"):
            for old in list(grid[0]):
                grid[0].remove(old)
            n = 0
            for h in REC_PRIORITY:
                if h == handle or h not in cards or n >= 4:
                    continue
                c = copy.deepcopy(cards[h])
                for im in c.xpath(".//img"):
                    fix_img(im, page_key)
                for a in c.xpath(".//a"):
                    clean_href(a)
                for f in c.xpath(".//form"):
                    f.set("action", (f.get("action") or "").replace("https://velomora.com", ""))
                grid[0].append(c)
                n += 1
            grid[0].attrib.pop("data-url", None)


def enhance(body, page_key):
    if page_key.split("?")[0].startswith("/products/"):
        pdp_enhance(body, page_key)
    # announcement bar: no countdown timer (the offer line stays)
    for t in body.xpath(f".//span[{has_cls('vm-announcement__timer')}]"):
        t.getparent().remove(t)
    # footer: the three link columns become accordions on phones (open and inert on wider screens, see sk-enhance.js)
    for col in body.xpath(f".//div[{has_cls('vm-footer__col')}]"):
        eb = col.xpath(f"./span[{has_cls('vm-eyebrow')}]")
        ul = col.xpath("./ul")
        if eb and ul and not col.xpath("./details"):
            det = etree.Element("details"); det.set("class", "sk-ftr-acc"); det.set("open", "")
            summ = etree.SubElement(det, "summary"); summ.set("class", "vm-eyebrow")
            sp = etree.SubElement(summ, "span"); sp.text = (eb[0].text or "").strip()
            summ.append(H.fromstring(_CHEV))
            det.append(ul[0])
            col.remove(eb[0])
            col.append(det)
    # collection tiles: the outfit photo answers "What are you dressing for?"; hover (or a slow crossfade on phones) reveals the product underneath
    tiles = body.xpath(f".//a[{has_cls('vm-collections__tile')}]")
    for i, t in enumerate(tiles[:4]):
        fn = f"tile-outfit-{OUTFIT_TILES[i]}.jpg"
        first = t.xpath(".//img[not(@class='sk-outfit')]")
        if first and os.path.exists(os.path.join(SITE, "assets", "img", fn)):
            o = etree.Element("img")
            o.set("class", "sk-outfit"); o.set("src", "/assets/img/" + fn); o.set("alt", ""); o.set("aria-hidden", "true")
            o.set("width", "1400"); o.set("height", "1737"); o.set("style", f"--k:{i}")
            first[0].addnext(o)
    # "How to wear it right": one photo per step, inserted above the (unchanged) numeral, title and text
    for i, card in enumerate(body.xpath(f".//div[{has_cls('vm-steps__card')}]")[:3], 1):
        fn = f"step-{i}.jpg"
        if os.path.exists(os.path.join(SITE, "assets", "img", fn)) and not card.xpath(f".//div[{has_cls('sk-step-media')}]"):
            m = H.fromstring(f'<div class="sk-step-media" aria-hidden="true"><img src="/assets/img/{fn}" alt="" width="1400" height="1738" loading="lazy"></div>')
            card.insert(0, m)
            card.set("class", (card.get("class") or "") + " sk-step-real")
    # home reviews: the three written quotes become a photo slider of real reviews + a "View all" button to /pages/reviews
    if page_key == "/" and REVIEWS:
        for sec in body.xpath(f".//section[{has_cls('vm-testimonials')}]"):
            grid = sec.xpath(f".//div[{has_cls('vm-testimonials__grid')}]")
            head = sec.xpath(f".//div[{has_cls('vm-section-head')}]")
            if grid and head and not sec.xpath(".//*[@data-sk-rev]"):
                head[0].append(H.fromstring(f'<a href="/pages/reviews" class="vm-btn vm-btn--ghost vm-btn--sm vm-section-head__action">View all reviews {_ARROW}</a>'))
                grid[0].getparent().replace(grid[0], review_slider())
                sec.set("class", (sec.get("class") or "") + " sk-rev-real")
    # /pages/reviews: the 12 photo reviews that ship in the page HTML get their real photos (local copies)
    if page_key == "/pages/reviews" and REVIEWS_PAGE:
        for b in body.xpath(".//button[@data-uuid]"):
            fn = REVIEWS_PAGE.get(b.get("data-uuid"))
            if not fn:
                continue
            b.set("data-imgs", fn)
            for im in b.xpath(".//img"):
                im.set("src", fn)
                im.attrib.pop("srcset", None)
                im.attrib.pop("data-slot", None)
    # "Made with love" story: a bold statement on soft black. Same words; only the markup is split so CSS can set the 2nd line in outline and the quote big
    if page_key == "/":
        for sec in body.xpath(f".//section[{has_cls('vm-story')}]"):
            sec.set("class", (sec.get("class") or "") + " sk-story-real")
            for h2 in sec.xpath(f".//h2[{has_cls('vm-story__title')}]"):
                t = (h2.text or "").strip()
                if " with " in t and not len(h2):
                    a, b = t.split(" with ", 1)
                    h2.text = None
                    sa = etree.SubElement(h2, "span"); sa.text = a
                    sb = etree.SubElement(h2, "span"); sb.set("class", "sk-outline"); sb.text = "with " + b
                    sa.tail = " "
            for p in sec.xpath(f".//p[{has_cls('vm-story__text')}]"):
                mm = re.match(r"^\s*(“[^”]*”)(:)(.*)$", p.text or "", re.S) if not len(p) else None
                if mm:
                    p.text = None
                    q = etree.SubElement(p, "span"); q.set("class", "sk-story__q"); q.text = mm.group(1)
                    c = etree.SubElement(p, "span"); c.set("class", "sk-story__c"); c.text = mm.group(2)
                    c.tail = mm.group(3)
    for h2 in body.xpath(f".//h2[{has_cls('vm-signature__title')}]"):
        txt = (h2.text or "").strip()
        if "," in txt and not len(h2):
            first, rest = txt.split(",", 1)
            h2.text = None
            sa = etree.SubElement(h2, "span"); sa.text = first + ","
            sb = etree.SubElement(h2, "span"); sb.set("class", "sk-outline"); sb.text = rest.strip()
            sa.tail = " "
    if (page_key == "/" or page_key.startswith("/products/")) and os.path.exists(os.path.join(SITE, "assets", "img", "marketplace-desktop.jpg")):
        for sec in body.xpath(f".//section[{has_cls('vm-logostrip--band')}]"):
            m = H.fromstring('<div class="sk-mkt-media" aria-hidden="true"><img src="/assets/img/marketplace-desktop.jpg" alt="" width="2600" height="1103"></div>')
            sec.insert(0, m)
            sec.set("class", (sec.get("class") or "") + " sk-mkt-real")
    for vp in body.xpath(f".//section[{has_cls('vm-logostrip--band')}]//div[@data-vm-logospot]"):
        vp.attrib.pop('data-vm-logospot', None)  # the band uses sk-enhance.js spotlight instead
    def _use(im, handle):
        fn, rw, rh = CARD_IMAGES[handle]
        if os.path.exists(os.path.join(SITE, "assets", "img", fn)):
            im.set("src", "/assets/img/" + fn)
            im.set("width", str(rw))
            im.set("height", str(rh))
            im.attrib.pop("data-slot", None)
    for card in body.xpath(f".//div[{has_cls('vm-pcard')}]"):
        lk = card.xpath('.//a[contains(@href,"/products/")]')
        hh = lk[0].get("href").split("/products/")[-1].split("?")[0] if lk else ""
        if hh in CARD_IMAGES:
            for im in card.xpath(f'.//div[{has_cls("vm-pcard__media")}]//img')[:1]:
                _use(im, hh)
    if page_key.startswith("/products/"):
        hh = page_key.split("/products/")[-1].split("?")[0]
        if hh in CARD_IMAGES:
            for im in body.xpath(f'.//div[{has_cls("vm-gallery__slide")}]//img')[:1]:
                _use(im, hh)
            for im in body.xpath(f'.//button[{has_cls("vm-gallery__thumb")}]//img')[:1]:
                _use(im, hh)
        if hh in GALLERY_SETS:
            files = GALLERY_SETS[hh]
            for group, tag in (("vm-gallery__slide", "div"), ("vm-gallery__thumb", "button")):
                els = body.xpath(f'.//{tag}[{has_cls(group)}]')
                while 0 < len(els) < len(files):          # the live gallery has fewer photos than the new set: clone the last slide / thumb
                    import copy as _copy
                    c = _copy.deepcopy(els[-1])
                    c.set("data-index", str(len(els)))
                    c.set("class", " ".join(x for x in (c.get("class") or "").split() if x != "is-active"))
                    if group == "vm-gallery__thumb": c.set("aria-label", f"View image {len(els) + 1}")
                    els[-1].addnext(c); els.append(c)
                for k, el in enumerate(els):
                    for im in el.xpath(".//img"):
                        sid = im.get("data-slot")
                        if sid:
                            SLOTS[:] = [r for r in SLOTS if r["id"] != sid]
                        im.attrib.pop("data-slot", None)
                        if k < len(files):
                            im.set("src", "/assets/img/" + files[k][0]); im.set("alt", files[k][1])
                            im.set("width", "1400"); im.set("height", "1750")
                            im.attrib.pop("class", None)
                    if k >= len(files):
                        el.getparent().remove(el)
    # ---- remaining placeholders: reuse the generated photos (no new images) ----
    def _set(im, src, w, h):
        sid = im.get("data-slot")
        if sid:
            SLOTS[:] = [r for r in SLOTS if r["id"] != sid]
        im.attrib.pop("data-slot", None); im.attrib.pop("srcset", None)
        im.set("src", src); im.set("width", str(w)); im.set("height", str(h))
    def _pp(k): return "/assets/img/pool/%s.jpg" % k
    for im in body.xpath('.//img[@data-slot]'):                      # product thumbs (frequently bought together, home chips, calculators): the card photo
        a = im.xpath('ancestor::a[1]')
        if a and "/products/" in (a[0].get("href") or ""):
            h2 = a[0].get("href").split("/products/")[-1].split("?")[0].split("#")[0]
            if h2 in CARD_IMAGES:
                fn2, w2, h2_ = CARD_IMAGES[h2]; _set(im, "/assets/img/" + fn2, w2, h2_)
    # tools / info pages: reuse existing photos
    if page_key == "/pages/bra-size-calculator":                      # measuring figure: a clean torso photo, the two bands sit on bust and underbust
        for ill in body.xpath('.//div[contains(@class,"vm-bracalc__illustration")]'):
            ill.set("style", "--vm-bust-y: 43%; --vm-underbust-y: 52%;")
            for im in ill.xpath('.//img[@data-slot]'):
                _set(im, _pp("sc3"), 1400, 1750)
    if page_key == "/pages/about-velomora":
        for im in body.xpath('.//section[contains(@class,"vm-pagehero")]//img[@data-slot]'):
            for src in im.xpath('ancestor::picture[1]/source'):
                src.getparent().remove(src)
            _set(im, "/assets/img/about-hero.jpg", 2400, 1053)
        for im in body.xpath('.//div[contains(@class,"vm-imgtext__media")]//img[@data-slot]'):
            _set(im, "/assets/img/about-story.jpg", 1400, 1477)
    if page_key == "/pages/news-articles":
        for im in body.xpath('.//div[contains(@class,"vm-imgtext__media")]//img[@data-slot]'):
            _set(im, "/assets/img/news-feature.jpg", 800, 1200)
    if page_key == "/pages/reviews":                                  # review pop-up (opens on click, filled from the clicked review)
        for im in body.xpath('.//div[contains(@class,"vr-m")]//img[@data-slot]'):
            _set(im, _pp("bra1"), 800, 1000)
    for im in body.xpath('.//div[contains(@class,"vm-band__panel")]//img[@data-slot]'):          # home band panel (hidden variant)
        _set(im, _pp("sc1"), 1400, 1750)
    if page_key.startswith("/products/"):                              # page-builder leftovers inside the product text
        h4 = page_key.split("/products/")[-1].split("?")[0]
        if h4 in CARD_IMAGES:
            for im in body.xpath('.//div[contains(@class,"pf-c")]//img[@data-slot]'):
                fn4, w4, hh4 = CARD_IMAGES[h4]; _set(im, "/assets/img/" + fn4, w4, hh4)
    for im in body.xpath('.//a[contains(@class,"vm-hero__chip")]//img[@data-slot]'):   # home hero chips without a product link
        _set(im, "/assets/img/card-bodysuit.jpg", 1200, 1500)
    if page_key.startswith("/blogs/"):                               # blog: one photo per article, the same everywhere that article shows up
        own = page_key.rstrip("/").split("/")[-1]
        for im in body.xpath('.//figure[contains(@class,"vm-article__hero")]//img[@data-slot]'):
            _set(im, _pp(pool_pick(own)), 1400, 1750)
        for im in body.xpath('.//*[contains(@class,"vm-acard")]//img[@data-slot]'):
            a = im.xpath('ancestor::a[1]')
            slug = a[0].get("href", "").rstrip("/").split("/")[-1] if a else own
            _set(im, _pp(pool_pick(slug)), 1400, 1750)
    if page_key.startswith("/products/"):
        h3 = page_key.split("/products/")[-1].split("?")[0]
        keys = PRODUCT_POOL.get(h3)
        if keys:
            for i, im in enumerate(body.xpath('.//div[contains(@class,"vm-reel")]//img[@data-slot]')):
                _set(im, _pp(keys[(i + 1) % len(keys)]), 800, 1000)
            for im in body.xpath('.//*[contains(@class,"vm-pvideo__frame")]//img[@data-slot]'):
                _set(im, _pp(keys[1 % len(keys)]), 1400, 1750)
            for im in body.xpath('.//*[contains(@class,"vm-dialog-overlay")]//img[@data-slot]'):
                _set(im, _pp(keys[0]), 1400, 1750)
        for pics in body.xpath('.//*[contains(@class,"jdgm-rev__pics")]'):   # customer review photos are theirs, not ours to invent
            if pics.xpath('.//img[@data-slot]'):
                pics.getparent().remove(pics)
    for cls, fn, rw, rh in REAL_IMAGES:
        if os.path.exists(os.path.join(SITE, "assets", "img", fn)):
            idx = None
            if "#" in cls:
                cls, idx = cls.split("#")
                idx = int(idx)
            conts = body.xpath(f".//*[{has_cls(cls)}]")
            if idx is not None:
                conts = conts[idx:idx + 1]
            for cont in conts:
                for im in cont.xpath(".//img[not(@class='sk-hover')]")[:1]:
                    im.set("src", "/assets/img/" + fn)
                    im.set("width", str(rw))
                    im.set("height", str(rh))
                    im.attrib.pop("data-slot", None)
                    cont.set("class", (cont.get("class") or "") + " sk-real")

    # 1. product cards: photo slider (full-length model first, 4:5 so nothing is cut) + selectable colour dots
    _ARR = "M11.03 3.97a.75.75 0 0 1 0 1.06l-6.22 6.22H21a.75.75 0 0 1 0 1.5H4.81l6.22 6.22a.75.75 0 1 1-1.06 1.06l-7.5-7.5a.75.75 0 0 1 0-1.06l7.5-7.5a.75.75 0 0 1 1.06 0Z"   # skims.com card arrow
    _arrow = lambda d: ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path fill-rule="evenodd" clip-rule="evenodd"' + ("" if d < 0 else ' transform="matrix(-1 0 0 1 24 0)"') + ' d="' + _ARR + '"/></svg>')
    for card in body.xpath(f".//div[{has_cls('vm-pcard')}]"):
        link = card.xpath('.//a[contains(@href,"/products/")]')
        h = link[0].get("href").split("/products/")[-1].split("?")[0] if link else ""
        card.set("data-sk-h", h)
        a = card.xpath(f'.//div[{has_cls("vm-pcard__media")}]//a')
        keys = CARD_SETS.get(h)
        if a and keys:
            an = a[0]
            media = an.getparent()
            href = an.get("href")
            first = an.xpath(".//img")
            alt0 = (first[0].get("alt") if first else "") or (PRODUCTS.get(h, {}).get("title", ""))
            for im in an.xpath(".//img"):
                sid = im.get("data-slot")
                if sid:
                    SLOTS[:] = [r for r in SLOTS if r["id"] != sid]
            track = etree.Element("div")
            track.set("class", "sk-cs__track")
            for i, k in enumerate(keys):
                sl = etree.SubElement(track, "a")
                sl.set("class", "sk-cs__slide"); sl.set("href", href); sl.set("tabindex", "-1")
                if i:
                    sl.set("aria-hidden", "true")
                im = etree.SubElement(sl, "img")
                im.set("src", "/assets/img/card/%s.jpg" % k); im.set("alt", alt0 if i == 0 else "")
                im.set("width", "800"); im.set("height", "1000")
                if i:
                    im.set("loading", "lazy"); im.set("decoding", "async")
            an.addprevious(track)
            media.remove(an)
            media.set("data-sk-cs", "1")
            if len(keys) > 1:
                for d, cl, lab in ((-1, "sk-cs__prev", "Previous photo"), (1, "sk-cs__next", "Next photo")):
                    bt = etree.SubElement(media, "button")
                    bt.set("type", "button"); bt.set("class", "sk-cs__btn " + cl); bt.set("aria-label", lab)
                    bt.append(H.fromstring(_arrow(d)))
                # arrows sit before the badge / quick-add in the DOM so those stay on top
                for bt in media.xpath('./button[contains(@class,"sk-cs__btn")]'):
                    track.addnext(bt)
        prod = PRODUCTS.get(h)
        if prod:
            cols = [o for o in prod["options"] if o["name"].lower().startswith(("color", "colour", "shade"))]
            if cols and len(cols[0]["values"]) > 1:
                sw = etree.Element("div")
                sw.set("class", "sk-swatches")
                vals = cols[0]["values"][:6]
                dflt = next((v for v in vals if v.lower() == DEFAULT_COLOUR.get(h, "")), vals[0])
                for v in vals:
                    sp = etree.SubElement(sw, "button")
                    sp.set("type", "button"); sp.set("class", "sk-sw" + (" is-on" if v == dflt else ""))
                    sp.set("style", f"background:{swatch_hex(v)}")
                    sp.set("title", v); sp.set("aria-label", "Colour: " + v.title()); sp.set("aria-pressed", "true" if v == dflt else "false")
                    sp.set("data-c", v)
                nm = etree.SubElement(sw, "span")
                nm.set("class", "sk-sw__name"); nm.text = dflt.title()
                card.set("data-sk-colour", dflt)
                rating = card.xpath(f"./span[{has_cls('vm-rating')}]")
                if rating:
                    rating[0].addprevious(sw)
                else:
                    card.append(sw)
    # 1b. cards, Skims anatomy: the SALE tag leaves the photo and becomes a text line under the colour dots; the quick-add icon is Skims' bag-plus
    _qa = open(os.path.join(HERE, "sk_quickadd.svg"), encoding="utf8").read()
    for card in body.xpath(f".//div[{has_cls('vm-pcard')}]"):
        for bd in card.xpath(f".//span[{has_cls('vm-pcard__badge')}]"):
            if bd.getparent() is not card:
                nm = card.xpath(f"./div[not({has_cls('vm-pcard__media')})][not({has_cls('sk-swatches')})][not({has_cls('vm-pcard__pricerow')})]")
                if nm:
                    bd.getparent().remove(bd)
                    nm[0].addprevious(bd)
        for sv in card.xpath(f".//form[{has_cls('vm-pcard__add')}]//svg"):
            sv.getparent().replace(sv, H.fromstring(_qa))
    # 2. mega menu: photo tile next to the links
    for panel in body.xpath(f".//div[{has_cls('vm-header__panel')}]"):
        links = panel.xpath("./a")
        if len(links) < 2:
            continue
        first = links[0]
        tile = etree.Element("a")
        tile.set("class", "sk-mega__tile")
        tile.set("href", first.get("href") or "#")
        mim = mk_img(800, 1000, first.text_content().strip(), page_key, "header mega menu", record=(page_key == "/"))
        mfn = MEGA_IMAGES.get((first.get("href") or "").split("?")[0])
        if mfn and os.path.exists(os.path.join(SITE, "assets", "img", mfn)):
            sid = mim.get("data-slot")
            SLOTS[:] = [r for r in SLOTS if r["id"] != sid]
            mim.attrib.pop("data-slot", None)
            mim.set("src", "/assets/img/" + mfn)
            mim.set("width", "640"); mim.set("height", "800")
            mim.set("loading", "lazy"); mim.set("decoding", "async")   # phones never show the desktop dropdowns, so they never fetch these
        wrap = etree.SubElement(tile, "div"); wrap.set("class", "sk-mega__img"); wrap.append(mim)
        cap = etree.SubElement(tile, "span")
        cap.text = first.text_content().strip()
        panel.append(tile)
        panel.set("class", (panel.get("class") or "") + " sk-mega")
        for a_ in links[1:]:
            ifn = MEGA_ITEM_IMAGES.get((a_.get("href") or "").split("?")[0])
            if ifn and os.path.exists(os.path.join(SITE, "assets", "img", ifn)):
                a_.set("data-sk-img", "/assets/img/" + ifn)
    # 2b. burger menu (phones and tablets): the same photo tile inside each group, so the menu looks like the desktop dropdown
    for det in body.xpath(f".//div[{has_cls('vm-header__mobile')}]/details"):
        links = det.xpath("./a")
        if len(links) < 2 or det.xpath("./a[contains(@class,'sk-mega__tile')]"):
            continue
        sm = det.xpath("./summary")
        # the first mobile link repeats the group name (the group page); the desktop panel starts at the next link, which is what MEGA_IMAGES is keyed on
        skip = 1 if (sm and " ".join(sm[0].text_content().split()) == " ".join(links[0].text_content().split())) else 0
        first = links[skip]
        mfn = MEGA_IMAGES.get((first.get("href") or "").split("?")[0])
        if not (mfn and os.path.exists(os.path.join(SITE, "assets", "img", mfn))):
            continue
        tile = etree.Element("a")
        tile.set("class", "sk-mega__tile"); tile.set("href", first.get("href") or "#")
        wrap = etree.SubElement(tile, "div"); wrap.set("class", "sk-mega__img")
        mim = etree.SubElement(wrap, "img")
        mim.set("src", "/assets/img/" + mfn); mim.set("alt", ""); mim.set("width", "640"); mim.set("height", "800"); mim.set("loading", "lazy")
        cap = etree.SubElement(tile, "span"); cap.text = first.text_content().strip()
        inner = etree.Element("div"); inner.set("class", "sk-mnav__body")     # a <details> ignores display:grid in older browsers, so the layout lives on this wrapper
        for a_ in det.xpath("./a"):
            inner.append(a_)
        inner.append(tile)
        det.append(inner)
        det.set("class", (det.get("class") or "") + " sk-mnav")
    # 3. hero: video loop slot + pause button
    for media in body.xpath(f".//div[{has_cls('vm-hero__media')}]"):
        if os.path.exists(os.path.join(SITE, "assets", "img", "hero-desktop.jpg")):
            himg = media.xpath(".//img")
            if himg:
                himg[0].set("src", "/assets/img/hero-desktop.jpg")
                himg[0].set("width", "2600")
                himg[0].set("height", "1346")
                himg[0].attrib.pop("data-slot", None)
                if os.path.exists(os.path.join(SITE, "assets", "img", "hero-mobile.jpg")) and himg[0].getparent().tag != "picture":
                    pic = etree.Element("picture")
                    so = etree.SubElement(pic, "source")
                    so.set("media", "(max-width: 989px) and (orientation: portrait)")
                    so.set("srcset", "/assets/img/hero-mobile.jpg")
                    so.set("width", "1080"); so.set("height", "1923")
                    himg[0].getparent().replace(himg[0], pic)
                    pic.append(himg[0])
            sec = media.xpath('ancestor::section[contains(@class,"vm-hero")]')
            if sec:
                sec[0].set("class", (sec[0].get("class") or "") + " sk-hero-real")
        poster = placeholder_uri(1600, 900, "hero loop video · 16:9 desktop + 9:16 phone · 8 to 10 s · muted", 3, kind="video")
        src_tag = '<source src="/assets/video/hero-loop.mp4" type="video/mp4">' if os.path.exists(os.path.join(SITE, "assets", "video", "hero-loop.mp4")) else ""
        html_str = ('<div class="sk-hero-vid"><video class="sk-hero-video" autoplay muted loop playsinline preload="metadata" poster="' + poster + '">'
                    + src_tag + '</video>'
                    '<button type="button" class="sk-hero-pause" aria-label="Pause video"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><rect x="6" y="5" width="4" height="14"/><rect x="14" y="5" width="4" height="14"/></svg></button></div>')
        frag = H.fromstring(html_str)
        media.append(frag)
        if page_key == "/":
            _counter["n"] += 1
            SLOTS.append({"id": f"VID-{_counter['n']:04d}", "page": page_key, "where": "hero background loop", "ratio": "16:9 + 9:16", "alt": "muted loop, 8 to 10 seconds"})



def pdp_image_loading(body):
    """Product pages: the first gallery photo is fetched first (it is the largest thing on the first screen);
    every other image below the header waits until it is near the screen. The payment icons on Buy now stay as they are."""
    hdr = set(body.xpath(".//header//img"))
    slides = body.xpath(f".//div[{has_cls('vm-gallery__slide')}]//img")
    first = slides[0] if slides else None
    for img in body.xpath(".//img"):
        if img in hdr or img.get("loading") or img.get("fetchpriority"):
            continue
        if img is first:
            img.set("fetchpriority", "high")
        elif "velomora-pay-" not in (img.get("src") or ""):
            img.set("loading", "lazy"); img.set("decoding", "async")


def transform(raw_html, page_key):
    doc = H.fromstring(raw_html)
    title = (doc.findtext(".//title") or "Velomora").strip()
    mdesc = doc.xpath('//meta[@name="description"]/@content')
    mdesc = mdesc[0] if mdesc else ""
    body = doc.xpath("//body")[0]
    for bad in body.xpath(".//script|.//noscript|.//iframe|.//style|.//link|.//object|.//embed"):
        if bad.tag == "style" and bad.xpath("ancestor::main") and "jdgm" not in (bad.text or ""):
            continue
        if bad.tag == "script" and page_key == "/pages/reviews" and "vr-grid" in (bad.text or ""):
            continue  # the page's own reviews grid script: popup + "Show more" (loads every review from Judge.me, as live)
        bad.getparent().remove(bad)
    # Dawn accessibility message list at the end of body
    for ul in body.xpath("./ul[contains(., 'full page refresh')]"):
        body.remove(ul)
    for el in body.xpath('.//*[contains(@class,"shopify-section-group-footer-group") and contains(@id,"gift_box")]'):
        el.getparent().remove(el)
    for v in body.xpath(".//video"):
        fix_video(v, page_key)
    for src_el in body.xpath(".//source"):
        par = src_el.getparent()
        idx = par.index(src_el)
        for k, ch in enumerate(list(src_el)):
            par.insert(idx + 1 + k, ch)
        if src_el.tail and src_el.tail.strip():
            par.insert(idx + 1, etree.Comment(""))
        par.remove(src_el)
    for img in body.xpath(".//img"):
        fix_img(img, page_key)
    for a in body.xpath(".//a"):
        clean_href(a)
    for f in body.xpath(".//form"):
        act = f.get("action") or ""
        f.set("action", act.replace("https://velomora.com", ""))
    enhance(body, page_key)
    apply_section_order(body, page_key)
    for box in body.xpath('.//form[contains(@class,"vm-sr-checkout")]//div[contains(@class,"shiprocket-headless")]'):
        frag = H.fromstring('<div><button type="submit" class="vm-btn vm-btn--primary vm-buynow"><span>BUY NOW</span>'
                            '<span class="vm-buynow__pay"><img src="/assets/svg/velomora-pay-gpay.svg" alt="GPay">'
                            '<img src="/assets/svg/velomora-pay-phonepe.png" alt="PhonePe">'
                            '<img src="/assets/svg/velomora-pay-paytm.png" alt="Paytm"></span></button>'
                            '<div class="vm-buynow__by">Powered by Shiprocket</div></div>')
        par = box.getparent()
        for ch in list(frag):
            par.insert(par.index(box), ch)
        par.remove(box)
    if page_key.startswith("/products/"):
        pdp_image_loading(body)
    inner = "".join(H.tostring(ch, encoding="unicode") for ch in body)
    inner = inner.replace("https://velomora.com/", "/").replace("//velomora.com/", "/")
    bodycls = body.get("class") or "vm"
    return title, mdesc, bodycls, inner


# Layout editor (drag and drop sections in the browser, see assets/js/sk-layout.js). Set False before a real hand-off.
LAYOUT_EDITOR = False
_OF = os.path.join(HERE, "section_order.json")
try:
    ORDERS = json.load(open(_OF, encoding="utf8")) if os.path.exists(_OF) else {}
except ValueError:
    ORDERS = {}


def apply_section_order(body, page_key):
    """Remember the theme's default section order on <main data-sk-default> and bake the saved order (section_order.json) into the page."""
    mains = body.xpath(".//main")
    if not mains:
        return
    main = mains[0]
    kids = list(main)
    secs = [c for c in kids if isinstance(c.tag, str) and "shopify-section" in (c.get("class") or "").split()]
    if len(secs) < 2:
        return
    ids = [(c.get("id") or "").replace("shopify-section-", "", 1) for c in secs]
    if "" in ids or len(set(ids)) != len(ids):
        return
    pos = [kids.index(c) for c in secs]
    if pos != list(range(pos[0], pos[0] + len(pos))):
        return  # sections are not one contiguous block: leave the page alone
    if page_key.split("?")[0].startswith("/products/"):
        rank = {n: i for i, n in enumerate(PDP_ORDER)}
        keyed = sorted(zip(ids, secs), key=lambda t: rank.get(t[0].split("__")[-1], 99))
        if [t[0] for t in keyed] != ids:
            for c in secs:
                main.remove(c)
            for k, (i_, c) in enumerate(keyed):
                main.insert(pos[0] + k, c)
            ids = [t[0] for t in keyed]
            secs = [t[1] for t in keyed]
    main.set("data-sk-default", ",".join(ids))
    want = ORDERS.get(page_key.split("?")[0])
    if not want:
        return
    byid = dict(zip(ids, secs))
    new = [i for i in want if i in byid]
    new += [i for i in ids if i not in new]
    if new == ids:
        return
    for c in secs:
        main.remove(c)
    for k, i in enumerate(new):
        main.insert(pos[0] + k, byid[i])


SHELL = """<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/assets/svg/velomora-logo-footer.svg">
<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/barlow-condensed-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/base.css">
<link rel="stylesheet" href="/assets/css/velomora.css">
<link rel="stylesheet" href="/assets/css/component-cart-items.css">
<link rel="stylesheet" href="/assets/css/component-predictive-search.css">
<link rel="stylesheet" href="/assets/css/skims.css?v={ver}">
{layout_head}</head>
<body class="{bodycls} sk sk-top">
{inner}
<div class="sk-note" aria-hidden="true">Design skeleton · same content as the live site · images are placeholders</div>
<script>
window.vmMoneyFormat = "₹{{amount}}";
window.vmStrings = {{ addedToBag: "Added to bag", cartError: "Something went wrong", addToCartPrice: "Add to cart · [price]", soldOut: "Sold out", percentOff: "[pct]% off", searchAll: "See all results for “[q]”", searchNone: "No products for “[q]”. Search everything" }};
window.shopUrl = location.origin;
window.routes = {{ cart_add_url: '/cart/add', cart_change_url: '/cart/change', cart_update_url: '/cart/update', cart_url: '/cart', predictive_search_url: '/search/suggest' }};
</script>
<script>window.skOptions = {opts};</script>
<script>window.skCards = {cards};</script>
<script src="/assets/js/velomora.js"></script>
<script src="/assets/js/skeleton.js?v={ver}"></script>
<script src="/assets/js/sk-enhance.js?v={ver}"></script>
<script src="/assets/js/sk-cards.js?v={ver}"></script>
{layout_body}</body>
</html>
"""


def all_urls():
    import fetch
    return [u for u in fetch.url_list() if not u.startswith("/products.json")]


def main():
    ver = str(int(max(os.path.getmtime(os.path.join(SITE, "assets", p)) for p in ("css/skims.css", "css/sk-home.css", "css/sk-home-try.css", "js/sk-home-try.js", "js/skeleton.js", "js/sk-enhance.js", "css/sk-layout.css", "js/sk-layout.js", "css/sk-pdp.css", "js/sk-pdp.js") if os.path.exists(os.path.join(SITE, "assets", p)))))
    only = sys.argv[1:] or None
    built = 0
    for u in all_urls():
        fn = os.path.join(RAW, slug(u.replace("?", "_")))
        if not os.path.exists(fn):
            continue
        outf, _ = out_path(u)
        if only and not any((o[1:] == u) if o.startswith("=") else (o in u) for o in only):
            continue  # "=/" builds exactly the home page, "products" builds every url containing it
        raw = open(fn, encoding="utf8").read()
        title, desc, bodycls, inner = transform(raw, u)
        html = SHELL.format(title=htmllib.escape(title),
                            desc=desc.replace('"', "&quot;"), bodycls=bodycls, inner=inner, ver=ver, opts=OPTS_JSON, cards=CARDS_JSON,
                            layout_head=((f'<link rel="stylesheet" href="/assets/css/sk-cards.css?v={ver}">\n') + (f'<link rel="stylesheet" href="/assets/css/sk-home.css?v={ver}">\n<link rel="stylesheet" href="/assets/css/sk-home-try.css?v={ver}">\n<script src="/assets/js/sk-home-try.js?v={ver}"></script>\n' if u == '/' else '') + (f'<link rel="stylesheet" href="/assets/css/sk-pdp.css?v={ver}">\n' if u.startswith('/products/') else '') + (f'<link rel="stylesheet" href="/assets/css/sk-tools.css?v={ver}">\n' if u.startswith('/pages/') else '') + (f'<link rel="stylesheet" href="/assets/css/sk-layout.css?v={ver}">\n' if LAYOUT_EDITOR else '')),
                            layout_body=((f'<script src="/assets/js/sk-pdp.js?v={ver}"></script>\n' if u.startswith('/products/') else '') + (f'<script src="/assets/js/sk-layout.js?v={ver}"></script>\n' if LAYOUT_EDITOR else '')))
        dest = os.path.join(SITE, outf)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf8").write(html)
        built += 1
    if not only:  # a partial build would overwrite the table with just its own pages
        with open(os.path.join(HERE, "image_slots.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=["id", "page", "where", "ratio", "alt"])
            w.writeheader()
            w.writerows(SLOTS)
    print("built", built, "pages;", len(SLOTS), "image slots")


if __name__ == "__main__":
    main()
