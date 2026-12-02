"""Print a compact outline of a section in a raw page: python outline.py raw/home.html hero [maxdepth]"""
import sys
from lxml import html as H

SKIP = {"script", "style", "noscript", "svg", "path", "template"}


def walk(el, depth, maxd, out):
    if not isinstance(el.tag, str) or el.tag in SKIP:
        return
    cls = (el.get("class") or "").split()
    c = ".".join(cls[:2])
    own = (el.text or "").strip()
    attrs = ""
    for a in ("href", "src", "alt", "data-src", "value", "aria-label", "type", "name"):
        v = el.get(a)
        if v:
            attrs += f' {a}="{v[:70]}"'
    kids = [k for k in el if isinstance(k.tag, str) and k.tag not in SKIP]
    line = "  " * depth + f"<{el.tag}{'.' + c if c else ''}{attrs}>"
    if own:
        line += " " + own[:120]
    out.append(line)
    if depth < maxd:
        for k in kids:
            walk(k, depth + 1, maxd, out)
            t = (k.tail or "").strip()
            if t:
                out.append("  " * (depth + 1) + "~ " + t[:100])


def main():
    path, key = sys.argv[1], sys.argv[2]
    maxd = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    doc = H.fromstring(open(path, encoding="utf8").read())
    for sec in doc.xpath('//*[@id]'):
        sid = sec.get("id")
        if sid.endswith("__" + key) or sid == key or sid.endswith(key):
            out = []
            walk(sec, 0, maxd, out)
            print("\n".join(out))
            return
    print("not found; ids:", [s.get("id") for s in doc.xpath('//*[contains(@class,"shopify-section")]')][:40])


main()
