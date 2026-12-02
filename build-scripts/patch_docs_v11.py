"""Docs for package v1.1 (2 Dec 2026): sticky bar, phone cards, burger menu. python -X utf8 patch_docs_v11.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent.parent.parent / "Velomora-Handoff"


def rep(rel, pairs):
    p = H / rel
    t = p.read_text(encoding="utf8")
    for a, b in pairs:
        if a not in t:
            raise SystemExit(f"NOT FOUND in {rel}: {a[:80]!r}")
        t = t.replace(a, b, 1)
    p.write_text(t, encoding="utf8")


# ---------------------------------------------------------------- README
rep("README-START-HERE.md", [
    ("Package version 1.0, 2 Dec 2026.", "Package version 1.1, 2 Dec 2026 (what changed since 1.0: `CHANGELOG.md`)."),
    ("CSS order, 25 markup changes, JS", "CSS order, 26 markup changes, JS"),
    ("README-START-HERE.md       this page\n", "README-START-HERE.md       this page\nCHANGELOG.md               what changed in each package version\n"),
])

# ---------------------------------------------------------------- 01 developer doc
rep("docs/01-HANDOFF-FOR-DEVELOPER.md", [
    ("Status date: 2 Dec 2026.", "Status date: 2 Dec 2026 (package v1.1; see `../CHANGELOG.md`)."),
    ("| M15 | product page sticky bar | the add button becomes a bag icon `.sk-sticky-bag`; a primary `.sk-sticky-buy` \"Buy now\" is added | `sk-pdp.css`, `sk-pdp.js` |",
     "| M15 | product page sticky bar | **v1.1:** only the live \"Add to cart\" button remains (class `sk-sticky-add`, keeps `data-vm-sticky-add` so the live form submit still runs). **No Buy now** in the bar. `sk-enhance.js` adds an option chip `button.sk-sticky-opt` (shows the chosen options, e.g. \"30A\") that opens the quick shop sheet pre-filled with the buy box's choices, so size / colour can be chosen from the bar | `sk-pdp.css`, `sk-enhance.js`, `sk-cards.js` |"),
    ("| M25 | blog | every article hero, card and \"More from the blog\" tile has a topic photo (stand-ins; the live blog has its own images) | `build.py` pool |",
     "| M25 | blog | every article hero, card and \"More from the blog\" tile has a topic photo (stand-ins; the live blog has its own images) | `build.py` pool |\n| M26 | burger menu (phones and tablets, below 1280 px) | **v1.1:** each `<details>` group in `#VmMobileMenu` gets its links and a photo tile (`a.sk-mega__tile`, the same photos as the desktop dropdown) inside a wrapper `div.sk-mnav__body`; the details gets class `sk-mnav`. The layout lives on the wrapper because a `<details>` ignores `display:grid` in older browsers. Rows are uppercase tracked (like the desktop menu), a scrim dims the page while open | `skims.css` (\"burger menu v2\"), `build.py` step 2b |"),
    ("| M12 | **every product card** (grids, sliders, \"Popular\", recommendations) | `.vm-pcard__media[data-sk-cs]` holds `div.sk-cs__track` with one `a.sk-cs__slide > img` per photo (4:5), two `button.sk-cs__btn` (thin arrows); colour dots are `button.sk-sw` (not spans) with `.sk-sw__name`; the card carries `data-sk-h` (handle) and `data-sk-colour` | `sk-cards.css`, `sk-cards.js` |",
     "| M12 | **every product card** (grids, sliders, \"Popular\", recommendations) | `.vm-pcard__media[data-sk-cs]` holds `div.sk-cs__track` with one `a.sk-cs__slide > img` per photo (4:5), two `button.sk-cs__btn` (thin arrows); colour dots are `button.sk-sw` (not spans) with `.sk-sw__name`; the card carries `data-sk-h` (handle) and `data-sk-colour`. **v1.1 phones (up to 749 px):** the SALE tag is 8 px type with 3 x 5 px padding and the quick-shop square is 30 px (44 px on larger screens), so the photo stays visible; the slider arrows are unchanged | `sk-cards.css` (\"phone cards\"), `sk-cards.js` |"),
    ("3. Implement the markup changes M1-M25 section by section", "3. Implement the markup changes M1-M26 section by section"),
    ("| `sk-pdp.js` | gallery counter + stacked-photo logic, sticky bar show / hide, \"Features of\" video entrance | yes (port) |",
     "| `sk-pdp.js` | gallery counter + stacked-photo logic, sticky bar show / hide, \"Features of\" video entrance (v1.1: the old Buy now handler is gone) | yes (port) |"),
    ("| `sk-enhance.js` | footer accordions, hero loop controls, marketplace slider, review slider, story count-up, header top state, gallery progress bar, sticky-bar option label | yes (port) |",
     "| `sk-enhance.js` | footer accordions, hero loop controls, marketplace slider, review slider, story count-up, header top state, gallery progress bar, sticky-bar option chip (opens the option sheet) | yes (port) |"),
    ("- Drawer recommendations use a fixed family order list in the JS;",
     "- `window.skOpenQuickShop(handle, pre)` (v1.1): `pre` is an optional `{option name: value}` map (the sticky bar passes the buy box's current choices). In Shopify read the same choices from the form and the variants from `/products/<handle>.js`.\n- Drawer recommendations use a fixed family order list in the JS;"),
])

# ---------------------------------------------------------------- 02 brand guidelines: phone UI rules
rep("docs/02-BRAND-GUIDELINES.md", [
    ("- **Motion:** quiet.",
     "- **Phones (v1.1):** nothing on top of a product photo may cover it: SALE tag 8 px with a translucent Pearl background, quick-shop square 30 px in a corner, slider arrows thin. The product-page bar at the bottom has one action only, **Add to cart**, plus a chip that shows (and lets you change) size / colour; no second Buy now button. The burger menu looks like the desktop menu: uppercase tracked Inter 13 px rows with hairlines, links left, 4:5 photo tile right, a quiet scrim behind.\n- **Motion:** quiet."),
])

# ---------------------------------------------------------------- 03 prompts
rep("docs/03-ARTIFACT-PROMPTS.md", [
    ("Status 2 Dec 2026. Three ready-to-paste prompts.", "Status 2 Dec 2026 (package v1.1). Three ready-to-paste prompts."),
    ("**Attach:** `docs/01-HANDOFF-FOR-DEVELOPER.md`, `docs/02-BRAND-GUIDELINES.md`,", "**Attach:** `CHANGELOG.md`, `docs/01-HANDOFF-FOR-DEVELOPER.md`, `docs/02-BRAND-GUIDELINES.md`,"),
    ("5. Markup changes: transcribe M1 to M25 from section 6", "5. Markup changes: transcribe M1 to M26 from section 6"),
    ("- Counts match: 25 markup rows (M1 to M25),", "- Counts match: 26 markup rows (M1 to M26),"),
    ("0. Hero strip: title, one-sentence summary (\"a finished 232-page design as a clickable preview; port the CSS, a little markup and four JS files onto the live Shopify theme\"), two buttons (Download package, Open preview), a line \"Status 2 Dec 2026\".",
     "0. Hero strip: title, one-sentence summary (\"a finished 232-page design as a clickable preview; port the CSS, a little markup and four JS files onto the live Shopify theme\"), two buttons (Download package, Open preview), a line \"Package v1.1, 2 Dec 2026\". Directly under it a \"What is new in v1.1\" box transcribed from the attached CHANGELOG.md (if the file is not attached, show \"Data missing: attach CHANGELOG.md\")."),
])

# ---------------------------------------------------------------- 05 component map
rep("docs/05-COMPONENT-MAP.md", [
    ("Status 2 Dec 2026.", "Status 2 Dec 2026 (package v1.1)."),
    ("| Buy box | `.vm-buy`, `.vm-option__swatches`, `.vm-buy__trust`, `.vm-buy__ship [data-sk-assure]` | \"buy box\" | `sk-pdp.js` (`data-sk-buy`) |",
     "| Buy box | `.vm-buy`, `.vm-option__swatches`, `.vm-buy__trust`, `.vm-buy__ship [data-sk-assure]` | \"buy box\" | `sk-pdp.js` |"),
])
p = H / "docs/05-COMPONENT-MAP.md"
t = p.read_text(encoding="utf8")
lines = t.split("\n")
for i, l in enumerate(lines):
    if l.startswith("| Sticky bar |"):
        lines[i] = "| Sticky bar | `.vm-sticky-atc` > `.vm-sticky-atc__row` with `img`, name, compare, price, **`button.sk-sticky-opt`** (option chip) and **`button.sk-sticky-add`** (the live `[data-vm-sticky-add]` \"Add to cart\" button); state class `sk-in`, `body.sk-sticky-on` | \"sticky bar: slim, shows only once the buy buttons have scrolled away\" (`sk-pdp.css`) | `sk-pdp.js` (show / hide), `sk-enhance.js` (builds the chip, keeps its text in step with the buy box), `sk-cards.js` (`skOpenQuickShop(handle, pre)` opens the option sheet) | appears only after the main buy buttons leave the screen; **only Add to cart (v1.1: no Buy now)**; the chip shows the chosen options (\"30A\") and a chevron, tapping it opens the quick shop sheet pre-filled with the buy box's choices; on phones the row is price + chip + button, 42 px high | the Add button must keep submitting the live product form |"
    if l.startswith("| Mega menu tiles |"):
        lines.insert(i + 1, "| Burger menu (below 1280 px) | `#VmMobileMenu.vm-header__mobile` > `a` rows and `details.sk-mnav` > `summary` + `div.sk-mnav__body` (links + `a.sk-mega__tile`) | \"burger menu v2 (phones and tablets)\" (`skims.css`, end of file) | the live `data-vm-burger` toggle in `velomora.js` (adds `.is-open`) | uppercase tracked 13 px rows, 56 px high, hairlines; opened group = links left, 4:5 photo tile right (132 px, 190 px from 600 px width) with an uppercase caption; full-height scrolling panel; a scrim dims the page (`body:has(.is-open)::after`) | the wrapper div exists because `<details>` ignores `display:grid` in older browsers |")
t = "\n".join(lines)
p.write_text(t, encoding="utf8")

# ---------------------------------------------------------------- 07 new text + cautions
rep("docs/07-CLAIMS-AND-OPEN-ITEMS.md", [
    ("Status 2 Dec 2026.", "Status 2 Dec 2026 (package v1.1)."),
    ("| quick shop (every card) | \"Quick shop\", \"Select <option>\", \"Add to bag · price\" | new interface text | none |",
     "| quick shop (every card, and the product-page bar's option chip) | \"Quick shop\", \"Select <option>\", \"Add to bag · price\"; chip fallback text \"Options\" | new interface text | none |"),
])

# ---------------------------------------------------------------- 08 QA
rep("docs/08-QA-AND-TESTING.md", [
    ("Status 2 Dec 2026.", "Status 2 Dec 2026 (package v1.1)."),
    ("| `swatch_clip.py [handle...]`", "| `fix3_test.py` | v1.1 fixes on phone (390) and tablet (820): the burger menu opens, an opened group shows its photo tile (image loaded), the product-page sticky bar has no Buy now, its option chip shows the chosen size and opens the option sheet pre-filled, choosing another size and \"Add to bag\" fills the drawer, and the bar's own \"Add to cart\" fills the drawer. `fix3_shots.py` writes before / after phone screenshots (`_shots/fix3/`) | all true, errors: none |\n| `swatch_clip.py [handle...]`"),
    ("- [ ] Sticky bar: shows only after the buy buttons leave; has the bag icon and Buy now; shows the chosen size / colour.",
     "- [ ] Sticky bar: shows only after the buy buttons leave; one button \"Add to cart\" (no Buy now); the chip beside it shows the chosen size / colour and opens the option sheet; choosing there and adding works; on a 320 px phone price + chip + button fit on one line."),
    ("- [ ] Colour dots select, show a name, and the photo changes where a set exists.",
     "- [ ] Colour dots select, show a name, and the photo changes where a set exists.\n- [ ] Phone (up to 749 px): the SALE tag and the quick-shop square are small and the whole photo is visible; slider arrows still show."),
    ("- [ ] Phone: burger left, logo centred",
     "- [ ] Burger menu (phone and tablet): uppercase rows; opening a group shows links on the left and a photo tile on the right; page dims behind; scrolls when long; closes with the burger.\n- [ ] Phone: burger left, logo centred"),
])
print("docs patched")
