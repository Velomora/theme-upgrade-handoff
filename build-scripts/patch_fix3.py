"""2 Dec 2026 (late): Skims-exact collection cards (9:13 photo, 4 across, thin gaps, dots, tag / name / price lines, floating quick-add pill, Skims arrows),
product page: title first (SALE tag moves onto the photo, less top space), accordions become Skims-style tabs.
python -X utf8 patch_fix3.py   (then python -X utf8 build.py)"""
import pathlib
ROOT = pathlib.Path(__file__).parent.parent


def sub(path, old, new, count=1):
    p = ROOT / path
    t = p.read_text(encoding="utf8")
    if old not in t:
        raise SystemExit(f"NOT FOUND in {path}: {old[:80]!r}")
    p.write_text(t.replace(old, new, count), encoding="utf8")


# ------------------------------------------------------------------ build.py
b = "_build/build.py"
# Skims arrow (thin long arrow, 16 px) instead of the chevron
sub(b, '''    _arrow = lambda d: ('<svg viewBox="0 0 12 24" aria-hidden="true" focusable="false"><path d="' + ("M10 2 2 12l8 10" if d < 0 else "M2 2l8 10-8 10") + '"/></svg>')''',
    '''    _ARR = "M11.03 3.97a.75.75 0 0 1 0 1.06l-6.22 6.22H21a.75.75 0 0 1 0 1.5H4.81l6.22 6.22a.75.75 0 1 1-1.06 1.06l-7.5-7.5a.75.75 0 0 1 0-1.06l7.5-7.5a.75.75 0 0 1 1.06 0Z"   # skims.com card arrow
    _arrow = lambda d: ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path fill-rule="evenodd" clip-rule="evenodd"' + ("" if d < 0 else ' transform="matrix(-1 0 0 1 24 0)"') + ' d="' + _ARR + '"/></svg>')''')
# cards: tag under the dots, Skims quick-add icon
sub(b, "    # 2. mega menu: photo tile next to the links\n",
    '''    # 1b. cards, Skims anatomy: the SALE tag leaves the photo and becomes a text line under the colour dots; the quick-add icon is Skims' bag-plus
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
''')
# product page: SALE tag onto the photo
sub(b, "    # sticky bar: only the live \"Add to cart\" button",
    '''    # title first: the SALE badge moves from above the title onto the first photo
    for bd in body.xpath(f".//div[{has_cls('vm-buy__badges')}]"):
        stg = body.xpath(f".//div[{has_cls('vm-gallery__stage')}]")
        if stg and bd.getparent() is not stg[0]:
            bd.getparent().remove(bd)
            stg[0].insert(0, bd)
    # sticky bar: only the live "Add to cart" button''')

# ------------------------------------------------------------------ sk-pdp.js: tabs
sub("site/assets/js/sk-pdp.js", "  /* ---------- 3. \"Features of\" video section",
    '''  /* ---------- 2b. tabs instead of accordions (Skims layout): the accordion titles become tabs, the bodies become panels ---------- */
  var acc = pdp.querySelector('.vm-accordion');
  if (acc && !acc.classList.contains('sk-tabs-on')) {
    var items = [].slice.call(acc.children).filter(function (d) { return d.tagName === 'DETAILS' && d.querySelector('summary') && d.querySelector('.vm-accordion__body'); });
    if (items.length > 1) {
      var box = document.createElement('div'); box.className = 'sk-tabs';
      var list = document.createElement('div'); list.className = 'sk-tabs__list'; list.setAttribute('role', 'tablist');
      var tabs = [], panels = [], start = 0;
      items.forEach(function (d, i) {
        var tab = document.createElement('button'), panel = d.querySelector('.vm-accordion__body');
        tab.type = 'button'; tab.className = 'sk-tabs__tab'; tab.setAttribute('role', 'tab');
        tab.textContent = d.querySelector('summary').textContent.replace(/\\s+/g, ' ').trim();
        tab.id = 'sk-tab-' + i; panel.id = panel.id || 'sk-panel-' + i;
        tab.setAttribute('aria-controls', panel.id); panel.setAttribute('role', 'tabpanel'); panel.setAttribute('aria-labelledby', tab.id);
        panel.classList.add('sk-tabs__panel');
        if (d.hasAttribute('open')) start = i;
        list.appendChild(tab); tabs.push(tab); panels.push(panel);
      });
      var pick = function (n, focus) {
        tabs.forEach(function (t, i) { var on = i === n; t.setAttribute('aria-selected', on ? 'true' : 'false'); t.tabIndex = on ? 0 : -1; panels[i].hidden = !on; });
        if (focus) tabs[n].focus();
      };
      list.addEventListener('click', function (e) { var t = e.target.closest('.sk-tabs__tab'); if (t) pick(tabs.indexOf(t)); });
      list.addEventListener('keydown', function (e) {
        var cur = tabs.indexOf(document.activeElement); if (cur < 0) return;
        if (e.key === 'ArrowRight') { e.preventDefault(); pick((cur + 1) % tabs.length, true); }
        if (e.key === 'ArrowLeft') { e.preventDefault(); pick((cur + tabs.length - 1) % tabs.length, true); }
      });
      box.appendChild(list); panels.forEach(function (p) { box.appendChild(p); });
      acc.insertBefore(box, acc.firstChild); acc.classList.add('sk-tabs-on'); pick(start);
    }
  }

  /* ---------- 3. "Features of" video section''')

# ------------------------------------------------------------------ CSS: product page
css = "site/assets/css/sk-pdp.css"
t = (ROOT / css).read_text(encoding="utf8")
if "title first" not in t:
    t += '''
/* ---------- title first: less air above it, the SALE tag sits on the first photo ---------- */
body.sk .vm-buy{padding-top:16px}
body.sk .vm-buy__title{margin-top:0}
body.sk .vm-gallery__stage{position:relative}
body.sk .vm-gallery__stage>.vm-buy__badges{position:absolute;top:12px;left:12px;z-index:6;margin:0;pointer-events:none}
body.sk .vm-gallery__stage>.vm-buy__badges .vm-badge{display:inline-block;padding:4px 8px;background:rgba(250,248,244,.92);color:#6a1228;font:700 10px/1 var(--font-body);letter-spacing:.14em;text-transform:uppercase}

/* ---------- tabs (Skims): the four accordions become one tab row; saves a screen of height ---------- */
body.sk .vm-accordion.sk-tabs-on>details{display:none}
body.sk .sk-tabs__list{display:flex;border-bottom:1px solid var(--line);overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
body.sk .sk-tabs__list::-webkit-scrollbar{display:none}
body.sk .sk-tabs__tab{flex:none;position:relative;margin:0;padding:15px 22px;border:0;border-radius:0;background:none;font:400 15px/1.2 var(--font-body);color:#625c52;white-space:nowrap;cursor:pointer;-webkit-appearance:none;appearance:none}
body.sk .sk-tabs__tab:first-child{padding-left:2px}
body.sk .sk-tabs__tab:hover{color:#2a2722}
body.sk .sk-tabs__tab[aria-selected="true"]{font-weight:600;color:#2a2722}
body.sk .sk-tabs__tab[aria-selected="true"]::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;background:#2a2722}
body.sk .sk-tabs__tab:first-child[aria-selected="true"]::after{left:0;right:0}
body.sk .sk-tabs__tab:focus-visible{outline:2px solid #6a1228;outline-offset:-2px}
body.sk .sk-tabs__panel{padding:20px 0 6px}
body.sk .sk-tabs__panel[hidden]{display:none}
@media (max-width:749px){body.sk .sk-tabs__tab{padding:14px 16px;font-size:14px}}
'''
    (ROOT / css).write_text(t, encoding="utf8")

# ------------------------------------------------------------------ CSS: cards (replaces the earlier "phone cards" block)
css = "site/assets/css/sk-cards.css"
t = (ROOT / css).read_text(encoding="utf8")
i = t.index("/* ---------- phone cards: small tag and small quick-shop square")
t = t[:i].rstrip("\n") + '''

/* ---------- cards v3: Skims geometry (measured on skims.com, 2 Dec 2026) ----------
   photo 9:13; 4 across from 768 px (gap 1 px, 4 px from 1024 px), 2 across below, edge to edge on phones; row gap 24 px + 32 px under each card;
   floating quick-add pill 40 px (white 50 % + blur 12 px) 12 px from the right, 8 px from the bottom; colour dots 24 px with a 4 px ring offset;
   text block 16 px from the left: tag, name (Inter 700 14/20), prices (struck grey, then crimson), "% OFF" line; thin dark arrows 16 px at 8 px from the edges */
body.sk .vm-product-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 1px}
@media (min-width:768px){body.sk .vm-product-grid{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (min-width:1024px){body.sk .vm-product-grid{gap:24px 4px}}
@media (max-width:749px){body.sk .vm-shop .vm-product-grid{margin-inline:calc(var(--pad,16px) * -1)}}
body.sk .vm-pcard{grid-template-rows:auto auto auto auto auto auto;row-gap:0;padding-bottom:32px}
body.sk .vm-pcard__media{aspect-ratio:9/13;margin:0}
body.sk .vm-pcard__media .sk-cs__slide img{aspect-ratio:9/13;object-fit:cover;object-position:50% 50%}
/* progress line: dark segment on a light track, on the photo's bottom edge */
body.sk .vm-pcard__media[data-sk-cs]::before{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:rgba(45,42,38,.12);pointer-events:none;z-index:2}
body.sk .vm-pcard__media[data-sk-cs]::after{height:3px;background:#2d2a26;z-index:3}
/* arrows: the thin long arrow of skims.com */
body.sk .sk-cs__btn{width:32px;height:32px;margin:-16px 0 0;color:#2d2a26}
body.sk .sk-cs__prev{left:8px}
body.sk .sk-cs__next{right:8px}
body.sk .sk-cs__btn svg{width:16px;height:16px;fill:currentColor;stroke:none;filter:none}
/* quick-add pill */
body.sk .vm-pcard__add{grid-area:1/1;align-self:end;justify-self:end;margin:0 12px 8px 0 !important;padding:4px !important;width:40px;height:40px;box-sizing:border-box;border-radius:999px;background:rgba(255,255,255,.5);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);opacity:1 !important;z-index:4}
body.sk .vm-pcard__add .vm-btn{width:32px !important;min-width:32px;height:32px !important;min-height:32px !important;padding:0 !important;border:0;border-radius:999px;background:none;color:#2d2a26;font-size:0;gap:0;box-shadow:none}
body.sk .vm-pcard__add .vm-btn:hover{background:rgba(255,255,255,.7);color:#2d2a26}
body.sk .vm-pcard__add .vm-btn svg{width:16px;height:17px}
/* dots */
body.sk .sk-swatches{grid-row:2;align-self:auto;display:flex;flex-wrap:nowrap;align-items:center;gap:8px;margin:0;padding:16px 16px 8px;overflow-x:auto;overflow-y:hidden;scrollbar-width:none}
body.sk .sk-swatches::-webkit-scrollbar{display:none}
body.sk .sk-sw{width:24px;height:24px;border:0}
body.sk .sk-sw.is-on{box-shadow:0 0 0 4px var(--pearl,#faf8f4),0 0 0 5px #2d2a26}
body.sk .sk-sw:hover:not(.is-on){box-shadow:0 0 0 4px var(--pearl,#faf8f4),0 0 0 5px rgba(45,42,38,.35)}
body.sk .sk-sw__name{display:none}
/* text block */
body.sk .vm-pcard>.vm-pcard__badge{position:static;display:block;grid-row:3;margin:0;padding:0 16px 4px}
body.sk .vm-pcard>.vm-pcard__badge .vm-badge{display:inline;padding:0;border:0;background:none;color:#7b5e48;font:600 12px/16px Inter,system-ui,sans-serif;letter-spacing:.02em;text-transform:none}
body.sk .vm-pcard>div:not(.vm-pcard__media):not(.vm-pcard__pricerow):not(.sk-swatches){grid-row:4;padding:0 16px}
body.sk .vm-pcard__name{font:700 14px/20px Inter,system-ui,sans-serif;letter-spacing:.35px;text-transform:none;color:#2d2a26;margin:0}
body.sk .vm-pcard__pricerow{grid-row:5;margin:4px 0 0;padding:0 16px}
body.sk .vm-pcard__price{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:8px;font:400 14px/20px Inter,system-ui,sans-serif;letter-spacing:.35px;color:#2d2a26}
body.sk .vm-pcard__price:has(.vm-pcard__compare){color:#b6263d}
body.sk .vm-pcard__compare{order:-1;margin:0;color:#787572;font:400 14px/20px Inter,system-ui,sans-serif;text-decoration:line-through}
body.sk .vm-pcard__off{order:3;flex:0 0 100%;margin:4px 0 0;color:#b6263d;font:500 11px/16px Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase}
body.sk .vm-pcard>.vm-rating{grid-row:6;margin:6px 0 0;padding:0 16px}
'''
(ROOT / css).write_text(t, encoding="utf8")
print("patched")
