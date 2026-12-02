"""Copies everything that belongs in the developer package into ../../Velomora-Handoff (the docs already live there)
and writes the supporting READMEs. Safe to re-run: it replaces the copied folders, never touches docs/0x files written by hand.
python -X utf8 assemble_handoff.py"""
import json, pathlib, shutil

SK = pathlib.Path(__file__).resolve().parent.parent          # Velomora-Skeleton
OUT = SK.parent / "Velomora-Handoff"
SITE, BUILD, GEN = SK / "site", SK / "_build", SK / "_build" / "gen"


def fresh(p):
    if p.exists():
        shutil.rmtree(p)
    p.mkdir(parents=True)


def ign(*names):
    return shutil.ignore_patterns(*names)


# ---- preview-site ----
dst = OUT / "preview-site"
if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(SITE, dst, ignore=ign("_prev", "_taupe", "__pycache__"))
(dst / "vercel.json").write_text(json.dumps({
    "cleanUrls": True, "trailingSlash": False,
    "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]}, indent=2), encoding="utf-8")

# ---- theme-files ----
t = OUT / "theme-files"
fresh(t)
for sub in ("css", "js", "fonts", "svg"):
    (t / sub).mkdir()
for f in ("skims.css", "sk-cards.css", "sk-pdp.css", "sk-tools.css"):
    shutil.copy2(SITE / "assets/css" / f, t / "css" / f)
for f in ("sk-enhance.js", "sk-pdp.js", "sk-cards.js"):
    shutil.copy2(SITE / "assets/js" / f, t / "js" / f)
(t / "_preview-only").mkdir()
shutil.copy2(SITE / "assets/js/skeleton.js", t / "_preview-only/skeleton.js")
shutil.copy2(SITE / "assets/js/sk-layout.js", t / "_preview-only/sk-layout.js")
shutil.copy2(SITE / "assets/css/sk-layout.css", t / "_preview-only/sk-layout.css")
for f in ("barlow-condensed-600.woff2", "barlow-condensed-700.woff2", "barlow-condensed-800.woff2", "inter-latin.woff2"):
    shutil.copy2(SITE / "assets/fonts" / f, t / "fonts" / f)
shutil.copytree(SITE / "assets/svg", t / "svg", dirs_exist_ok=True)
live = t / "live-reference"
live.mkdir()
for f in ("base.css", "velomora.css", "component-cart-items.css", "component-predictive-search.css"):
    shutil.copy2(SITE / "assets/css" / f, live / f)
shutil.copy2(SITE / "assets/js/velomora.js", live / "velomora.js")
for f in ("velomora-hanken-grotesk.woff2", "velomora-hanken-grotesk-italic.woff2", "velomora-instrument-serif.woff2", "velomora-instrument-serif-italic.woff2"):
    shutil.copy2(SITE / "assets/fonts" / f, live / f)
(t / "README.md").write_text("""# theme-files

The new look, separated for porting. See `docs/01-HANDOFF-FOR-DEVELOPER.md` sections 5 to 7.

| folder | what | port? |
|---|---|---|
| `css/` | `skims.css`, `sk-cards.css`, `sk-pdp.css`, `sk-tools.css`: load in this order after the live CSS | yes |
| `js/` | `sk-enhance.js`, `sk-pdp.js`, `sk-cards.js` | yes (replace the preview's cart calls, see doc 01 section 7) |
| `fonts/` | Barlow Condensed 600 / 700 / 800 and Inter (latin), woff2, self-hosted | yes |
| `svg/` | logos, press / retailer / payment logos, icons, signature script. `velomora-wordmark.svg` is the logo (plum gradient is part of the artwork, never recolour) | these are the live files |
| `_preview-only/` | `skeleton.js` (localStorage cart + network stubs), `sk-layout.js` / `.css` (design-time section editor) | **no** |
| `live-reference/` | the live theme's own CSS / JS / fonts as they were on 1 Dec 2026, unchanged, for diffing | no (reference) |

Everything new is gated by `<body class="sk">`: remove the class and the live look returns.
""", encoding="utf-8")

# ---- build-scripts ----
b = OUT / "build-scripts"
if b.exists():
    shutil.rmtree(b)
shutil.copytree(BUILD, b, ignore=ign("__pycache__", "_shots", "gen", "*.out", "serve.out", "tmp*"))
(b / "requirements.txt").write_text("lxml\nPillow\nplaywright\nnumpy\nopencv-python\n", encoding="utf-8")
(b / "README.md").write_text("""# build-scripts

The Python that produced `preview-site/` from the live pages, plus the tests. **You do not need any of this to port the design**; it is the audit trail and the way to regenerate or test the preview.

- `raw/` : the 232 live pages saved read-only on 1 Dec 2026 (`fetch.py`). `build.py` reads them.
- `build.py` : keeps the live markup and class names, applies the changes M1 to M25 (`docs/01`, section 6), writes the site. Product data is in `products.json`; the founder's saved section order in `section_order.json`; review data in `reviews_home.json` / `reviews_page.json`. Constants to know: `GALLERY_SETS` (product page photos), `CARD_IMAGES` / `CARD_SETS` / `COLOUR_SETS` / `DEFAULT_COLOUR` (cards), `PDP_ORDER`, `LAYOUT_EDITOR` (False).
- Tests: `pdp_sweep.py`, `pdp_test.py`, `cards_test.py`, `crawl_check.py`, `swatch_clip.py`, `contentcheck.py`, `page_sheet.py`, `audit.py` (see `docs/08-QA-AND-TESTING.md`). Run them through `make_workspace.py` at the package root.
- `make_handoff_inventory.py`, `make_class_index.py`, `assemble_handoff.py` : made the inventories and this package.
- `neutral.py`, `warm.py`, `v1-soft-look/`, `v2-skims-cool/`, `v3-warm-pink/` : earlier looks (v3 is the rejected pink version). Kept for history only.
- Install: `pip install -r requirements.txt` then `playwright install chrome` (the scripts start Google Chrome with `channel=\"chrome\"`; skip if Chrome is installed).
- Some image scripts under `image-generation/` point at the founder's computer (`C:/Users/HP/Downloads/...`); the inputs they need are copied into `image-generation/refs/`.
""", encoding="utf-8")

# ---- image-generation ----
g = OUT / "image-generation"
if g.exists():
    shutil.rmtree(g)
shutil.copytree(GEN, g, ignore=ign("out", "rev", "__pycache__"))
(g / "README.md").write_text("""# image-generation

How the AI stand-in photos were made. Reference only. **Read `docs/06-IMAGE-PROVENANCE.md` first.**

- `*_prompt.txt` : the prompts (one per image). `make_*_prompts.py` write them; `make_*_slides.py` size the pictures to 1400x1750 and draw the callouts in HTML.
- `gemini.py` : calls Google's Gemini 3 Pro Image. The API key is read from `~/.gemini_api_key` (a file on the user's own machine); **no key is in this package**.
- `refs/` : reference photos passed with the prompts: real product photos from the live site (`*_live_*`, `bra_*`, `nip_*`, `bunny_*`, `lace_*`, `tape_rolls.jpg`, `gymkit_live/`, `shorts_live/`) and the approved model reference of each product family (`*_model_A.jpg`).
- `spend.log` : every call and its cost (Rs 12 each; blocked calls are logged but not billed).
- `old/` : earlier card photos.
- The original PNG outputs (about 324 MB) are not included.
""", encoding="utf-8")

# ---- docs extras ----
d = OUT / "docs"
log = (SK / "README.md").read_text(encoding="utf8")
(d / "04-DESIGN-DECISIONS-LOG.md").write_text("""# Design decisions log (the build diary)

> **How to read this.** It was written day by day while the preview was built (1 to 2 Dec 2026), so early sections are **superseded by later ones**. Examples: the first paragraphs say the fonts are Instrument Serif and Hanken Grotesk (the final look uses Barlow Condensed + Inter); a "warm / rosewood" version is described and was then rejected (no pink); a wine / bright-red colour version was replaced by "Colour v2". Paths such as `site/` mean `preview-site/` in this package and `_build/` means `build-scripts/`. When this log and `02-BRAND-GUIDELINES.md` or `01-HANDOFF-FOR-DEVELOPER.md` disagree, **those win**. The log is here so that nothing about why a choice was made gets lost.

---

""" + log, encoding="utf-8")
pb = (SK / "PHOTO-BRIEF.md").read_text(encoding="utf8")
(d / "09-PHOTO-BRIEF.md").write_text("""# Photo brief (original, 1 Dec 2026)

> **Note.** This brief was written **before** the AI stand-in photos existed. The slot counts (1,525 placeholders, 515 non-journal) are those of the first skeleton; the final design uses about 293 images (see `inventories/IMAGE-INVENTORY.csv`) and one product page lists its photos in `inventories/PRODUCT-DATA.md`. The look, casting and shot list still apply to the real shoot. `inventories/ORIGINAL-IMAGE-SLOTS.csv` is the original slot list. Section 7 of `02-BRAND-GUIDELINES.md` is the current direction, and `06-IMAGE-PROVENANCE.md` says what the AI stand-ins cover.

---

""" + pb.split("\n", 1)[1], encoding="utf-8")
shutil.copy2(SK / "IMAGE-SLOTS.csv", d / "inventories" / "ORIGINAL-IMAGE-SLOTS.csv")
boards = d / "design-boards"
if boards.exists():
    shutil.rmtree(boards)
boards.mkdir()
for f in sorted(SK.glob("*.jpg")):
    shutil.copy2(f, boards / f.name)
pp = d / "pdp-image-plan"
if pp.exists():
    shutil.rmtree(pp)
shutil.copytree(SK / "PDP-image-plan", pp)
print("assembled into", OUT)
