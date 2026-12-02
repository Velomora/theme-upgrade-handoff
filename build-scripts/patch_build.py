"""One-off patch of build.py: hero video slot, card hover photo + shade dots, mega-menu photo tiles,
product option data for quick add, font preload. Run once: python -I -X utf8 patch_build.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "build.py")
s = open(p, encoding="utf8").read()
if "ENHANCE-PATCH" in s:
    raise SystemExit("already patched")

helpers = '''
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
OPTS_JSON = json.dumps({h: {"options": v["options"]} for h, v in PRODUCTS.items()}, ensure_ascii=False).replace("</", "<\\\\/")

SWATCH = [("black", "#1f1d1b"), ("brown", "#7a5240"), ("caramel", "#b07c55"), ("beige", "#dcc6ab"), ("nude", "#e3c4a8"),
          ("skin", "#e0b99a"), ("white", "#f3f0ec"), ("grey", "#9a948d"), ("gray", "#9a948d")]


def swatch_hex(name):
    n = name.lower()
    for k, v in SWATCH:
        if k in n:
            return v
    return "#cfc9c2"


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


def enhance(body, page_key):
    # 1. product cards: hover photo + colour dots
    for card in body.xpath(f".//div[{has_cls('vm-pcard')}]"):
        a = card.xpath(f'.//div[{has_cls("vm-pcard__media")}]//a')
        if a:
            first = a[0].xpath(".//img")
            if first:
                hov = mk_img(800, 1000, "Second photo, shows on hover", page_key, "vm-pcard__media")
                hov.set("class", "sk-hover")
                first[0].addnext(hov)
        link = card.xpath('.//a[contains(@href,"/products/")]')
        h = link[0].get("href").split("/products/")[-1].split("?")[0] if link else ""
        prod = PRODUCTS.get(h)
        if prod:
            cols = [o for o in prod["options"] if o["name"].lower().startswith(("color", "colour", "shade"))]
            if cols and len(cols[0]["values"]) > 1:
                sw = etree.Element("div")
                sw.set("class", "sk-swatches")
                for v in cols[0]["values"][:6]:
                    sp = etree.SubElement(sw, "span")
                    sp.set("style", f"background:{swatch_hex(v)}")
                    sp.set("title", v)
                rating = card.xpath(f"./span[{has_cls('vm-rating')}]")
                if rating:
                    rating[0].addprevious(sw)
                else:
                    card.append(sw)
    # 2. mega menu: photo tile next to the links
    for panel in body.xpath(f".//div[{has_cls('vm-header__panel')}]"):
        links = panel.xpath("./a")
        if len(links) < 2:
            continue
        first = links[0]
        tile = etree.Element("a")
        tile.set("class", "sk-mega__tile")
        tile.set("href", first.get("href") or "#")
        tile.append(mk_img(800, 1000, first.text_content().strip(), page_key, "header mega menu", record=(page_key == "/")))
        cap = etree.SubElement(tile, "span")
        cap.text = first.text_content().strip()
        panel.append(tile)
        panel.set("class", (panel.get("class") or "") + " sk-mega")
    # 3. hero: video loop slot + pause button
    for media in body.xpath(f".//div[{has_cls('vm-hero__media')}]"):
        poster = placeholder_uri(1600, 900, "hero loop video · 16:9 desktop + 9:16 phone · 8 to 10 s · muted", 3, kind="video")
        frag = H.fromstring(
            '<div class="sk-hero-vid"><video class="sk-hero-video" autoplay muted loop playsinline preload="metadata" poster="%s">'
            '<source src="/assets/video/hero-loop.mp4" type="video/mp4"></video>'
            '<button type="button" class="sk-hero-pause" aria-label="Pause video"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><rect x="6" y="5" width="4" height="14"/><rect x="14" y="5" width="4" height="14"/></svg></button></div>' % poster)
        media.append(frag)
        if page_key == "/":
            _counter["n"] += 1
            SLOTS.append({"id": f"VID-{_counter['n']:04d}", "page": page_key, "where": "hero background loop", "ratio": "16:9 + 9:16", "alt": "muted loop, 8 to 10 seconds"})

'''
s = s.replace("def transform(raw_html, page_key):", helpers + "\n\ndef transform(raw_html, page_key):")
s = s.replace('    for box in body.xpath(\'.//form[contains(@class,"vm-sr-checkout")]', '    enhance(body, page_key)\n    for box in body.xpath(\'.//form[contains(@class,"vm-sr-checkout")]')
s = s.replace('<link rel="stylesheet" href="/assets/css/base.css">',
              '<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
              '<link rel="preload" href="/assets/fonts/barlow-condensed-800.woff2" as="font" type="font/woff2" crossorigin>\n'
              '<link rel="stylesheet" href="/assets/css/base.css">')
s = s.replace('<script src="/assets/js/velomora.js"></script>',
              '<script>window.skOptions = {opts};</script>\n<script src="/assets/js/velomora.js"></script>')
s = s.replace('<script src="/assets/js/skeleton.js?v={ver}"></script>',
              '<script src="/assets/js/skeleton.js?v={ver}"></script>\n<script src="/assets/js/sk-enhance.js?v={ver}"></script>')
s = s.replace('inner=inner, ver=ver)', 'inner=inner, ver=ver, opts=OPTS_JSON)')
s = s.replace('("css/skims.css", "js/skeleton.js")', '("css/skims.css", "js/skeleton.js", "js/sk-enhance.js")')
open(p, "w", encoding="utf8").write(s)
print("patched")
