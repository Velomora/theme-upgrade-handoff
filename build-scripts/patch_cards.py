"""One-off patch of build.py for the product-card work (2 Dec 2026):
full-length first photo in a 4:5 frame (nothing is cut), a photo slider with minimal arrows + swipe on every card,
selectable colour dots, quick shop with all options (data in window.skCards). Idempotent."""
import pathlib, re
p = pathlib.Path(__file__).parent / "build.py"
s = p.read_text(encoding="utf8")

# ---- A. CARD_IMAGES -> the new 4:5 first photos; CARD_SETS / COLOUR_SETS ----
a = s.index("CARD_IMAGES = {")
b = s.index("\n}\n", a) + 3
new_cards = '''CARD_IMAGES = {  # product handle -> (file, w, h): the first photo of every card (a full-length standing model, 4:5, so the frame never cuts it)
    "strapless-adhesive-bra": ("card/bra1.jpg", 800, 1000),
    "breast-uplift": ("card/bunny1.jpg", 800, 1000),
    "medical-grade-nipple-cover": ("card/nip1.jpg", 800, 1000),
    "boob-tapes": ("card/tape1.jpg", 800, 1000),
    "butterfly-lace-up-stick-on-bra": ("card/lace1.jpg", 800, 1000),
    "bio-glue-silicone-nipple-cover": ("card/bio0.jpg", 800, 1000),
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
    "medical-grade-nipple-cover": ["nip1", "gk1", "nip3", "nip4", "nip2"],
    "bio-glue-silicone-nipple-cover": ["bio0", "bio2", "bio1", "bio3"],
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
'''
if "CARD_SETS = {" not in s:
    s = s[:a] + new_cards + s[b:]

# ---- B. product data: price, compare price, clean option names, swatch colours -> window.skCards ----
old = 'OPTS_JSON = json.dumps({h: {"options": v["options"]} for h, v in PRODUCTS.items()}, ensure_ascii=False).replace("</", "<\\\\/")'
assert old in s, "OPTS_JSON line not found"
if "CARDS_JSON" not in s:
    add = old + '''


def _clean_opt(name):
    n = re.sub(r"[^\\w &/()+.,'-]", "", name, flags=re.U).strip()
    low = n.lower()
    if "nipple cover" in low and len(n) > 24: return "Nipple covers"
    if "uplift" in low and len(n) > 24: return "Uplift and adhesive bra"
    if "shapewear" in low and len(n) > 24: return "Shapewear"
    return re.sub(r"\\s+", " ", n)
'''
    s = s.replace(old, add)
    # CARDS_JSON is built after CARD_SETS / swatch_hex exist: append right after swatch_hex()
    anchor = 'def mk_img(w, h, label, page_key, where, kind="img", record=True):'
    cards_build = '''def _build_cards_json():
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
        }
    return json.dumps(out, ensure_ascii=False).replace("</", "<\\\\/")


CARDS_JSON = _build_cards_json()


'''
    s = s.replace(anchor, cards_build + anchor, 1)

# ---- C. card builder: slider instead of the hover photo; colour dots as buttons ----
a = s.index("    # 1. product cards: hover photo + colour dots")
b = s.index("    # 2. mega menu: photo tile next to the links")
new_block = '''    # 1. product cards: photo slider (full-length model first, 4:5 so nothing is cut) + selectable colour dots
    _arrow = lambda d: ('<svg viewBox="0 0 12 24" aria-hidden="true" focusable="false"><path d="' + ("M10 2 2 12l8 10" if d < 0 else "M2 2l8 10-8 10") + '"/></svg>')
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
                for i, v in enumerate(cols[0]["values"][:6]):
                    sp = etree.SubElement(sw, "button")
                    sp.set("type", "button"); sp.set("class", "sk-sw" + (" is-on" if i == 0 else ""))
                    sp.set("style", f"background:{swatch_hex(v)}")
                    sp.set("title", v); sp.set("aria-label", "Colour: " + v.title()); sp.set("aria-pressed", "true" if i == 0 else "false")
                    sp.set("data-c", v)
                nm = etree.SubElement(sw, "span")
                nm.set("class", "sk-sw__name"); nm.text = cols[0]["values"][0].title()
                card.set("data-sk-colour", cols[0]["values"][0])
                rating = card.xpath(f"./span[{has_cls('vm-rating')}]")
                if rating:
                    rating[0].addprevious(sw)
                else:
                    card.append(sw)
'''
if "sk-cs__track" not in s:
    s = s[:a] + new_block + s[b:]

# ---- D. head: global cards css, script data and js ----
if "sk-cards.css" not in s:
    old_head = "layout_head=((f'<link rel=\"stylesheet\" href=\"/assets/css/sk-pdp.css?v={ver}\">\\n' if u.startswith('/products/') else '')"
    assert old_head in s, "layout_head not found"
    s = s.replace(old_head, "layout_head=((f'<link rel=\"stylesheet\" href=\"/assets/css/sk-cards.css?v={ver}\">\\n') + (f'<link rel=\"stylesheet\" href=\"/assets/css/sk-pdp.css?v={ver}\">\\n' if u.startswith('/products/') else '')", 1)
if "window.skCards" not in s:
    old_opts = "<script>window.skOptions = {opts};</script>"
    assert old_opts in s
    s = s.replace(old_opts, old_opts + "\n<script>window.skCards = {cards};</script>", 1)
    s = s.replace("ver=ver, opts=OPTS_JSON,", "ver=ver, opts=OPTS_JSON, cards=CARDS_JSON,", 1)
if "sk-cards.js" not in s:
    old_js = '<script src="/assets/js/sk-enhance.js?v={ver}"></script>'
    assert old_js in s
    s = s.replace(old_js, old_js + '\n<script src="/assets/js/sk-cards.js?v={ver}"></script>', 1)

p.write_text(s, encoding="utf8")
print("patched build.py")
