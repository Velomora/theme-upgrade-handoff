"""2 Dec 2026 fixes: card photo sets match each product page, Bio-Glue first photo, header icons, swatch clipping, drawer controls, mobile shop toolbar."""
import pathlib, re
ROOT = pathlib.Path(__file__).parent.parent
b = ROOT / "_build" / "build.py"
s = b.read_text(encoding="utf8")

# ---- card sets: only photos that are on the product page ----
s = s.replace('"medical-grade-nipple-cover": ["nip1", "gk1", "nip3", "nip4", "nip2"],', '"medical-grade-nipple-cover": ["nip1", "nip3", "nip4", "nip2"],')
s = s.replace('"bio-glue-silicone-nipple-cover": ["bio0", "bio2", "bio1", "bio3"],', '"bio-glue-silicone-nipple-cover": ["bio2", "bio1", "bio3"],')
s = s.replace('"bio-glue-silicone-nipple-cover": ("card/bio0.jpg", 800, 1000),', '"bio-glue-silicone-nipple-cover": ("card/bio2.jpg", 800, 1000),')

# ---- Bio-Glue product page: four photos (the cut / placed-looking model photo is gone) ----
a = s.index('    "bio-glue-silicone-nipple-cover": [\n        ("bio-g1-model-v2.jpg"')
e = s.index("    ],\n", a) + len("    ],\n")
new_bio = '''    "bio-glue-silicone-nipple-cover": [
        ("bio-g1-presenting.jpg", "Model presenting a Bio-Glue nipple cover: plant-based adhesive ring and adhesive-free centre"),
        ("bio-g2-inside-outside.jpg", "Bio-Glue nipple cover inside and outside: plant-based glue ring, adhesive-free centre, plain matte outside"),
        ("bio-g3-glue-vs-no-glue.jpg", "Glue vs no glue: a plain smooth silicone cover beside the Bio-Glue cover with its adhesive ring and adhesive-free centre"),
        ("bio-g4-active.jpg", "Model in a fitted sports top: the covers stay in place all day"),
    ],
'''
if "bio-g1-presenting.jpg" not in s:
    s = s[:a] + new_bio + s[e:]
b.write_text(s, encoding="utf8")

# ---- slides script: drop the first overlay ----
m = ROOT / "_build" / "gen" / "make_bio_slides.py"
t = m.read_text(encoding="utf8")
t = t.replace('overlay("bio_model_bg.png", [("Plant-based bio-glue: stays put", "l", 1620, None)], "01_model-covers.jpg")\n', '')
t = t.replace('names = ["01_model-covers.jpg", "02_model-presenting.jpg", "03_inside-outside.jpg", "04_glue-vs-no-glue.jpg", "05_active-model.jpg"]', 'names = ["02_model-presenting.jpg", "03_inside-outside.jpg", "04_glue-vs-no-glue.jpg", "05_active-model.jpg"]')
t = t.replace("(420 * 5 + 60, 525 + 20)", "(420 * 4 + 50, 525 + 20)")
m.write_text(t, encoding="utf8")

# ---- css ----
css = ROOT / "site" / "assets" / "css" / "skims.css"
c = css.read_text(encoding="utf8")
c = c.replace("  body.sk .vm-header .vm-iconbtn--md{width:36px;height:36px}\n}", "  body.sk .vm-header .vm-iconbtn--md{width:36px;height:36px}\n  body.sk .vm-header__actions{gap:4px}\n  body.sk .vm-header__actions .vm-iconbtn--md,body.sk .vm-header__actions .vm-header__cart{width:28px !important;min-width:28px !important;height:36px !important;padding:0}\n  body.sk .vm-header__burger.vm-iconbtn--md{width:36px;min-width:36px}\n}")
c = c.replace("  body.sk .vm-header .vm-iconbtn,body.sk .vm-header__cart{width:33px !important;min-width:33px !important;height:36px !important}", "  body.sk .vm-header__actions .vm-iconbtn,body.sk .vm-header__actions .vm-header__cart{width:26px !important;min-width:26px !important;height:36px !important}\n  body.sk .vm-header__actions{gap:3px}")
css.write_text(c, encoding="utf8")

cc = ROOT / "site" / "assets" / "css" / "sk-cards.css"
t2 = cc.read_text(encoding="utf8")
if "mobile shop toolbar" not in t2:
    t2 += '''
/* ---------- the first colour block was cut by its scroll box: give the ring room ---------- */
@media (min-width:990px){body.sk .vm-buy{margin-left:-8px;padding-left:8px}}
body.sk .sk-qs__chips{padding:5px;margin:-5px}
body.sk .vm-option__swatches{padding:4px;margin:-4px}

/* ---------- cart drawer: quantity stepper and remove in the brand's own style (no browser buttons) ---------- */
body.sk .vm-drawer__controls{display:flex;align-items:center;gap:18px;margin-top:12px}
body.sk .vm-drawer__qty{display:inline-flex;align-items:center;height:36px;margin:0;padding:0;border:1px solid #cfc6ba;border-radius:0;background:transparent}
body.sk .vm-drawer__qty button{display:grid;place-items:center;width:34px;height:34px;margin:0;padding:0;border:0;border-radius:0;background:none;font:300 19px/1 Inter,system-ui,sans-serif;color:#2a2829;cursor:pointer;-webkit-appearance:none;appearance:none;transition:background .15s}
body.sk .vm-drawer__qty button:hover{background:#f1ece4}
body.sk .vm-drawer__qty button:focus-visible{outline:2px solid #6a1228;outline-offset:-2px}
body.sk .vm-drawer__qtynum{min-width:30px;text-align:center;font:500 13px/1 Inter,sans-serif;color:#2a2829}
body.sk .vm-drawer__remove{padding:0;margin:0;border:0;border-radius:0;background:none;font:500 12px/1 Inter,sans-serif;letter-spacing:.02em;color:#6b6366;text-decoration:underline;text-underline-offset:3px;cursor:pointer;-webkit-appearance:none;appearance:none;transition:color .15s}
body.sk .vm-drawer__remove:hover{color:#2a2829}

/* ---------- mobile shop toolbar: one slim sticky line, so the products get the screen ---------- */
body.sk .vm-shop__toolbar a.vm-tag--selected{background:var(--ink,#2a2829);color:#fff;border-color:var(--ink,#2a2829)}
@media (max-width:749px){
  body.sk .vm-shop__head{margin-bottom:10px}
  body.sk .vm-shop__head h1{font-size:30px;margin:4px 0 6px}
  body.sk .vm-shop__head p{margin:0 auto;font-size:12.5px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  body.sk .vm-shop__toolbar{flex-wrap:nowrap;gap:8px;padding:6px 0;margin-bottom:10px;top:var(--sk-hdr-h,56px)}
  body.sk .vm-shop__chips{display:flex;flex:1 1 auto;min-width:0;gap:8px;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-webkit-overflow-scrolling:touch;padding:1px 22px 1px 1px;-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 26px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 26px),transparent)}
  body.sk .vm-shop__chips::-webkit-scrollbar{display:none}
  body.sk .vm-shop__chips .vm-tag{flex:none;display:inline-flex;align-items:center;height:34px;padding:0 13px;white-space:nowrap;font-size:11.5px}
  body.sk .vm-shop__sort{flex:none;width:106px}
  body.sk .vm-shop__sort .vm-input{height:34px;padding:0 26px 0 10px;font-size:11.5px}
  body.sk .vm-shop__sort .vm-select-chev{right:8px}
  body.sk .vm-shop__count{margin:0 0 10px}
}
'''
    cc.write_text(t2, encoding="utf8")
print("patched")
