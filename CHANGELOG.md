# Changelog

## v1.4, 6 and 7 Dec 2026 (product page polish)

Design and loading only, on the 13 product pages. No words changed and the founder's saved section order is kept. The new rules are two blocks at the end of `sk-pdp.css`. Only point 1 also touches the header on every page.

**1. Faster first screen.** Every image on a product page started downloading at once: 57 files, 3.4 MB, all competing with the first photo. The first gallery photo is now fetched first (`fetchpriority="high"`), and every image below the header waits until it is close to the screen (`loading="lazy"`). The payment icons on Buy now are the one exception. Measured on the Rabbit Bunny Ups page in Chromium with the cache off, the first photo now appears after 1.4 s on a phone (it was 2.3 s) and 1.4 s on a desktop (it was 1.8 s). By the time the page settles, a phone has downloaded 2.8 MB in 38 files and a desktop 2.5 MB in 43, against 3.4 MB in 57 for both before. Nothing shifts as the images arrive (layout shift 0). On every page the six desktop dropdown photos are lazy too, so phones, which never show those dropdowns, skip about 290 KB. On phones the gallery thumbnails still pull the full 1400 px photos, because the preview keeps one size of each; on Shopify they should ask for a small size (`docs/05`, D).

**2. WhatsApp tile.** On product pages the tile covered what people were reading: review stars and section headings at the left edge on desktop, and on phones, where the sticky bar lifts it 72 px, card prices, feature text and FAQ questions. It now slides away while the page scrolls down and comes back on any scroll up. Near the top of the page it always shows, and it stays visible when someone tabs to it. Other pages keep their current behaviour.

**3. Photo counter and Sale tag.** The counter ("01 / 05") was a pill, and the brand has no pills, so it is now a square tag. It and the Sale tag on the first photo are both 11 px (they were 10.5 and 9 px, under the brand's smallest size) and the same height. On desktop the counter touched the header line at the top of the page. It now sits 12 px inside the photo, level with the Sale tag.

**4. Buy box: fewer boxes.** Beside the photos, the buy box was a stack of frames: the PREPAID5 line, the size chips, the quantity box, Add to cart, Buy now, the "Will this work under your outfit?" card, and a tab band with a cell drawn around each tab. The offer line and the outfit card also had a wine tint that read as pink on Pearl. Now only the controls have frames: the size chips, Add to cart, Buy now and the PREPAID5 code. The offer line has no box but is easier to see: the whole line is Wine at 13 px, and the code is the same square chip as in the announcement bar. Tapping the code copies it and shows a tick. The outfit card is a link line: the question is underlined and turns Wine on hover, and the sentence under it is Ink-3. The quantity box is a flat Oat field with no outline. The tabs are plain text on one hairline. The open tab is ink with a 2 px ink rule under it, and the rest are Ink-3. The Oat band, the lines between tabs and the bar on top are removed, which changes the v1.2 tab look (M27). The hairline above the tabs is removed too, and the delivery lines get 10 px more room above them.

**5. "Popular this week".** The strapless bra card has no colour dots, so its name, price and rating sat 48 px higher than the other cards in the row. Cards now keep the dots' row even without dots, and a one-line name keeps room for two, as the home page's new arrivals already do.

**6. Touch screens and phones.** Size Guide was 17 px tall to tap and the rating link 21 px. On touch screens both get an invisible 44 px tap area, and the quantity buttons are 40 px on tablets, as they already were on phones. Nothing moves on screen. On phones the review page buttons were 66 px wide, so the arrow wrapped onto a second row; they are 44 px now and fit on one row.

**Files:** `sk-pdp.css` (the "v1.4: product page polish" and "v1.4: a calmer buy box" blocks at the end); `sk-pdp.js` (section 4, the WhatsApp tile); `sk-enhance.js` (`offerCode()` also turns the code in the PREPAID5 line into the copy chip); `build-scripts/build.py` (new `pdp_image_loading()`; the dropdown photos are lazy); the 13 product pages and the header of every page (loading attributes); the asset `?v=` tag on all 232 pages. Docs: `docs/01` (M16, M27, M28 and M30 updated, new M31), `docs/05` D, `docs/08`.

**Tests:** each of the 13 product pages at 390, 768 and 1440 px, compared with the same page before the change: same visible text, no sideways scroll, no script errors, no failed requests, no broken images, sticky bar as before, first photo fetched first, Sale tag and counter 11 px and square, the WhatsApp tile away while scrolling down. After the buy box change (point 4), all 13 pages were checked again at the same three widths: the buy box text was the same, nothing scrolled sideways, no script errors appeared, and the tab row scrolled sideways only on phones. The PREPAID5 chip copied the code at 390 and 1440 px, and the announcement bar chip still worked. Checked by hand in Chrome at 375 px: the tile leaves on scroll down and returns on scroll up, and the lazy video posters in the tabs show. Chromium only, like the earlier versions.

## v1.3, 2 and 3 Dec 2026 (home page polish)

Design only, mostly on the home page. No words changed and the founder's saved section order is kept. The home page rules are in one file that loads on the home page only; the few changes every page shares (points 8, 9, 11, 12 and 14) are in `skims.css`, `sk-cards.css` and `sk-enhance.js`.

**1. One spacing rhythm.** Each section wrapper already gave 88 px, but six sections added 72 to 88 px of their own and two more added padding on a background that matches the page. Gaps ran from 88 to 251 px on desktop and 64 to 178 px on phones. The wrapper now sets every gap: 88 px on desktop and 64 px on phones, as in the brand book. With the marketplace band changes (point 10) and the larger review photos (point 13), the page is 1,074 px shorter on desktop and 800 px shorter on phones.

**2. Hero on tablets.** Upright tablets (750 to 989 px): the photo sits higher, so the eyebrow and headline land on the black below the model, and the reviews pill is hidden below 990 px as it already was on phones. Small laptops (990 to 1279 px): a narrower copy column and the category links in a 2 x 2 grid, clear of her arm. Below 990 px the two link columns share the width, so a long label wraps (at 320 px "Adhesive bras" pushed the page 18 px wide). Desktop links get a 32 px hit area. The hero copy rises in over 0.4 s, and stays still with reduced motion. On a reload Chrome restores the scroll position by keeping one element in place. It used to pick the hero copy, or a section that fades in on scroll, while that element was still 12 to 14 px low, so each reload left the page that much further down, under the offer bar. Both are now excluded from that choice (`overflow-anchor: none`).

**3. New arrivals.** Names, prices and ratings line up across the row: a one-line name keeps an empty second line, and cards without colour dots keep that row. The 32 px quick-add circle gets a 44 px tap area and a name for screen readers ("Add to bag: <product name>").

**4. Collection tiles.** Each arrow follows its own label (it sat 16 px from the next tile's label) and moves 4 px on hover. On phones the rows are 28 px apart (they were 10 px), so a label that wraps to two lines clearly belongs to the photo above it.

**5. "Dress with purpose".** The subline was an italic the browser made up from a weight that is not loaded. It is now Barlow Condensed 600, upright, with 30 px above the Velomora script as before. Below 1024 px, where the band stacks under its photo, the text starts on the page's 16 px edge like every other section (it was 40 px in).

**6. Story.** The colon after the quote shows again (it is in the live text), and the sentence carries on below it. The outlined headline keeps its full size.

**7. Contrast and small text.** Trust-strip small lines and review product links move from Mute (3.5:1 on Pearl) to Ink-3 (6.2:1), and the trust icons are Ink. Nothing on the home page is under 11 px (tablet tile labels, phone hero eyebrow); the phone hero paragraph is 15 px. On phones the "Built for skin" rows use the page edges beside 44 px icon rings, and on upright tablets (750 to 989 px) the panel's text starts on that edge too (it was 49 to 52 px in).

**8. All pages (`skims.css`).** The keyboard focus ring is cream on the hero, wine, story and marketplace bands, where ink could not be seen. The WhatsApp tile's "1" badge is hidden: it was fixed markup, not a real unread count. The "How to wear it right" timeline line now runs to the right edge of the last card. It used to stop at the third dot and left a column of empty space (home, shapewear size finder and body shape calculator).

**9. Footer (all pages).** The newsletter title is set like every other section title (Barlow Condensed 800, caps). Both newsletter columns start at the top. The email box and the Subscribe button are both 52 px tall (they were 44 and 48), and below 360 px the button goes under the box so the address has room. "Star Velomora on Google" (Google draws its button there on the live site) sits under a hairline as its own item instead of reading as more small print. The brand column now holds only the brand and the ways to reach us: four lines of text on desktop instead of eight. WhatsApp and email each sit on their own line and are links (13 px, with "(chat only, no calls)" in Ink-3). The address and the ISO line move down to the fine print above the copyright line; `sk-enhance.js` moves them, so the words stay the same. The social icons are 18 px in 44 px targets, without the live theme's near-invisible circles. The WhatsApp tile now hides as soon as the footer starts. It used to wait for the giant wordmark, so it covered the address while people read the footer.

**10. Marketplace band (home).** The band was 52vw tall (680 px at 1307) but its photo is only 42.4vw (554 px), so the extra height became an empty black area above the headline. The band now follows the photo (440 to 680 px). The logos are square 200 x 200 tiles with the mark in the middle third, so the strip was 158 px tall for marks about 30 px high. Each tile now shows its middle 45 %: the marks keep their size and the strip is 90 px. The band also touches its neighbours now. The usual gap above and below it showed as two empty Pearl stripes between solid blocks (the trust strip above, the footer's oat newsletter band below), so it sits right under the trust strip and right on the newsletter band. This holds only while the saved order puts it there. Below 990 px, the trust strip's 2 x 2 grid had a 24 px gap that broke its dividers into pieces and left an empty row between the pairs. The lines now join, and the cells use the page's 16 px edge (they were at 10 to 12 px), and no label wraps onto more lines than before.

**11. Offer bar (all pages).** The bar is 34 px tall with 12 px text (it was 29 px and 11.5 px). PREPAID5 is now a square chip with a copy icon: a tap puts the code on the clipboard and the icon turns into a tick for 1.8 s, and screen readers hear "Copied PREPAID5". The words are the same: `sk-enhance.js` builds the chip from the bar's own bold text, and leaves the bar alone if its message has no code. The bar is now Wine (`#6A1228`, the brand's one accent) with Pearl text at 11.4:1, so the offer stands apart from the soft-black hero and from the pearl header on other pages. The brand guide keeps bars neutral, so this is open item D10 for the founder; going back to Pearl means deleting one block in `skims.css`. The hero also started 1 px below the header's edge, which left a hairline of page background above it; the header now pulls it up by its full height.

**12. Card small print and header icons (all pages).** On every product card the rating line was 3.5:1 on Pearl and the struck MRP 4.3:1, both under the 4.5:1 that small text needs. The rating is now Ink-3 (6.2:1) and the MRP a darker grey (`#726E6A`, 4.8:1). The MRP stays grey and struck through, so the crimson price is still the one that stands out (`sk-cards.css`). Below 1280 px the search, account and bag icons were 28 to 30 px wide and 36 to 38 px tall to tap. An invisible layer now adds 4 px above and below and 2 px at each side, so the three neighbours meet without overlapping (1 px under 360 px, where they sit closer), and the menu button is 44 x 44 (`skims.css`). Nothing moves on screen.

**13. Review cards (home).** Each review is now one card: a flat Oat panel, the photo inset 10 px (8 px on phones), and a hairline above the reviewer's name. On desktop the slider shows three whole cards. It showed 3.4, so the fourth was cut mid-word at the right edge. Tablets and phones keep the partial card that tells people to swipe. Review text on Oat is 5.8:1. The photos are bigger on desktop, so the section is 96 px taller there (45 px on phones). The idea came from a Lovable version of the page; its gradients, shadows, bronze stars and copy changes were left out.

**14. Header dropdowns (all pages).** The names started 46 px inside the panel (the old dropdown rule's 22 px link padding inside the panel's own 24 px) while the photo sat 24 px from its edge, which left a wide gap between the two. Names and photo now sit 24 px from their edges with 40 px between them, and the names are 14 px. The photo showed the first item and nothing marked which one. That name is now underlined and the others are a step quieter (Ink-3). Pointing at or tabbing to another product swaps in its photo, caption and link, and the first item comes back when the dropdown closes. Each product link carries its photo as `data-sk-img`, and `sk-enhance.js` does the swap. The six new photos (`mega-bunny`, `mega-lace`, `mega-sculpt`, `mega-bioglue`, `mega-dtape`, `mega-gym`) are cut from the card photos with the same framing as the existing ones (`make_mega.py`). A link with no photo of its own (a collection, the resources pages) leaves the current one in place.

**Trials for the founder (not decided).** Five ideas from the Lovable comparison are in the preview as trials, because each one goes against a choice Faiz made. They are in `sk-home-try.css` and `sk-home-try.js` (home page only), and each is an open item in `docs/07` (D11 to D15). The script turns them on as classes on `<html>`. Add `?try=off` to the address to see the page without them, or `?try=hero,news` to see only some.

- **T1. Hero buttons on desktop:** "Shop now" filled in Cream and "How to wear it" outlined, 50 px tall as on phones, instead of underlined text links. The category links sit in a thin frame: one row from 1366 px, a 2 x 2 table below that so they stay off her arm.
- **T2. Header:** solid Pearl over the hero too, instead of see-through with white icons while the page is at the top.
- **T3. Collection tiles:** the label sits on the photo in a flat soft-black strip (7.7:1 or better), with a small 01 to 04 on the backdrop. There is no gradient, as the brand guide asks. On phones the rows go back to 8 px apart.
- **T4. Short product names:** each card name is cut at its first " | " or " - " and loses " for Women" ("Strapless Backless Adhesive Bra", "Rabbit Bunny Ups Breast Lift Tape", "Reusable Nipple Covers", "Boob Tape"), so the trial writes no new words. On phones a one-line name keeps an empty second line so prices stay level. In the live theme this would be a short-name metafield, and it would apply to every card, not only the home page.
- **T5. Newsletter band in Wine (home):** The input is Pearl, the button is Cream with Wine text, and the small text is 7.2:1 or better. With the offer bar and the "Built for skin" panel, the home page would have three Wine areas. On the live site the Google "preferred source" button inside the band would need its dark theme (`data-theme="dark"`).

To keep a trial, move its block into `sk-home.css` (T4 goes into the card snippet) and delete the rest. To keep none, delete both files and their lines in `build.py`.

**Kept as decided:** underlined hero links on desktop, crimson sale prices, outfit-first collection tiles, the wine "Built for skin" panel and its plain-box chip, the full-size story headline, the soft-black bands.

**Files:** new `theme-files/css/sk-home.css` (and `preview-site/assets/css/sk-home.css`); `skims.css` (5 rules and the "v1.3: footer", "v1.3: announcement bar" and "v1.3: header icon tap areas" blocks); `sk-cards.css` (a "v1.3: card small print" block); `sk-cards.js` (quick-add names); `sk-enhance.js` (WhatsApp tile hides from the top of the footer; footer contact links and fine print; dropdown photos follow the pointer; the offer code copies on tap); `build-scripts/build.py` (`MEGA_ITEM_IMAGES` for the dropdown photos; loads `sk-home.css`, and the trial files `sk-home-try.css` and `sk-home-try.js`, on `/`). Docs: `docs/01` sections 5 and 6 (M29, M30), `docs/05` B, `docs/07` C12 and D7 to D10, `docs/08` (announcement bar check).

**Tests:** gaps measured at 1440 and 390 px; no home page text under AA contrast at 360, 390, 768, 1024 and 1440 px; header tap areas hit-tested from 320 to 1440 px; footer columns and fine print checked from 320 to 1440 px; no sideways scroll at 320, 360, 390, 430, 768, 820, 1024, 1280 and 1440 px; no script errors. Chromium only, like the earlier versions.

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
