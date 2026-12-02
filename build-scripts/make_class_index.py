"""Builds docs/inventories/SK-CLASS-INDEX.md: every new `sk-*` class and `data-sk-*` attribute, where it is styled (CSS), where JS touches it, and on how many pages it appears.
python -X utf8 make_class_index.py <output_dir>"""
import glob, pathlib, re, sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)

CSS = ["skims.css", "sk-cards.css", "sk-pdp.css", "sk-tools.css", "sk-layout.css"]
JS = ["sk-enhance.js", "sk-pdp.js", "sk-cards.js", "skeleton.js", "sk-layout.js"]
CLS = re.compile(r"(?<![\w-])\.?(sk-[a-z0-9_]+(?:[-_][a-z0-9_]+)*)")
ATTR = re.compile(r"(data-sk-[a-z0-9-]+)")

in_css, in_js = defaultdict(set), defaultdict(set)
attr_js = defaultdict(set)
for f in CSS:
    t = (SITE / "assets/css" / f).read_text(encoding="utf8", errors="ignore")
    for m in re.finditer(r"\.(sk-[A-Za-z0-9_-]+)", t):
        in_css[m.group(1)].add(f)
    for m in ATTR.finditer(t):
        attr_js[m.group(1)].add(f)
for f in JS:
    t = (SITE / "assets/js" / f).read_text(encoding="utf8", errors="ignore")
    for m in re.finditer(r"(?<![\w-])(sk-[A-Za-z0-9_-]+)", t):
        in_js[m.group(1)].add(f)
    for m in ATTR.finditer(t):
        attr_js[m.group(1)].add(f)

pages = defaultdict(int); attr_pages = defaultdict(int); total = 0
for f in glob.glob(str(SITE / "**" / "*.html"), recursive=True):
    if f.endswith("_pages.html"): continue
    total += 1
    t = open(f, encoding="utf8", errors="ignore").read()
    seen = set()
    for m in re.finditer(r'class="([^"]*)"', t):
        for c in m.group(1).split():
            if c.startswith("sk-"): seen.add(c)
    for c in seen: pages[c] += 1
    for a in set(ATTR.findall(t)): attr_pages[a] += 1

names = sorted(set(in_css) | set(in_js) | set(pages))
names = [n for n in names if n.startswith("sk-")]
L = ["# Index of the new `sk-*` classes and `data-sk-*` attributes", "",
     f"Machine-made from `preview-site/` ({total} pages) and `theme-files/`. Classes that start with `vm-` belong to the live theme and are not listed. "
     "\"CSS\" = files that style it, \"JS\" = files that create or read it, \"pages\" = number of pages whose HTML carries it. "
     "A class with pages = 0 but a JS entry is created at run time by the script.", "",
     "| class | CSS | JS | pages |", "|---|---|---|---|"]
for n in names:
    L.append(f"| `{n}` | {', '.join(sorted(in_css.get(n, [])))} | {', '.join(sorted(in_js.get(n, [])))} | {pages.get(n, 0)} |")
L += ["", f"## Data attributes ({len(set(attr_js) | set(attr_pages))})", "", "| attribute | used in (CSS / JS) | pages |", "|---|---|---|"]
for a in sorted(set(attr_js) | set(attr_pages)):
    L.append(f"| `{a}` | {', '.join(sorted(attr_js.get(a, [])))} | {attr_pages.get(a, 0)} |")
(OUT / "SK-CLASS-INDEX.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("classes", len(names), "attrs", len(set(attr_js) | set(attr_pages)), "pages", total)
