"""Burger menu: wrap the links + photo tile of each group in one div (a <details> element ignores display:grid in older browsers)."""
import pathlib
ROOT = pathlib.Path(__file__).parent.parent
p = ROOT / "_build/build.py"
s = p.read_text(encoding="utf8")
old = '''        det.append(tile)
        det.set("class", (det.get("class") or "") + " sk-mnav")
'''
new = '''        inner = etree.Element("div"); inner.set("class", "sk-mnav__body")     # a <details> ignores display:grid in older browsers, so the layout lives on this wrapper
        for a_ in det.xpath("./a"):
            inner.append(a_)
        inner.append(tile)
        det.append(inner)
        det.set("class", (det.get("class") or "") + " sk-mnav")
'''
assert old in s
p.write_text(s.replace(old, new, 1), encoding="utf8")

c = ROOT / "site/assets/css/skims.css"
t = c.read_text(encoding="utf8")
rep = [
 ("  body.sk .vm-header__mobile details.sk-mnav[open]{display:grid;grid-template-columns:minmax(0,1fr) 132px;column-gap:22px;padding-bottom:22px}\n  body.sk .vm-header__mobile details.sk-mnav>summary{grid-column:1 / -1}\n  body.sk .vm-header__mobile details.sk-mnav>a:not(.sk-mega__tile){grid-column:1;",
  "  body.sk .vm-header__mobile .sk-mnav__body{display:grid;grid-template-columns:minmax(0,1fr) 132px;column-gap:22px;align-items:start;padding-bottom:22px}\n  body.sk .vm-header__mobile .sk-mnav__body>a:not(.sk-mega__tile){grid-column:1;"),
 ("  body.sk .vm-header__mobile details.sk-mnav>a:not(.sk-mega__tile):active{color:var(--ink)}",
  "  body.sk .vm-header__mobile .sk-mnav__body>a:not(.sk-mega__tile):active{color:var(--ink)}"),
]
for a, b in rep:
    assert a in t, a[:60]
    t = t.replace(a, b, 1)
c.write_text(t, encoding="utf8")
print("ok")
