"""Write site/_pages.html (browse list) and IMAGE-SLOTS.csv summary. python -I -X utf8 make_index.py"""
import csv, collections, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
site = os.path.join(ROOT, "site")
rows = list(csv.DictReader(open(os.path.join(HERE, "image_slots.csv"), encoding="utf-8-sig")))
open(os.path.join(ROOT, "IMAGE-SLOTS.csv"), "w", encoding="utf-8-sig", newline="").write(
    open(os.path.join(HERE, "image_slots.csv"), encoding="utf-8-sig").read())
kinds = collections.Counter()
for r in rows:
    p = r["page"]
    kinds["home" if p == "/" else p.split("/")[1]] += 1
print(len(rows), dict(kinds))

pages = []
for root, _, files in os.walk(site):
    for f in files:
        if f.endswith(".html") and not f.startswith("_"):
            p = os.path.relpath(os.path.join(root, f), site).replace("\\", "/")
            pages.append("/" if p == "index.html" else "/" + p[:-5])
arts = sorted(u for u in pages if u.startswith("/blogs/journal/"))
groups = collections.OrderedDict([
    ("Home", [u for u in pages if u == "/"]),
    ("Collections", sorted(u for u in pages if u.startswith("/collections/"))),
    ("Products", sorted(u for u in pages if u.startswith("/products/"))),
    ("Pages", sorted(u for u in pages if u.startswith("/pages/"))),
    ("Policies and cart", sorted(u for u in pages if u.startswith("/policies/") or u == "/cart")),
    ("Journal index", sorted(u for u in pages if re.match(r"^/blogs/journal(-page-\d+)?$", u))),
    ("Journal articles (%d)" % len(arts), arts),
])
h = ['<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Velomora skeleton: all pages</title>',
     '<style>body{font:16px/1.6 "Hanken Grotesk",system-ui,sans-serif;background:#fbf7f3;color:#2b1b1a;margin:0;padding:40px 24px}main{max-width:980px;margin:auto}h1{font:400 48px/1.05 "Instrument Serif",serif;color:#4d3132}h2{font:400 26px "Instrument Serif",serif;color:#4d3132;margin:36px 0 10px}a{color:#7e4a41;display:inline-block;margin:3px 14px 3px 0;font-size:14px}p{color:#6e5350}</style><main>',
     '<h1>Velomora website skeleton</h1><p>Same content as velomora.com, new design and feel. Images are labelled placeholders. This list is only for browsing the skeleton; it is not part of the site.</p>']
for g, us in groups.items():
    if not us:
        continue
    if g.startswith("Journal articles"):
        h.append(f"<h2>{g}</h2><details><summary>Show all</summary>" + "".join(f'<a href="{u}">{u.split("/")[-1]}</a>' for u in us) + "</details>")
    else:
        h.append(f"<h2>{g}</h2>" + "".join(f'<a href="{u}">{"home" if u == "/" else u}</a>' for u in us))
h.append("</main>")
open(os.path.join(site, "_pages.html"), "w", encoding="utf8").write("\n".join(h))
print("index written", sum(len(v) for v in groups.values()))
