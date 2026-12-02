"""Docs for package v1.2 (2 Dec 2026, late): Skims-exact cards, PDP title first + tabs. python -X utf8 patch_docs_v12.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent.parent.parent / "Velomora-Handoff"


def edit(rel, fn):
    p = H / rel
    lines = p.read_text(encoding="utf8").split("\n")
    lines = fn(lines)
    p.write_text("\n".join(lines), encoding="utf8")


def put(lines, prefix, new, after=False):
    for i, l in enumerate(lines):
        if l.startswith(prefix):
            if after:
                lines.insert(i + 1, new)
            else:
                lines[i] = new
            return lines
    raise SystemExit("prefix not found: " + prefix)


M12 = ("| M12 | **every product card** (grids, sliders, \"Popular\", recommendations) | **v1.2, measured on skims.com:** photo frame `aspect-ratio:9/13` (345 x 498 px at 1440, 195 x 281 on a 390 px phone); `.vm-pcard__media[data-sk-cs]` holds `div.sk-cs__track` with one `a.sk-cs__slide > img` per photo (`object-fit:cover`), two `button.sk-cs__btn` with Skims' thin long arrow (16 px, dark, 8 px from the edges), a 3 px progress line (dark segment on a light track) on the bottom edge; the floating **quick-add pill** `form.vm-pcard__add` (40 px circle, white 50 % + 12 px blur, 12 px from the right and 8 px from the bottom, Skims' bag-plus icon, always visible); under the photo: colour dots `button.sk-sw` (24 px, 8 px apart, selected = 1 px ring 4 px off the dot; no colour name), then the tag line (`span.vm-pcard__badge`, text \"Sale\", moved out of the photo by `build.py`), the name (Inter 700 14/20), the prices (struck grey MRP, then the price in crimson `#B6263D`), a \"31% OFF\" line (11 px caps) and the rating. Grid `.vm-product-grid`: 2 across below 768 px (1 px gap, edge to edge on phones), 4 across from 768 px (1 px gap; 4 px from 1024 px), row gap 24 px + 32 px under each card. The card carries `data-sk-h` (handle) and `data-sk-colour`. The Skims **wishlist heart is not copied** (no wishlist on Velomora) | `sk-cards.css` (\"cards v3\"), `sk-cards.js`, `build.py` step 1b |")
M27 = ("| M27 | product page (all 13) | **v1.2:** the four accordions of `.vm-accordion` (Product two-liner, Product description, Fabric & specs, How to use) become Skims-style **tabs**: `sk-pdp.js` builds `div.sk-tabs > div.sk-tabs__list[role=tablist] > button.sk-tabs__tab[role=tab]` and moves each `.vm-accordion__body` out of its `<details>` as `.sk-tabs__panel[role=tabpanel]`; the `<details>` are hidden (`.vm-accordion.sk-tabs-on > details`). Titles and bodies are the live text; arrow keys move between tabs; the tab row scrolls sideways on phones. Without JS the original accordions still work | `sk-pdp.css` (\"tabs\"), `sk-pdp.js` |")
M28 = ("| M28 | product page buy box | **v1.2:** title first: `div.vm-buy__badges` (\"Sale\") moves from above the title to the top-left of the first photo (`.vm-gallery__stage > .vm-buy__badges`, 9 px caps); buy box top padding 16 px | `sk-pdp.css`, `build.py` |")


def f01(L):
    L = put(L, "- Every product card: first photo = full-length standing model, 4:5 frame, nothing cropped.",
            "- Every product card: first photo = full-length standing model; since v1.2 the frame is Skims' 9:13 (the 4:5 files are cropped to it with `object-fit:cover`, about 13 % off the sides).")
    L = put(L, "| M12 |", M12)
    L = put(L, "| M26 |", M27, after=True)
    L = put(L, "| M27 |", M28, after=True)
    L = put(L, "| `sk-pdp.js` |", "| `sk-pdp.js` | gallery counter + stacked-photo logic, sticky bar show / hide, \"Features of\" video entrance, **v1.2: builds the tabs from the accordions** (v1.1: the old Buy now handler is gone) | yes (port) |")
    L = put(L, "- **Frame rule:**", "- **Frame rule (v1.2):** card media is `aspect-ratio:9/13` (Skims' ratio); the card photos in `assets/img/card/` are still 4:5 files (800x1000) shown with `object-fit:cover`, so about 13 % of the width is cropped; real card photos should be delivered 9:13 (for example 800 x 1156) with the model well inside the frame. First photo = full-length standing model. A card only s" + "lides through photos that are also on that product's page (`CARD_SETS` rule).")
    L = put(L, "3. Implement the markup changes M1-M26", "3. Implement the markup changes M1-M28 section by section (M12, M13 and M16 first: they carry the most value).")
    return L


def f02(L):
    L = put(L, "- **Product card:**", "- **Product card (v1.2, copied from skims.com):** photo 9:13 first, with a small floating quick-add circle at the bottom right; under it the colour dots (24 px, no name), a small tag line (\"Sale\"), the name in Inter 700 14 px, the struck MRP then the price in crimson, a small \"% OFF\" line, the rating. 4 across from 768 px with 1 to 4 px gaps, 2 across on phones edge to edge. Nothing sits on the photo except the quick-add circle, the progress line and the thin arrows.")
    L = put(L, "- **Phones (v1.1):**", "- **Phones:** the product-page bar at the bottom has one action only, **Add to cart**, plus a chip that shows (and lets you change) size / colour; no second Buy now button. The burger menu looks like the desktop menu: uppercase tracked Inter 13 px rows with hairlines, links left, 4:5 photo tile right, a quiet scrim behind. The product page puts the **title first**; the Sale tag sits on the first photo; the four info accordions are tabs.")
    return L


def f05(L):
    L = put(L, "| Product card |", "| Product card | `.vm-pcard` with `.vm-pcard__media[data-sk-cs]`, `data-sk-h` (handle), `data-sk-colour`; tag `span.vm-pcard__badge` (a direct child of the card since v1.2) | \"product card, Skims anatomy\" (`skims.css`); \"frame\" and **\"cards v3: Skims geometry\"** (`sk-cards.css`) | `sk-cards.js` | v1.2: photo 9:13, floating quick-add pill, dots 24 px, tag / name / prices / \"% OFF\" lines, 16 px text inset; full numbers in `01` M12 | a Liquid snippet; data attributes are how the JS finds the card |")
    row = "| Tabs (product page) | `.vm-accordion.sk-tabs-on` > `div.sk-tabs` > `.sk-tabs__list` (`button.sk-tabs__tab`) + `.sk-tabs__panel` | \"tabs (Skims)\" (`sk-pdp.css`) | `sk-pdp.js` (section 2b) | the four accordions become tabs; active tab bold with a 1 px underline on the hairline; arrow keys; scrolls sideways on phones; without JS the accordions remain | the bodies are the live `.vm-accordion__body` nodes, moved, not copied |"
    k = [n for n, l in enumerate(L) if l.startswith("| Buy box |")][0]
    L.insert(k, row)
    return L


def f06(L):
    L = put(L, "1. Shoot to the brief", "1. Shoot to the brief (`09-PHOTO-BRIEF.md`). Deliver 4:5 portrait, sRGB, JPEG quality about 85, at least 2000 px on the long edge; shoot loose so the frame also crops to 1:1 and 2:3. **Card photos (v1.2) are shown in a 9:13 frame**, so also export each card's first photo at 9:13 (for example 800 x 1156) with the full-length model clearly inside it.")
    return L


def f07(L):
    L = put(L, "| E10 |", "| E11 | B | **Card photos are cropped.** Since v1.2 the card frame is Skims' 9:13 but the AI card files are 4:5, shown with `object-fit:cover` (about 13 % of the width is cut). Hands or elbows near the edge can touch the crop. | Real card photos should be shot / exported 9:13. Check every first card photo at 345 x 498 and 195 x 281. |", after=True)
    return L


def f08(L):
    L = put(L, "- [ ] Phone (up to 749 px):", "- [ ] Cards (v1.2, compare with skims.com): photo 9:13; 4 across from 768 px, 2 across (edge to edge) below; quick-add circle bottom right; arrows thin and dark, visible on touch; no colour name next to the dots; tag, name, struck MRP + crimson price, \"% OFF\" line in that order; no overlap of text and photo.\n- [ ] Product page (v1.2): the title is the first thing in the buy box; the Sale tag is on the first photo; the four tabs switch panels and scroll sideways on a phone.")
    return L


edit("docs/01-HANDOFF-FOR-DEVELOPER.md", f01)
edit("docs/02-BRAND-GUIDELINES.md", f02)
edit("docs/05-COMPONENT-MAP.md", f05)
edit("docs/06-IMAGE-PROVENANCE.md", f06)
edit("docs/07-CLAIMS-AND-OPEN-ITEMS.md", f07)
edit("docs/08-QA-AND-TESTING.md", f08)

# versions / dates in the headers
for rel in ("docs/01-HANDOFF-FOR-DEVELOPER.md", "docs/05-COMPONENT-MAP.md", "docs/07-CLAIMS-AND-OPEN-ITEMS.md", "docs/08-QA-AND-TESTING.md"):
    p = H / rel
    t = p.read_text(encoding="utf8").replace("package v1.1", "package v1.2")
    p.write_text(t, encoding="utf8")
for rel, a, b in (("README-START-HERE.md", "Package version 1.1, 2 Dec 2026", "Package version 1.2, 2 Dec 2026"), ("README-START-HERE.md", "26 markup changes", "28 markup changes"),
                  ("docs/03-ARTIFACT-PROMPTS.md", "package v1.1", "package v1.2"), ("docs/03-ARTIFACT-PROMPTS.md", "M1 to M26", "M1 to M28"), ("docs/03-ARTIFACT-PROMPTS.md", "26 markup rows", "28 markup rows"),
                  ("docs/03-ARTIFACT-PROMPTS.md", "Package v1.1, 2 Dec 2026", "Package v1.2, 2 Dec 2026"), ("docs/01-HANDOFF-FOR-DEVELOPER.md", "M1-M28 section by section", "M1-M28 section by section")):
    p = H / rel
    t = p.read_text(encoding="utf8")
    t = t.replace(a, b)
    p.write_text(t, encoding="utf8")

# changelog
p = H / "CHANGELOG.md"
t = p.read_text(encoding="utf8")
new = '''# Changelog

## v1.2, 2 Dec 2026, late evening (Skims-exact collection cards, product page title first + tabs)

**1. Collection / product cards copied from skims.com (measured in a real browser at 1440 and 390 px)**
- Photo frame **9:13** (345 x 498 at 1440, 195 x 281 on a 390 px phone). 4 across from 768 px (1 px gap, 4 px from 1024 px), 2 across on phones edge to edge, 24 px row gap + 32 px under each card.
- Under the photo, as on Skims: colour dots 24 px (selected = 1 px ring 4 px off the dot; the colour name is no longer shown), a tag line ("Sale", moved off the photo), the name (Inter 700 14/20), the struck MRP then the price in crimson, a "31% OFF" line, then our rating.
- Floating **quick-add circle** (40 px, white 50 % + blur, 12 px from the right, 8 px from the bottom) with Skims' bag-plus icon, always visible. The Skims wishlist heart was **not** copied (no wishlist on Velomora).
- **Arrows:** Skims' thin long arrow (16 px, dark) 8 px from the photo edges, as asked; they stay visible on touch screens. Progress line is a dark segment on a light track on the photo's bottom edge.
- Files: `theme-files/css/sk-cards.css` ("cards v3"), `build-scripts/build.py` (step 1b, `_ARR`), `build-scripts/sk_quickadd.svg`. Docs: `docs/01` M12, section 9; `docs/02` section 6; `docs/05`; `docs/07` E11.
- Note: the AI card photos are 4:5 and are now cropped (about 13 % of the width) by the taller frame. See `docs/07` E11.

**2. Product page: title first, tabs instead of accordions**
- The "Sale" tag moved from above the title to the first photo (small, top-left); the buy box starts 16 px under the header, so the title is the first thing.
- The four accordions (Product two-liner, Product description, Fabric & specs, How to use) are now one Skims-style **tab row** (bold active tab, 1 px underline). This saves roughly a screen of height. Titles and bodies are the live text.
- Files: `theme-files/css/sk-pdp.css`, `theme-files/js/sk-pdp.js` (section 2b), `build-scripts/build.py`. Docs: `docs/01` M27, M28; `docs/05` tabs row.

**Tests (same files as in this package, 2 Dec 2026):** card, product-page, sweep and v1.1 tests ok; no sideways overflow at 320 to 1920 px on the collection, home, a product and a collection page; all 232 pages at 390 px and 1440 px (see `docs/08`).

**Not changed:** brand rules and palette, claims list, the keep-as-live list.

'''
t = t.replace("# Changelog\n\n", new, 1)
p.write_text(t, encoding="utf8")
print("docs v1.2 patched")
