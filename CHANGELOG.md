# Changelog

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
- The four accordions (Product two-liner, Product description, Fabric & specs, How to use) are now one Skims-style **tab row**. The row is a filled Oat band with hairlines and dividers (so it does not get lost between the info lines and the video strip); the active tab is Pearl, bold, with a 3 px ink bar on top. This saves roughly a screen of height. Titles and bodies are the live text.
- Files: `theme-files/css/sk-pdp.css`, `theme-files/js/sk-pdp.js` (section 2b), `build-scripts/build.py`. Docs: `docs/01` M27, M28; `docs/05` tabs row.

**Tests (same files as in this package, 2 Dec 2026):** card, product-page, sweep and v1.1 tests ok; no sideways overflow at 320 to 1920 px on the collection, home, a product and a collection page; all 232 pages at 390 px and 1440 px (see `docs/08`).

**Added (same version):** `docs/visual-preview/` with 14 reference screenshots and a prompt for a "live visual preview" artifact (so the design can be seen and read in a chat without Vercel); `build-scripts/make_visual_pack.py` remakes the screenshots. `docs/03` section 4 explains it.

**Online preview:** the preview is now deployed (Vercel, public, `noindex`): https://velomora-redesign-preview.vercel.app (same files as `preview-site/`). Re-deploy after any change: copy `preview-site/` to a folder and run `npx vercel deploy --prod`.

**Not changed:** brand rules and palette, claims list, the keep-as-live list.

## v1.1, 2 Dec 2026, evening (three fixes from the founder's phone review)

**1. Phone product cards: the photo must show in full**
- The SALE tag was too big on phones. Now 8 px type, 3 x 5 px padding, translucent Pearl background, 6 px from the corner.
- The quick-shop square was 44 px. On phones (up to 749 px) it is now 30 px with a 15 px icon and sits 6 px from the corner. Larger screens keep 44 px.
- The slider arrows were **not changed** (the founder asked to leave them as they were).
- Files: `theme-files/css/sk-cards.css` (section "phone cards"). Doc: `docs/01` M12, `docs/02` section 6.

**2. Burger menu (phones and tablets, below 1280 px) now looks like the desktop menu**
- Before: the old theme look (plain 16 px sentence-case rows, no photos).
- Now: uppercase tracked 13 px rows with hairlines (like the desktop navigation), opened group = links on the left and a 4:5 photo tile with an uppercase caption on the right (the same photos as the desktop dropdown), a full-height scrolling panel, and a quiet scrim behind it.
- Markup: each `<details>` group gets a wrapper `div.sk-mnav__body` holding its links and the photo tile (a `<details>` ignores `display:grid` in older browsers, so the grid is on the wrapper). New markup change **M26**.
- Files: `theme-files/css/skims.css` (end of file, "burger menu v2"), `build-scripts/build.py` (step 2b). Docs: `docs/01` M26, `docs/05` (burger menu row), `docs/02` section 6.
- The desktop dropdown is unchanged.

**3. Product page sticky bar: Add to cart only, and options can be chosen**
- **Buy now removed** from the sticky bar (the buy box above keeps its own Buy now, as live).
- The bar now has the live "Add to cart" button (it keeps `data-vm-sticky-add`, so the live form submit still runs) and an **option chip** showing the chosen size / colour (for example "30A"). Tapping the chip opens the quick shop sheet pre-filled with the buy box's choices; choosing there and pressing "Add to bag" adds to the cart.
- Phones: price + chip + button on one line (42 px high).
- Files: `theme-files/css/sk-pdp.css`, `theme-files/js/sk-enhance.js` (builds the chip), `theme-files/js/sk-cards.js` (`skOpenQuickShop(handle, pre)`), `theme-files/js/sk-pdp.js` (old Buy now handler removed), `build-scripts/build.py`. Docs: `docs/01` M15, section 7; `docs/05` sticky bar row; `docs/07` new-text list.

**Tests (run on the same files that are in this package, 2 Dec 2026)**: product-page sweep 13 pages ok; all 232 pages loaded at 390 px and at 1440 px with 0 problems; card, product-page and swatch tests ok; new script `build-scripts/fix3_test.py` covers the three fixes on a 390 px phone and an 820 px tablet (all true, no errors). `pdp_sweep.py` now checks the new sticky bar (Add to cart + option chip, no Buy now). Not tested on real phones or Safari (see `docs/07` E1). Details: `docs/08-QA-AND-TESTING.md`.

**Documents changed:** README-START-HERE, this CHANGELOG (new), docs 01, 02, 03 (Developer Hub prompt now transcribes M1 to M26 and the changelog), 04 (diary), 05, 07, 08, `inventories/` (regenerated).

**Not changed:** brand rules, colours, fonts, the claims and open-items list, the keep-as-live list, the slider arrows on cards.

## v1.0, 2 Dec 2026, afternoon

First complete package: 232-page redesign preview, theme files, build scripts, image-generation scripts, documents 00 to 09, brand guidelines, artifact prompts.
