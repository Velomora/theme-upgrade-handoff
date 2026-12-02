"""3 Dec 2026 fixes: (1) phone product cards: smaller quick-shop square + SALE tag, no arrows on touch, (2) burger menu in the new look
(uppercase rows, photo tile like the desktop dropdown, full-height panel, scrim), (3) product page sticky bar: Add to cart only, option chip opens the option sheet.
python -X utf8 patch_fix2.py   (then python -X utf8 build.py)"""
import pathlib, re
ROOT = pathlib.Path(__file__).parent.parent
BS = chr(92)


def sub(path, old, new, count=1):
    p = ROOT / path
    t = p.read_text(encoding="utf8")
    if old not in t:
        raise SystemExit(f"NOT FOUND in {path}: {old[:70]!r}")
    p.write_text(t.replace(old, new, count), encoding="utf8")


# ------------------------------------------------------------------ build.py: sticky bar + mobile menu tiles
b = "_build/build.py"
t = (ROOT / b).read_text(encoding="utf8")
a = t.index("    # sticky bar: Buy now is the primary button, the bag icon adds to the cart")
e = t.index("        if handle in CARD_IMAGES:\n            for im in row.xpath(\"./img\"):")
new_sticky = '''    # sticky bar: only the live "Add to cart" button (no Buy now). An option chip (added by sk-enhance.js) opens the option sheet so size / colour can be chosen from the bar
    for row in body.xpath(f".//div[{has_cls('vm-sticky-atc__row')}]"):
        btn = row.xpath(".//button[@data-vm-sticky-add]")
        if btn:
            btn[0].set("class", "vm-btn vm-btn--accent vm-btn--md sk-sticky-add")
'''
t = t[:a] + new_sticky + t[e:]

old_mega_end = "        panel.append(tile)\n        panel.set(\"class\", (panel.get(\"class\") or \"\") + \" sk-mega\")\n"
assert old_mega_end in t
new_mega_end = old_mega_end + '''    # 2b. burger menu (phones and tablets): the same photo tile inside each group, so the menu looks like the desktop dropdown
    for det in body.xpath(f".//div[{has_cls('vm-header__mobile')}]/details"):
        links = det.xpath("./a")
        if len(links) < 2 or det.xpath("./a[contains(@class,'sk-mega__tile')]"):
            continue
        first = links[0]
        mfn = MEGA_IMAGES.get((first.get("href") or "").split("?")[0])
        if not (mfn and os.path.exists(os.path.join(SITE, "assets", "img", mfn))):
            continue
        tile = etree.Element("a")
        tile.set("class", "sk-mega__tile"); tile.set("href", first.get("href") or "#")
        wrap = etree.SubElement(tile, "div"); wrap.set("class", "sk-mega__img")
        mim = etree.SubElement(wrap, "img")
        mim.set("src", "/assets/img/" + mfn); mim.set("alt", ""); mim.set("width", "640"); mim.set("height", "800"); mim.set("loading", "lazy")
        cap = etree.SubElement(tile, "span"); cap.text = first.text_content().strip()
        det.append(tile)
        det.set("class", (det.get("class") or "") + " sk-mnav")
'''
t = t.replace(old_mega_end, new_mega_end, 1)
(ROOT / b).write_text(t, encoding="utf8")

# ------------------------------------------------------------------ sk-cards.js: option sheet can start from the page's chosen options
j = "site/assets/js/sk-cards.js"
sub(j, "  function openSheet(handle, card) {", "  function openSheet(handle, card, pre) {")
sub(j, "    state = { h: handle, p: p, sel: sel, colour: colour };",
    """    if (pre) (p.options || []).forEach(function (o) {                              /* start from what the product page / sticky bar already has chosen */
      var want = null;
      Object.keys(pre).forEach(function (k) { if (String(k).trim().toLowerCase() === String(o.name).trim().toLowerCase()) want = pre[k]; });
      if (want == null) return;
      o.values.forEach(function (v) { if (String(v).trim().toLowerCase() === String(want).trim().toLowerCase()) { sel[o.name] = v; if (o.colour) colour = v; } });
    });
    state = { h: handle, p: p, sel: sel, colour: colour };""")
sub(j, "  window.skOpenQuickShop = function (handle) { openSheet(handle, null); };",
    "  window.skOpenQuickShop = function (handle, pre) { openSheet(handle, null, pre); };")

# ------------------------------------------------------------------ sk-enhance.js: option chip in the sticky bar
j = "site/assets/js/sk-enhance.js"
t = (ROOT / j).read_text(encoding="utf8")
a = t.index("  /* ---- sticky add-to-cart bar shows the chosen options ---- */")
e = t.index("  /* ---- hero loop: pause button")
new_js = '''  /* ---- sticky add-to-cart bar: shows the chosen options as a chip; tapping it opens the option sheet (size, colour) ---- */
  var sticky = document.querySelector('.vm-sticky-atc__row');
  if (sticky) {
    var lab = document.createElement('button');
    lab.type = 'button'; lab.className = 'sk-sticky-opt'; lab.setAttribute('aria-haspopup', 'dialog'); lab.setAttribute('aria-label', 'Choose size and colour');
    var addBtn = sticky.querySelector('[data-vm-sticky-add]');
    if (addBtn) sticky.insertBefore(lab, addBtn); else sticky.appendChild(lab);
    var groups = function () { return [].slice.call(document.querySelectorAll('.vm-buy [data-vm-option-group]')); };
    var chosen = function () {                                    /* { option name: chosen value } read from the buy box */
      var o = {};
      groups().forEach(function (g) {
        var l = g.querySelector('.vm-option__label span'), v = g.querySelector('[data-vm-option-value]');
        if (l && v) o[(l.childNodes[0] ? l.childNodes[0].textContent : '').replace(':', '').trim()] = v.textContent.trim();
      });
      return o;
    };
    var setLab = function () {
      var vals = groups().map(function (g) { var v = g.querySelector('[data-vm-option-value]'); return v ? v.textContent.trim() : ''; }).filter(Boolean);
      lab.innerHTML = '<span></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
      lab.firstChild.textContent = vals.length ? vals.join(' · ') : 'Options';
      lab.hidden = !groups().length;
    };
    setLab();
    document.addEventListener('click', function (e) { if (e.target.closest('.vm-option__btn,.vm-swatch,[data-vm-option]')) setTimeout(setLab, 30); });
    lab.addEventListener('click', function () {
      var m = location.pathname.match(/\\/products\\/([^/?#]+)/);
      if (m && window.skOpenQuickShop) window.skOpenQuickShop(m[1], chosen());
    });
  }

'''
t = t[:a] + new_js + t[e:]
(ROOT / j).write_text(t, encoding="utf8")

# ------------------------------------------------------------------ sk-pdp.js: Buy now handler is gone
j = "site/assets/js/sk-pdp.js"
sub(j, """  document.addEventListener('click', function (e) {
    if (e.target.closest('[data-sk-buy]')) {
      var b = pdp.querySelector('.vm-buy .vm-buynow');
      if (b) b.click();
    }
  });
""", "")

# ------------------------------------------------------------------ CSS
css = "site/assets/css/sk-pdp.css"
t = (ROOT / css).read_text(encoding="utf8")
a = t.index("body.sk .sk-sticky-opt{font:500 12px var(--font-body);color:var(--mute);white-space:nowrap;margin:0}")
e = t.index("/* the WhatsApp tile lifts above the bar while it is showing */")
mid = '''body.sk .vm-sticky-atc__compare{font:400 12px var(--font-body);color:var(--mute);text-decoration:line-through}
body.sk .vm-sticky-atc__price{font:800 20px/1 var(--font-display);letter-spacing:.01em;color:#2a2829}
/* option chip: shows the chosen size / colour, opens the option sheet */
body.sk .sk-sticky-opt{display:inline-flex;align-items:center;gap:8px;height:42px;max-width:34vw;margin:0 0 0 auto;padding:0 12px 0 14px;flex:none;border:1px solid rgba(42,40,41,.28);border-radius:0;background:none;color:#2a2829;font:500 12px/1 var(--font-body);letter-spacing:.02em;white-space:nowrap;cursor:pointer;-webkit-appearance:none;appearance:none;transition:border-color .2s}
body.sk .sk-sticky-opt[hidden]{display:none}
body.sk .sk-sticky-opt>span{min-width:0;overflow:hidden;text-overflow:ellipsis}
body.sk .sk-sticky-opt svg{flex:none;width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
body.sk .sk-sticky-opt:hover{border-color:#2a2829}
body.sk .sk-sticky-opt:focus-visible,body.sk .sk-sticky-add:focus-visible{outline:2px solid #6a1228;outline-offset:2px}
/* the one button: the live "Add to cart", in ink with a slow wine sweep */
body.sk .sk-sticky-add{position:relative;isolation:isolate;overflow:hidden;height:42px;min-height:42px;padding:0 22px;flex:none;gap:10px;border:1px solid #2a2829;border-radius:0;background:#2a2829;color:#f6eee6;font:700 12px/1 var(--font-body);letter-spacing:.16em;text-transform:uppercase;cursor:pointer;transition:border-color .35s}
body.sk .sk-sticky-add svg{width:16px;height:16px;flex:none}
body.sk .sk-sticky-add::before{content:"";position:absolute;inset:0;z-index:-1;background:#6a1228;transform:scaleX(0);transform-origin:left;transition:transform .5s cubic-bezier(.2,.7,.1,1)}
@media (hover:hover){body.sk .sk-sticky-add:hover::before{transform:scaleX(1)}body.sk .sk-sticky-add:hover{border-color:#6a1228}}
body.sk .sk-sticky-add:active::before{transform:scaleX(1)}
'''
t = t[:a] + mid + t[e:]
t = t.replace('''  body.sk .sk-sticky-opt{flex:1;margin:0}
  body.sk .sk-sticky-buy{padding:0 20px}
''', '''  body.sk .sk-sticky-opt{flex:1 1 auto;max-width:none;min-width:0;margin:0;justify-content:space-between}
  body.sk .vm-sticky-atc__price{font-size:19px}
  body.sk .sk-sticky-add{padding:0 16px;letter-spacing:.12em}
''')
(ROOT / css).write_text(t, encoding="utf8")

# sk-cards.css: phone cards
css = "site/assets/css/sk-cards.css"
t = (ROOT / css).read_text(encoding="utf8")
if "phone cards: small tag" not in t:
    t += '''
/* ---------- phone cards: small tag, small quick-shop square, no arrows (swipe), so the whole photo shows ---------- */
@media (hover:none){body.sk .sk-cs__btn{display:none}}
@media (max-width:749px){
  body.sk .sk-cs__btn{display:none}
  body.sk .vm-pcard__badge{top:6px;left:6px}
  body.sk .vm-pcard__badge .vm-badge{font-size:8px;line-height:1;letter-spacing:.1em;padding:3px 5px;background:rgba(250,248,244,.92)}
  body.sk .vm-pcard__add{width:30px;height:30px;margin:0 6px 6px 0 !important}
  body.sk .vm-pcard__add .vm-btn{width:30px !important;min-height:30px !important;height:30px;background:rgba(250,248,244,.9)}
  body.sk .vm-pcard__add .vm-btn svg{width:15px;height:15px}
}
'''
    (ROOT / css).write_text(t, encoding="utf8")

# skims.css: burger menu in the new look (replaces the old menu rules inside the max-width:1279px block)
css = "site/assets/css/skims.css"
t = (ROOT / css).read_text(encoding="utf8")
if "burger menu v2" not in t:
    t += '''
/* ===== burger menu v2 (phones and tablets): uppercase rows like the desktop menu, photo tile beside the links, full-height panel with a scrim ===== */
@media (max-width:1279px){
  body.sk .vm-header__mobile{padding:4px 20px 28px;max-height:calc(100vh - var(--sk-hdr-h) - 34px);max-height:calc(100dvh - var(--sk-hdr-h) - 34px);overflow-y:auto;overscroll-behavior:contain;box-shadow:none;border-bottom:1px solid var(--line);background:var(--pearl)}
  body.sk .vm-header__mobile>a,body.sk .vm-header__mobile summary{display:flex;align-items:center;justify-content:space-between;min-height:56px;padding:0 2px;font:600 13px/1.2 var(--font-body);letter-spacing:.1em;text-transform:uppercase;color:var(--ink);border-bottom:1px solid var(--line);text-decoration:none}
  body.sk .vm-header__mobile summary .vm-icon{width:16px;height:16px;stroke-width:1.5;color:var(--ink-3);transition:transform .3s ease}
  body.sk .vm-header__mobile details{border-bottom:0}
  body.sk .vm-header__mobile details[open] summary{border-bottom-color:transparent}
  body.sk .vm-header__mobile details[open]{border-bottom:1px solid var(--line)}
  body.sk .vm-header__mobile details.sk-mnav[open]{display:grid;grid-template-columns:minmax(0,1fr) 132px;column-gap:22px;padding-bottom:22px}
  body.sk .vm-header__mobile details.sk-mnav>summary{grid-column:1 / -1}
  body.sk .vm-header__mobile details.sk-mnav>a:not(.sk-mega__tile){grid-column:1;display:block;min-height:0;padding:9px 2px;font:500 15px/1.3 var(--font-body);letter-spacing:0;text-transform:none;color:var(--ink-3);border-bottom:0}
  body.sk .vm-header__mobile details.sk-mnav>a:not(.sk-mega__tile):active{color:var(--ink)}
  body.sk .vm-header__mobile .sk-mega__tile{grid-column:2;grid-row:2 / span 8;display:block;min-height:0;padding:0;border:0;align-self:start}
  body.sk .vm-header__mobile .sk-mega__tile span{display:block;margin-top:8px;font:600 10.5px/1.25 var(--font-body);letter-spacing:.1em;text-transform:uppercase;color:var(--ink)}
  body.sk .vm-header__mobile .sk-mega__img{overflow:hidden;background:#e4ddd0}
  body.sk .vm-header__mobile .sk-mega__img img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}
  body.sk:has(.vm-header__mobile.is-open)::after{content:"";position:fixed;inset:0;z-index:30;background:rgba(42,40,41,.38);pointer-events:none}
  body.sk:has(.vm-header__mobile.is-open) .vm-header{z-index:40}
}
'''
    (ROOT / css).write_text(t, encoding="utf8")
print("patched")
