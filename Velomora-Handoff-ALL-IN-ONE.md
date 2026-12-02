# Velomora website redesign: complete handoff in one file

Package v1.2, 2 Dec 2026. This single file holds the text of the handoff so it can be sent, downloaded or read by an AI in one go.

- **Live preview (public, every page, real photos):** https://velomora-redesign-preview.vercel.app
- **Full package (zip, 131 MB: preview site, CSS / JS, build scripts, image prompts, all documents, inventories, screenshots):** `Velomora-Handoff-Package-v1.2.zip`
- **Not in this file** (they are in the zip): the full page list (`docs/inventories/PAGE-INVENTORY.csv`, 232 pages), the image list (`IMAGE-INVENTORY.csv`, 293 images), the class index (`SK-CLASS-INDEX.md`), the design diary (`docs/04`), the photo brief (`docs/09`), the artifact prompts (`docs/03`), reference screenshots (`docs/visual-preview/`).
- Founder decides all colour, copy, photo and claim questions.

## Contents
1. Start here
2. Changelog
3. 00 Agent brief (one page)
4. 01 Developer handoff
5. 02 Brand guidelines
6. 05 Component map
7. 06 Image provenance
8. 07 Claims and open items
9. 08 QA and testing
10. Product data (13 products)
11. CSS design tokens


---

<!-- ===== README-START-HERE.md ===== -->

# Velomora website redesign: start here

Package version 1.2, 2 Dec 2026 (what changed since 1.0: `CHANGELOG.md`). Owner and decision-maker: the founder (Faiz).

This package holds **everything** about the Velomora redesign: a clickable 232-page website preview, the new CSS and JavaScript, the brand rules (fonts, colours, photography, social media), and the documents a developer needs to put it on the live Shopify store. Nothing here changes the live store.

## Open the website preview

Online: https://velomora-redesign-preview.vercel.app (works on a phone too). Or on your computer in 1 minute:

You need Python 3 (nothing else to install).

```powershell
python serve_preview.py
```

A browser opens at `http://localhost:4361`. Click around: home, any collection, any product, the cart (bag icon), the calculators under Resources. (The cart in the preview is a stand-in; the calculators' maths and checkout are the live site's and are not in the preview.)

## What to read, by role

| you are | read, in this order |
|---|---|
| **Developer (Rahman bhai)** | `docs/01-HANDOFF-FOR-DEVELOPER.md` (the plan) > `docs/05-COMPONENT-MAP.md` > `docs/07-CLAIMS-AND-OPEN-ITEMS.md` > `docs/08-QA-AND-TESTING.md` > `docs/inventories/` as lookups |
| **Designer, social media editor, ads person, freelancer** | `docs/00-AGENT-BRIEF.md` (one page) > `docs/02-BRAND-GUIDELINES.md` (full rules, social media section 9) > `docs/06-IMAGE-PROVENANCE.md` |
| **An AI agent** | `docs/00-AGENT-BRIEF.md` first, always. Then `docs/02-BRAND-GUIDELINES.md` for anything you make |
| **Photographer / studio** | `docs/09-PHOTO-BRIEF.md` and section 7 of `docs/02-BRAND-GUIDELINES.md`; the product page lists in `docs/inventories/PRODUCT-DATA.md` show the slots |
| **Founder** | `docs/07-CLAIMS-AND-OPEN-ITEMS.md` (what only you can decide) |

## The five rules that never bend

1. **No pink, peach, blush; no gradients; no cold black-and-white.** Warm Pearl / Oat / Stone, Ink text.
2. **Colour follows the garment in the photo.** UI (buttons, bars, tags) stays neutral.
3. **Fonts:** Barlow Condensed 800 uppercase headlines + Inter. The logo is the supplied file, never retyped or recoloured.
4. **Real is real:** reviews, customer photos, certificates and videos are never invented. The AI photos in the preview are stand-ins for design, not product photography.
5. **Keep as live:** the certificate, reviews (Judge.me), videos, calculators' logic, checkout (Shiprocket). See `docs/01-HANDOFF-FOR-DEVELOPER.md` section 12.

## What is in the package

```
README-START-HERE.md       this page
CHANGELOG.md               what changed in each package version
serve_preview.py           opens the preview (python serve_preview.py)
make_workspace.py          sets up the folder layout the test scripts expect (docs/08)
docs/                      all documents (numbered), and docs/inventories/ (machine-made lists)
preview-site/              the website preview: 232 pages, CSS, JS, fonts, images
theme-files/               the new CSS / JS / fonts / logos separated for porting
build-scripts/             the Python that generated the preview + tests (reference)
image-generation/          prompts, scripts and reference photos for the AI stand-in images
```

The documents:

| file | what it is |
|---|---|
| `docs/00-AGENT-BRIEF.md` | one-page brand brief to paste into any agent or freelancer brief |
| `docs/01-HANDOFF-FOR-DEVELOPER.md` | the developer plan: CSS order, 28 markup changes, JS, pages, keep-as-live list, rollout |
| `docs/02-BRAND-GUIDELINES.md` | brand: voice, logo, colour, typography, UI, photography, AI images, social media, packaging |
| `docs/03-ARTIFACT-PROMPTS.md` | three prompts that turn these docs into shareable web pages (Developer Hub, Brand Guidelines, Social Kit) |
| `docs/04-DESIGN-DECISIONS-LOG.md` | the build diary: every decision and why (long; early parts are superseded) |
| `docs/05-COMPONENT-MAP.md` | each component: markup, CSS block, JS, behaviour, port note |
| `docs/06-IMAGE-PROVENANCE.md` | which images are real, which are AI, how they were made, how to replace them |
| `docs/07-CLAIMS-AND-OPEN-ITEMS.md` | claims to verify, risks, open questions, who decides |
| `docs/08-QA-AND-TESTING.md` | automated checks and the manual device checklist |
| `docs/09-PHOTO-BRIEF.md` | the original studio shoot brief (predates the AI stand-ins) |
| `docs/inventories/` | `PAGE-INVENTORY.csv` (232 pages), `IMAGE-INVENTORY.csv` (293 images), `PRODUCT-DATA.md` (13 products), `CSS-TOKENS.md`, `SK-CLASS-INDEX.md` (new classes), `ORIGINAL-IMAGE-SLOTS.csv` |
| `docs/visual-preview/` | 14 reference screenshots (desktop 1440, phone 390) and `PROMPT-live-preview-artifact.txt`: a prompt that turns them into an interactive, annotated artifact of the website (no Vercel needed) |
| `docs/design-boards/` | before / after and mood boards made during the design |
| `docs/pdp-image-plan/` | per-product image plans (overview sheets) |

If two documents disagree: **the code in `preview-site/` and `theme-files/` wins over the docs; `02-BRAND-GUIDELINES.md` wins over the design log (04); the founder wins over everything.**

## Links (fill in after publishing)

- Package zip: `{{ZIP_URL}}`
- Website preview (online, public, not indexed by search engines): https://velomora-redesign-preview.vercel.app  (every page of the real design, with the real photos; the cart, calculators' maths and checkout are not live)
- Developer Handoff Hub (artifact): `{{HUB_URL}}`
- Brand Guidelines (artifact): `{{BRAND_URL}}`
- Social Media Kit (artifact): `{{SOCIAL_URL}}`

## Contact

The founder decides all colour, copy, photo and claim questions. Contact: `{{CONTACT}}`.


---

<!-- ===== CHANGELOG.md ===== -->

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


---

<!-- ===== docs/00-AGENT-BRIEF.md ===== -->

# Velomora: one-page brief for every agent, designer and freelancer

Paste this page (or its link) into the instructions of anything that makes Velomora work: website, social media, ads, marketplace images, videos, copy. Version 1.0, 2 Dec 2026. The full rules are in `02-BRAND-GUIDELINES.md`. This page is the short version. If the two disagree, the full document wins; tell the founder.

## What Velomora is
Indian invisible bodywear for Indian women (Noida): nipple covers, stick-on and backless bras, boob tape, double-sided tape, shapewear, occasion kits. Promise: **Skin-safe. Climate-tested. Tones that match. Honestly priced.** Lines we use as written: "Held by nothing. Owned by you." / "Everything invisible." / "Built for skin, not just outfits." / "Dress with purpose, walk with confidence."

## The 12 rules
1. **Palette (web, social, ads):** Pearl `#FAF8F4` page, Oat `#F3EFE7`, Stone `#E6DFD2`, Greige `#D8D0C8` (photo backdrop), Ink `#2A2722` text. Accents: Walnut `#7B5E48` (tiny labels), Wine `#6A1228` and Soft black `#2A2829` (only when the garment in the photo is wine or black), sale red `#B3261E` for discount text only.
2. **No pink, peach, blush, rose. No cold black-and-white look. No gradients. No heavy shadows.** Founder rejected them on 1 Dec 2026.
3. **Colour follows the garment in the photo.** Wine garment: wine section. Black garment: soft-black section. Beige garment: greige. Buttons, bars, tags stay neutral. One accent per screen or post.
4. **Fonts:** headlines **Barlow Condensed 800, UPPERCASE**, line-height 0.98, tracking +0.02em. Everything else **Inter** (400 to 700). Hindi: Noto Sans Devanagari. Both fonts are free (Google Fonts). The font files in the package lack the rupee sign: in images and videos write prices as "Rs 899".
5. **Logo:** only the supplied wordmark file (`velomora-wordmark.svg`), never retyped or recoloured. Its own plum-brown gradient (`#4D3132` to `#836969`) on light backgrounds; flat white on dark or photo. Clear space = height of the "V".
6. **Shape language:** square corners (0 to 2 px), 1 px hairlines, photos edge to edge.
7. **Photos:** seamless warm-greige studio, one soft key light from the left, full-length first, serious editorial expression (not catalogue smile), different model per product family, many skin tones and sizes. Nothing explicit; nipples never visible.
8. **Product shown honestly:** adhesive pieces ultra-thin, flat, edges flush; stick-on bras cover only the breast (no band on the back); the Sculpt Bodysuit has a back band and is **not** backless.
9. **Real vs AI:** customer reviews, customer photos, certificates and videos are always real, never invented. AI photos are stand-ins for design only; label AI images where the platform requires; founder's rule is real products only in final photography.
10. **Voice:** calm, plain, specific, warm. Occasions and outfits, not "flaws". Honest about limits. No skin-lightening or "fair" talk, no medical claims, no "waterproof", no body shaming, no fake urgency, no fake quotes.
11. **Social:** feed 1080x1350 (4:5), stories and reels 1080x1920 (keep top 250 px and bottom 340 px free), margins 64 px, flat tonal backdrop picked from the garment, Barlow Condensed headline (2 to 6 words) + Inter support line, max two colours plus the photo, small wordmark on the cover or last slide only. Backgrounds table: `02-BRAND-GUIDELINES.md` section 9.2.
12. **Marketplaces** (Myntra, Flipkart, Amazon, Ajio, Nykaa) keep their own locked listing palette (blush `#F9D9CC`, coral `#EE8A74`, cocoa `#3E2620`, cream `#FFF4EC`, Manrope headlines) until the founder decides otherwise. Always check the portal's own image and video rules first.

## Company facts (always identical)
Velomora Ventures, ISO 9001:2015 certified. Shop No. 41, Sector 76, Noida, Gautam Buddha Nagar, UP 201301. WhatsApp +91 84483 92996 (chat only, no calls). hi@velomora.com. UPI, cards, partial COD; extra 5% off online with code PREPAID5.

## Where things are
Developer package (zip): `Velomora-Handoff-Package.zip`, or the folder `Velomora-Handoff\` on the founder's computer (`C:\Users\HP\Downloads\Velomora GST Report Apr-Sep 2026\Velomora-Handoff\`). Start at `README-START-HERE.md`. The clickable website preview: `preview-site\` (run `python serve_preview.py`).

## Before anything goes out
- [ ] palette and fonts as above; no pink; no gradient
- [ ] real wordmark file, not retyped
- [ ] claims are the live site's own words
- [ ] no invented reviews, customers or certificates
- [ ] AI images labelled where required
- [ ] checked the portal's format rules (marketplaces)
- [ ] founder approved (he approves colour, copy, and which photos stay)


---

<!-- ===== docs/01-HANDOFF-FOR-DEVELOPER.md ===== -->

# Velomora redesign: developer handoff (for Rahman bhai)

Status date: 2 Dec 2026 (package v1.2; see `../CHANGELOG.md`). Written so that nothing needs to be guessed. If something here and the code disagree, the code in `preview-site/` and `theme-files/` wins, and please tell us.

---

## 0. In one page

- **What this is:** a finished design for the whole Velomora website (232 pages) as a *static, clickable preview*. It is the live Shopify theme's own markup (same `vm-*` class names, same text) with a new "Skims-style" look layered on top: warm ivory page, uppercase condensed headlines, square corners, full-length model photography, a photo slider on every product card, quick shop, a better cart drawer, restyled calculators.
- **What you do:** port the look onto the live Shopify theme. Almost all of it is **CSS** (5 files, load order in section 5). A small amount is **markup** (list in section 6) and **JavaScript** (4 files, section 7). The preview's own cart (`skeleton.js`) is a stand-in and must be replaced by Shopify's cart.
- **Content rule:** words, prices, products and options are the live site's. Nothing was reworded; the only new words are the interface and assurance lines listed in `07-CLAIMS-AND-OPEN-ITEMS.md` section 1b.
- **Not ours to invent (keep exactly as the live site):** the ISO certificate image, customer review photos and live reviews (Judge.me), all videos, Shiprocket checkout / "Buy now", the calculators' logic, search suggestions. See section 12.
- **Photos:** every model / product photo in the preview is an **AI-generated stand-in** made to design the layout. They are NOT approved campaign photography. See section 10 before anything goes live.
- **Open the preview:** section 3. **Test it:** section 13.
- **Brand rules** (fonts, colours, photo and social-media direction): `02-BRAND-GUIDELINES.md`.

---

## 1. Package map

```
Velomora-Handoff/
  README-START-HERE.md            index
  serve_preview.py                opens the preview (python serve_preview.py)
  make_workspace.py               sets up the folder layout the test scripts expect (see 08)
  docs/
    00-AGENT-BRIEF.md             one-page brand brief for any agent / freelancer
    01-HANDOFF-FOR-DEVELOPER.md   this file
    02-BRAND-GUIDELINES.md        fonts, colours, logo, photography, social media, AI-image rules
    03-ARTIFACT-PROMPTS.md        prompts to turn the docs into shareable artifact pages
    04-DESIGN-DECISIONS-LOG.md    the build diary: every change, why, what was rejected (long; early parts superseded)
    05-COMPONENT-MAP.md           component -> markup -> CSS -> JS -> behaviour
    06-IMAGE-PROVENANCE.md        which images are AI, which are real, models, how to replace
    07-CLAIMS-AND-OPEN-ITEMS.md   copy claims to verify, new text added, risks, open questions
    08-QA-AND-TESTING.md          scripts, what they check, manual device checklist
    09-PHOTO-BRIEF.md             the original studio shoot brief (replace AI photos with real ones)
    inventories/
      PAGE-INVENTORY.csv          all 232 pages: url, type, title, h1, section ids, photo count
      IMAGE-INVENTORY.csv         every image file: pixels, KB, how often used
      PRODUCT-DATA.md             13 products: price, options, product-page photos, card photos
      CSS-TOKENS.md               the :root variables
      SK-CLASS-INDEX.md           every new sk-* class and data-sk-* attribute, with its CSS / JS files
      ORIGINAL-IMAGE-SLOTS.csv    the first skeleton's 1,525 image slots (for the photo shoot)
    design-boards/                before / after and mood boards made during the design (jpg)
    pdp-image-plan/               per-product image plans (overview sheets)
  preview-site/                   the static preview (open this; section 3)
  theme-files/                    the new CSS, JS, fonts and logos separated for porting (+ live-reference/, _preview-only/)
  build-scripts/                  the Python that produced preview-site, with raw/ (the 232 live pages) and the tests
  image-generation/               prompts, scripts and reference photos for the AI stand-in images (no PNG outputs, no API key)
```

---

## 2. What was done, and what stayed the same

Same as live: every page URL (232), all text, product names, prices, options, links, section order (except where the founder reordered), the live theme's class names, the live CSS (`velomora.css`, `base.css`, component CSS).

New: the look (CSS), the photography (AI stand-ins), product-page photo galleries, product cards, quick shop, cart drawer, tool-page styling, the blog photos, a few markup additions (section 6).

Founder decisions that shaped it (full detail in `04-DESIGN-DECISIONS-LOG.md`):
- Skims-like anatomy: image first, little chrome, square corners, tracked small caps, no cards, no gradients, no heavy shadows.
- Warm neutrals only. **No pink / peach / blush anywhere in the web design** (the live site used them; the founder rejected them). No cold grey-black-white either.
- Colour comes from the photo: a section takes the colour of the garment in its photo (wine, soft black); buttons, bars and tags stay neutral.
- The product page keeps the founder's saved section order; popular products above the video.
- Every product card: first photo = full-length standing model; since v1.2 the frame is Skims' 9:13 (the 4:5 files are cropped to it with `object-fit:cover`, about 13 % off the sides).

---

## 3. Run the preview

**Online (no install):** https://velomora-redesign-preview.vercel.app (public, `noindex`). The same files run locally as below.

`preview-site/` is plain static HTML. URLs are "clean" (`/products/boob-tapes`, no `.html`), as on Shopify, so use a server that does that:

```powershell
cd Velomora-Handoff
python serve_preview.py 4361                # needs only Python 3; serves preview-site/ with clean URLs
# then open http://localhost:4361
```

Alternatives: Vercel (a `vercel.json` with `cleanUrls: true` and `outputDirectory: preview-site` is included; it adds `noindex`), or any static host with clean-URL rewrites. Opening `index.html` by double-click works for the home page only (links need the server).

No build step is needed to use the preview. `build-scripts/` is only for regenerating or testing it: it includes `raw/` (the 232 live pages as saved on 1 Dec 2026, read-only) so `build.py` can run, and `make_workspace.py` (package root) sets up the folder layout the scripts expect (see `08-QA-AND-TESTING.md`). Rebuilding rewrites `preview-site/`, so copy it first.

---

## 4. How the preview is made (so you can read the code)

1. `fetch.py` read each live page once (read-only) into `_build/raw/`.
2. `build.py` (lxml) keeps the live markup and class names, applies the changes in section 6, writes `site/`.
3. The new look is **only added** in four CSS files and four JS files that load after the live ones; the live `velomora.css` is untouched.
4. `<body class="sk">` switches the whole look on: **every new rule starts with `body.sk`**. Remove the class and you are back to the live look. Use this for a safe, reversible rollout.
5. `skeleton.js` replaces Shopify's network calls with stubs and keeps a localStorage cart. **Preview only.**

---

## 5. CSS to port, and the order (this order matters)

Load after the live `base.css` / `velomora.css` / component CSS:

| # | file | what it is | pages |
|---|---|---|---|
| 1 | `skims.css` (92 KB) | the look: tokens, type, buttons, header, footer, hero, home sections, collection grid, blog, forms | all |
| 2 | `sk-cards.css` (13 KB) | product card slider, colour dots, quick shop sheet, cart drawer items / recommendations, mobile shop toolbar | all |
| 3 | `sk-pdp.css` (38 KB) | product page: stacked gallery, pinned buy box, section rhythm, FAQ, reviews, press, marketplace band | `/products/*` |
| 4 | `sk-tools.css` (17 KB) | calculators, converter, size finder, what-to-wear-under, contact form | `/pages/*` |
| - | `sk-layout.css` | the drag-and-drop section editor used during design. **Not for production** (it is switched off in this package) | none |

Fonts (self-hosted, `theme-files/fonts/`): Barlow Condensed 600 / 700 / 800 (headlines), Inter 400-700 (everything else). **Known gap:** these are Google's `latin` subsets and do not contain the rupee sign (U+20B9); every price falls back to a system font. Add the `latin-ext` subsets (with `unicode-range`) when you port; see `07-CLAIMS-AND-OPEN-ITEMS.md` E10. The live theme's Hanken Grotesk and Instrument Serif files stay in the repo but are not used by the new look (decision for the founder: keep or drop).

Design tokens: `inventories/CSS-TOKENS.md`. **Token-name trap:** `--blush`, `--rosewood`, `--malai`, `--mauve` keep the live theme's names but now hold warm neutrals (oat, walnut). They are not pink. Do not "fix" them to pink.

Breakpoints actually used: `max-width:989px` (tablet and phone layout), `750px` (phone), `min-width:990px` (desktop gallery / buy box), `1280px` (header switches between full menu and burger), and narrow-phone steps at 359 / 339 / 319 / 309px for the header logo and icons.

**Specificity gotchas learned the hard way**
- `body.sk main section{padding-block:0 !important}` removes all section padding; put padding on `.vm-container` or on inner wrappers (the tool pages do).
- The product-page buy box scrolls inside itself on desktop (`overflow-y:auto`), which clips anything poking out of its box (colour-swatch rings, focus outlines). It has 8px of inner room for that. Keep it.
- On product pages `sk-pdp.css` loads after `sk-cards.css`; a rule in the earlier file can be silently overridden.
- The theme's own mobile rule `.vm-shop__toolbar{flex-direction:column}` had to be overridden to get the one-line filter bar.

---

## 6. Markup changes (what `build.py` adds or changes; implement these in Liquid)

Everything not listed is the live markup, unchanged. "Section" = the section key in the page's section id (e.g. `...__hero`).

| # | where | change | CSS / JS |
|---|---|---|---|
| M1 | every page | `<body class="sk">`; the new CSS / JS links; `window.skCards` and `window.skOptions` data (preview only, see 7) | all |
| M2 | announcement bar | the countdown timer is removed (the offer text line stays) | `skims.css` |
| M3 | footer | the three link columns become `<details class="sk-ftr-acc">` accordions on phones (open and inert on wider screens); giant real-colour wordmark; WhatsApp float tile steps aside near the footer | `skims.css`, `sk-enhance.js` |
| M4 | header dropdowns | six dropdowns get a photo tile (`a.sk-mega__tile`) next to the links (Shop all bras, Shapewear, Nipple covers, Boob tape, Kits, Resources) | `skims.css`; images `mega-*.jpg` |
| M5 | home `hero` | `sk-hero-real`; optional video slot `video.sk-hero-video` with pause button (falls back to the poster photo if no file); copy, two buttons and four category links are restyled as one block | `skims.css`, `sk-enhance.js` |
| M6 | home `collections` | each of the 4 tiles gets a second image `img.sk-outfit` (the outfit photo answers "What are you dressing for?"); the product photo shows on hover (and as a slow crossfade on phones) | `skims.css` |
| M7 | home `steps` ("How to wear it right") | a photo `div.sk-step-media` is inserted at the top of each of the 3 `.vm-steps__card` | `skims.css` |
| M8 | home `reviews` | the 3 written quotes become a photo slider `[data-sk-rev]` fed with real review photos (arrows, progress bar, drag, gentle autoplay) plus a "View all reviews" button to `/pages/reviews` | `skims.css`, `sk-enhance.js`, `make_reviews.py` |
| M9 | home `story` ("Made with love") | headline split into two spans (second one outlined `.sk-outline`); the quote split into `.sk-story__q` / `.sk-story__c`; the four numbers count up once | `skims.css`, `sk-enhance.js` |
| M10 | home `signature` | title split into two spans (`.sk-outline`) | `skims.css` |
| M11 | home and product pages `retailers` band | a photo `div.sk-mkt-media` behind the band; the logo strip becomes an endless slider with one fixed colour window (logos show their real colour inside it) | `skims.css`, `sk-enhance.js` |
| M12 | **every product card** (grids, sliders, "Popular", recommendations) | **v1.2, measured on skims.com:** photo frame `aspect-ratio:9/13` (345 x 498 px at 1440, 195 x 281 on a 390 px phone); `.vm-pcard__media[data-sk-cs]` holds `div.sk-cs__track` with one `a.sk-cs__slide > img` per photo (`object-fit:cover`), two `button.sk-cs__btn` with Skims' thin long arrow (16 px, dark, 8 px from the edges), a 3 px progress line (dark segment on a light track) on the bottom edge; the floating **quick-add pill** `form.vm-pcard__add` (40 px circle, white 50 % + 12 px blur, 12 px from the right and 8 px from the bottom, Skims' bag-plus icon, always visible); under the photo: colour dots `button.sk-sw` (24 px, 8 px apart, selected = 1 px ring 4 px off the dot; no colour name), then the tag line (`span.vm-pcard__badge`, text "Sale", moved out of the photo by `build.py`), the name (Inter 700 14/20), the prices (struck grey MRP, then the price in crimson `#B6263D`), a "31% OFF" line (11 px caps) and the rating. Grid `.vm-product-grid`: 2 across below 768 px (1 px gap, edge to edge on phones), 4 across from 768 px (1 px gap; 4 px from 1024 px), row gap 24 px + 32 px under each card. The card carries `data-sk-h` (handle) and `data-sk-colour`. The Skims **wishlist heart is not copied** (no wishlist on Velomora) | `sk-cards.css` ("cards v3"), `sk-cards.js`, `build.py` step 1b |
| M13 | product page buy box | trust tags `ul.vm-buy__trust` ("Skin-safe adhesive" / "Skin-safe silicone" + "Reusable and washable") on every product except tape and shapewear | `sk-pdp.css` |
| M14 | product page buy box | `span[data-sk-assure]` lines inside `.vm-buy__ship` (secure payment, discreet packaging) | `sk-pdp.css` |
| M15 | product page sticky bar | **v1.1:** only the live "Add to cart" button remains (class `sk-sticky-add`, keeps `data-vm-sticky-add` so the live form submit still runs). **No Buy now** in the bar. `sk-enhance.js` adds an option chip `button.sk-sticky-opt` (shows the chosen options, e.g. "30A") that opens the quick shop sheet pre-filled with the buy box's choices, so size / colour can be chosen from the bar | `sk-pdp.css`, `sk-enhance.js`, `sk-cards.js` |
| M16 | product page gallery | extra slides cloned so a product can have more photos than the live gallery; counter pill `.sk-gcount`; stacked vertical photos on desktop | `sk-pdp.css`, `sk-pdp.js` |
| M17 | product page `why_women` | headline in two weights plus the roundel | `sk-pdp.css` |
| M18 | product page `video` | "Features of ..." heading in two tones, features numbered; centred video stage with entrance animation | `sk-pdp.css`, `sk-pdp.js` |
| M19 | product page `press` | all 11 press logos instead of the live strip's 5 | `sk-pdp.css` |
| M20 | product page `reviews` | "View all reviews" link to `/pages/reviews`; customer review photo thumbnails are **removed in the preview** (they belong to Judge.me) | `sk-pdp.css` |
| M21 | product page "Keep browsing" | real product cards instead of loading skeletons | `sk-cards.css` |
| M22 | product page section order | `PDP_ORDER` = main, attributes, why_women, features, popular, video, reviews, press, faq, retailers (the founder's saved order; do not reset) | `build.py` `apply_section_order` |
| M23 | cart drawer | bag count in the title, "Complete the look" recommendations, empty state, checkout enabled with items | `sk-cards.css`, `sk-cards.js` |
| M24 | `/pages/bra-size-calculator` | the measuring figure is a torso photo with two bands; `--vm-bust-y: 43%` and `--vm-underbust-y: 52%` are set on `.vm-bracalc__illustration` | `sk-tools.css` |
| M25 | blog | every article hero, card and "More from the blog" tile has a topic photo (stand-ins; the live blog has its own images) | `build.py` pool |
| M26 | burger menu (phones and tablets, below 1280 px) | **v1.1:** each `<details>` group in `#VmMobileMenu` gets its links and a photo tile (`a.sk-mega__tile`, the same photos as the desktop dropdown) inside a wrapper `div.sk-mnav__body`; the details gets class `sk-mnav`. The layout lives on the wrapper because a `<details>` ignores `display:grid` in older browsers. Rows are uppercase tracked (like the desktop menu), a scrim dims the page while open | `skims.css` ("burger menu v2"), `build.py` step 2b |
| M27 | product page (all 13) | **v1.2:** the four accordions of `.vm-accordion` (Product two-liner, Product description, Fabric & specs, How to use) become Skims-style **tabs** (a filled Oat band, active tab Pearl with a 3 px ink top bar): `sk-pdp.js` builds `div.sk-tabs > div.sk-tabs__list[role=tablist] > button.sk-tabs__tab[role=tab]` and moves each `.vm-accordion__body` out of its `<details>` as `.sk-tabs__panel[role=tabpanel]`; the `<details>` are hidden (`.vm-accordion.sk-tabs-on > details`). Titles and bodies are the live text; arrow keys move between tabs; the tab row scrolls sideways on phones. Without JS the original accordions still work | `sk-pdp.css` ("tabs"), `sk-pdp.js` |
| M28 | product page buy box | **v1.2:** title first: `div.vm-buy__badges` ("Sale") moves from above the title to the top-left of the first photo (`.vm-gallery__stage > .vm-buy__badges`, 9 px caps); buy box top padding 16 px | `sk-pdp.css`, `build.py` |

---

## 7. JavaScript

| file | does | production? |
|---|---|---|
| `sk-enhance.js` | footer accordions, hero loop controls, marketplace slider, review slider, story count-up, header top state, gallery progress bar, sticky-bar option chip (opens the option sheet) | yes (port) |
| `sk-pdp.js` | gallery counter + stacked-photo logic, sticky bar show / hide, "Features of" video entrance, **v1.2: builds the tabs from the accordions** (v1.1: the old Buy now handler is gone) | yes (port) |
| `sk-cards.js` | card slider (arrows, loop, mouse drag, progress line), colour dots, **quick shop sheet**, cart-drawer recommendations | yes, but see below |
| `skeleton.js` | localStorage cart, network stubs, quick reveal on scroll | **NO. Preview stand-in.** Replace with Shopify |
| `sk-layout.js` | design-time section editor | **NO.** |
| `velomora.js` | the live theme's JS, unchanged | live |

**What to replace when porting `sk-cards.js`**
- `window.skCards` (name, price, compare price, option lists with colour hex, photo URLs) is generated at build time from `products.json`. In Shopify build it from the product (a Liquid `<script type="application/json">` per card, or fetch `/products/<handle>.js` on open).
- Quick shop's "Add to bag" calls `window.skCartAdd(...)` (the localStorage cart). Replace with `POST /cart/add.js` using the variant id that matches the chosen options, then refresh the drawer from `/cart.js` and open it.
- `window.skOpenQuickShop(handle, pre)` (v1.1): `pre` is an optional `{option name: value}` map (the sticky bar passes the buy box's current choices). In Shopify read the same choices from the form and the variants from `/products/<handle>.js`.
- Drawer recommendations use a fixed family order list in the JS; Shopify's `/recommendations/products.json` can replace it.
- Colour dots swap card photos from a map (`COLOUR_SETS`); in Shopify use each variant's featured image.
- Card photo lists (`CARD_SETS`): in Shopify use the product's media (first = full-length model) or a metafield list.

---

## 8. Pages (232)

Counts: 1 home, 8 collections, 13 product pages, 5 tool pages, 5 info pages, 4 policies, cart, 11 blog list pages, 184 blog articles. Every URL, section list and photo count: `inventories/PAGE-INVENTORY.csv`.

Section order by template (live order unless the founder changed it):
- **Home:** hero, new_arrivals, signature, collections, band, steps, story, reviews, trust, retailers.
- **Product:** main, attributes, why_women, features, popular, video, reviews, press, faq, retailers.
- **Collections** (`all`, `breathable-breast-uplift`, `boob-tape`, `shapewear`, `medical-grade-nipple-cover`, `backless-stick-on-bras`, `new-arrival`, `velo-kit`): main (toolbar + grid), faq.
- **About:** hero, intro, stats, promises, press, today, talk, featured. **News:** intro, press, featured. **Certifications:** certificate, faq. **Contact:** main, form. **Reviews:** main, custom liquid grid.
- **Tool pages:** the tool section, then prose / table, steps (shapewear finder), FAQ.

Mobile specifics worth knowing: collection filter chips are one sticky 52px line (chips scroll sideways, sort box at right); the product gallery is a swipe slider with a tiny counter pill top-right; the header is burger left, logo centred, three 28px icons tight at the right.

---

## 9. Product cards, quick shop and cart drawer (the interactive parts)

- **Frame rule (v1.2):** card media is `aspect-ratio:9/13` (Skims' ratio); the card photos in `assets/img/card/` are still 4:5 files (800x1000) shown with `object-fit:cover`, so about 13 % of the width is cropped; real card photos should be delivered 9:13 (for example 800 x 1156) with the model well inside the frame. First photo = full-length standing model. A card only slides through photos that are also on that product's page (`CARD_SETS` rule).
- **Slider:** swipe on touch, arrows (thin chevrons, visible on hover on desktop, faint on touch), trackpad, mouse drag, thin progress line; the arrows loop.
- **Colour dots:** real buttons. Each card opens on the colour its first photo shows (`DEFAULT_COLOUR`); legging and boob tape swap to their Brown photo set; other colours are selectable and carried into quick shop.
- **Quick shop** (small bag square on the photo): shows every option of the product (colour swatches + chips), the button says what is missing ("Select size") then "Add to bag · price". Centred panel on desktop, bottom sheet on phones. Bridal kit has three option groups (names shortened from the live emoji labels).
- **Cart drawer:** items with a brand-style stepper and "Remove" link, discount field, subtotal, checkout; "Complete the look" (up to 3 pieces from families not in the bag) or, when empty, "Start with these" (4).

---

## 10. Photography and images (read before launch)

- **Everything photographic in the preview is AI-generated** (Gemini image model) except the real review photos (`rev-*`, `rv-*`), press / retailer / payment logos and icons. They are layout stand-ins and trend-setting briefs, not approved marketing photography. See `06-IMAGE-PROVENANCE.md` for the list, the 11+ model roster and the product references used.
- The founder's standing brand rule (original photo brief, `09-PHOTO-BRIEF.md`): *real products only, never AI-generated products.* Several AI photos show reconstructed products (stills, flat-lays, ghost-mannequin bodysuits, macros). **Do not publish them as product photography.** Plan: replace with a real shoot using the brief; each image slot keeps its ratio so swapping is a file replacement.
- Customer-review photos, UGC and testimonials must stay real. None were invented. The preview removes the review-photo thumbnails on product pages for this reason.
- If AI images are ever used in ads, follow the platforms' AI-disclosure rules and the ASCI guidelines. No skin-lightening or fairness claims anywhere.
- Sizes: product page 1400x1750 (4:5); cards 800x1000; blog / pool 1400x1750; hero and band photos at their own ratios (see `IMAGE-INVENTORY.csv`). Keep the ratios.
- How to swap: replace the file with the same name and ratio; product galleries are listed per product in `inventories/PRODUCT-DATA.md`; alt texts are in the same list.

---

## 11. Data

`build-scripts/products.json` (13 products): handle, title, options, variants with price and compare price. Two handles differ from `products.json` in older notes: the strapless bra and butterfly bra pages are `/products/strapless-adhesive-bra` and `/products/butterfly-lace-up-stick-on-bra`. The "shorts" page handle is `women-body-shaper-camisole` (the product is thigh-shaper shorts, not a camisole). The gym kit handle is `shapewear-kit-bundle`.

---

## 12. Keep exactly as on the live site (we could not extract these)

1. The **ISO 9001:2015 certificate image** on `/pages/certifications` (the preview shows an empty placeholder). Use the live site's current image as it is.
2. **Customer reviews and review photos** (Judge.me) and the review photo grid on `/pages/reviews`.
3. **Videos**: product reels, "Features of" videos, the hero loop. The preview shows photo posters.
4. **Checkout / "Buy now"** (Shiprocket), the live cart behaviour, discount codes, COD rules.
5. **Calculator logic** (bra size, body shape, converter, shapewear size finder, what to wear under). Only the design is new; the live scripts do the maths. The preview's forms do not compute.
6. **Search suggestions**, newsletter, contact-form submission, WhatsApp widget behaviour.
7. All legal text and policies.

---

## 13. QA

See `08-QA-AND-TESTING.md`. Short version: product-page sweep (13 products x 3 widths), card tests (slider, colour dot, quick shop, drawer), a crawl of all 232 pages at 1440 and 390 (JS errors, overflow, broken images), a swatch-clipping check, and a manual device list.

---

## 14. Claims to verify and open items

Full list: `07-CLAIMS-AND-OPEN-ITEMS.md`. The ones that can embarrass the brand if missed:
- Double-sided tape: live text says "ultra-transparent PET film", live photos show coloured fabric tape with a white liner. Previews follow the photos.
- All-in-One Sculpt Bodysuit: live copy says it works under backless dresses / deep-back saree blouses; the garment has a band across the back, so it would show. Preview imagery never shows it under backless wear.
- Shorts live photos carry claims ("4 steel bones", "anti-chafing", "targeted tummy control") that the product text does not make; none were repeated.
- "Loved by 12,000+ Ladies worldwide" (legging page) is unverified; not repeated.
- Grip-lining macro (sculpt bodysuit) is an illustration; the real lining may look different.
- Full-length photos of models *wearing* the nipple covers, and a three-women sizes photo (7.7 / 10 / 13 cm), do not exist (needs a real shoot).

---

## 15. Suggested rollout

1. Create a duplicate theme. Add fonts and the four CSS files (section 5) but do not add `class="sk"` yet.
2. Add `class="sk"` to `<body>` in a **preview theme**; check home, one collection, two product pages, cart, a calculator and the contact page on phone and desktop.
3. Implement the markup changes M1-M28 section by section (M12, M13 and M16 first: they carry the most value).
4. Port the four JS files; replace `skeleton.js` behaviour with Shopify cart calls; wire quick shop to real variants.
5. Swap in real photography as it arrives (slot list: `IMAGE-INVENTORY.csv`).
6. Run the QA list, then go live behind the `sk` class so it can be switched off quickly.

---

## 16. Who to ask

The founder owns all decisions (colour, copy, which photos stay). Anything marked "Keep as live" is not negotiable without the founder.


---

<!-- ===== docs/02-BRAND-GUIDELINES.md ===== -->

# Velomora brand guidelines

Version 1.0, 2 Dec 2026. This is the single reference for everything that carries the Velomora name: the website, social media, ads, marketplace listings, packaging copy, videos. Anyone (a developer, a designer, an agent, an editor) should be able to make on-brand work from this page alone.

How to read it: **"Rule"** = follow it. **"Suggested"** = our recommendation, the founder can change it. **"Source"** tells you where it comes from (the live site's own words, the founder's feedback, or the redesign).

---

## 1. Who Velomora is

Velomora is an Indian brand of **invisible bodywear for Indian women**, based in Noida: nipple covers, stick-on and backless bras, boob tape, shapewear, and kits for occasions (gym, wedding). Source: live site copy.

- **Idea:** the underwear you cannot see, made for Indian bodies, shades, outfits and weather.
- **Lines the site already uses (use them as they are):** "Held by nothing. Owned by you." / "Everything invisible." / "Built for skin, not just outfits." / "Dress with purpose, walk with confidence." / "Innerwear for Indian women that actually fits." / "Your secret's safe with us."
- **Four promises (live site):** Skin-safe. Climate-tested. Tones that match (shades for Indian skin). Honestly priced.
- **Who she is:** a woman in India dressing for a function, a workday or a workout, who wants her outfit to sit right without anything showing. Sarees, lehengas, backless cholis, kurtis, gowns, gym wear.
- **Company facts that appear on the site (keep identical everywhere):** ISO 9001:2015 certified (Velomora Ventures; certificate shown on the certifications page). Shop No. 41, Sector 76, Noida, Gautam Buddha Nagar, UP 201301. WhatsApp +91 84483 92996 (chat only, no calls). hi@velomora.com. Payment: UPI, cards, partial COD; extra 5% off on online payment with code PREPAID5.

---

## 2. Voice and tone

**Rule: calm, plain, specific, warm.** Never loud, never shaming.

- Talk about **occasions and outfits**, not about "flaws". ("Backless choli? Use the lift tape." not "Hide your problem areas.")
- **Short sentences.** One idea each. Indian context (mehendi, sangeet, saree pallu, Indian summers) rather than generic Western references.
- **Be honest about limits**, it is what makes the brand trustworthy: "it shapes and smooths, it is not a bra"; "a shaper a size too small does not shape more, it leaves a ridge."
- **Light humour is allowed**, always gentle: "Nothing here yet. Your secret's safe with us."
- English first; Hinglish is welcome in social captions and WhatsApp replies, kept simple and respectful. Avoid slang that ages quickly.
- **Never:** skin-lightening or "fair" claims, before-and-after of skin, medical claims, "waterproof" claims where the product is only sweat-resistant, body shaming, sexualised language, fake urgency, fake customer quotes or photos.
- Format habits: sentence case in body text, UPPERCASE only for headlines, labels and buttons (done by the typeface style, not typed in capitals). No exclamation-mark runs. Emoji: none on the website; on social, at most one, only if it adds meaning.

---

## 3. Logo

- **The wordmark** is the supplied file `theme-files/svg/velomora-wordmark.svg` (custom lettering; `velomora-logo-footer.svg` is the same artwork for the big footer). **Never retype it in a font, never redraw it, never stretch it.**
- **Its colours are part of the artwork:** a deep plum-brown gradient from `#4D3132` (dark) to `#836969` (lighter). Use the file as it is on Pearl, Oat, Stone and Greige backgrounds; do not recolour it to pink, ink or any other colour. (The "no gradients" rule in section 4.3 is about backgrounds, buttons and graphics, not about this logo artwork.)
- **On dark or photo backgrounds** use the all-white version: on the site this is done with the CSS filter `brightness(0) invert(1)` (the header does it automatically while the page is at the top over the hero photo). In design tools use a flat white copy.
- Never on a busy part of a photo, never outlined, never with a shadow, never on pink or peach.
- **The seal:** the round "VM" ring (footer) is a small secondary mark. Use it as a stamp, not as the main logo.
- **Suggested clear space:** the height of the letter "V" on all sides. **Suggested minimum width:** 90 px on screen, 25 mm in print.
- Header sizes in the site: 30 px high on desktop, 24 px on tablets and phones, down to 15 px on 310 px-wide phones.

---

## 4. Colour

### 4.1 The palette (website, social, ads)

| role | name | hex | use |
|---|---|---|---|
| page | **Pearl / ivory** | `#FAF8F4` | page background, cards, text on dark |
| band | **Oat** | `#F3EFE7` | alternate sections, quiet panels |
| panel | **Stone** | `#E6DFD2` | panels, image placeholders, input areas |
| tone | **Sand / Malai** | `#E8DFCF` | soft section tint |
| photo | **Greige** | `#D8D0C8` | the studio backdrop colour; tonal sections and social backgrounds |
| text | **Ink** | `#2A2722` | text, primary buttons, hairlines on dark |
| text 2 | Ink-3 | `#625C52` | secondary text |
| text 3 | Mute | `#8A8378` | tertiary text, captions (large sizes only) |
| line | Line | `#E6E0D6` | hairlines, borders |
| accent | **Walnut** | `#7B5E48` | small eyebrow labels, tiny accents |
| accent | **Wine** | `#6A1228` | feature sections when the garment in the photo is wine; step markers |
| dark | **Soft black** | `#2A2829` | feature sections when the garment in the photo is black |
| price | Sale red | `#B3261E` | discount text only ("34% off") |
| logo | Logo plum (gradient stops) | `#4D3132` to `#836969` | **the wordmark artwork only**; never for backgrounds, text or buttons |

### 4.2 Product shade dots (these are product colours, always allowed)

Black `#1F1D1B` · Brown `#7A5240` · Caramel `#B07C55` · Beige `#DCC6AB` · Nude `#E3C4A8`. (On the site, Brown and Caramel dots look warm on purpose; they show the product.)

### 4.3 Rules

1. **No pink, peach, blush, rosewood, "malai-peach" backgrounds or accents.** (The live site had them; the founder rejected them on 1 Dec 2026.) No cold grey / pure black-and-white "movie" look either: keep everything warm.
2. **Colour follows the photo.** A section takes the colour of the garment in its photo (wine garment, wine section; black garment, soft-black section; beige garment, greige section). Buttons, bars, tags and the header stay neutral. Colour is an editorial decision, never decoration. When you copy a colour from a photo, sample its real hex so the seam disappears.
3. **One accent per screen or post.** Roughly 60% Pearl/Oat, 30% photograph, 10% accent.
4. **No gradients.** Flat colour only (also on posts, banners, scrims). **No heavy shadows.**
5. **Do not stack coloured blocks back to back.** Alternate: a coloured inset card, then a plain Pearl section, then another card; keep one fixed gap between them.
6. Square corners (0 to 2 px radius). Hairline borders (1 px `#E6E0D6`).

### 4.4 Contrast (WCAG), calculated

| pair | ratio | verdict |
|---|---|---|
| Ink on Pearl | 14.0:1 | body and headlines |
| Ink on Oat | 13.0:1 | fine |
| Ink on Greige | 9.8:1 | fine |
| Ink-3 on Pearl | 6.2:1 | secondary text |
| Walnut on Pearl | 5.6:1 | small labels OK |
| Wine on Pearl / Pearl on Wine | 11.4:1 | fine |
| White on Ink (buttons) | 14.9:1 | fine |
| Pearl on Soft black | 13.8:1 | fine |
| Sale red on Pearl | 6.2:1 | fine |
| Mute on Pearl | 3.5:1 | **large or non-essential text only** |
| White on disabled button `#CFC6BA` | 1.7:1 | disabled state only |

### 4.5 Marketplace listing images (separate, confirm before reuse)

For **Myntra listing and A+ kit images** the founder locked a different, louder system on 21 Nov 2026 (the other marketplaces are expected to follow it; confirm per portal): coloured background blocks in blush `#F9D9CC`, coral `#EE8A74`, cocoa `#3E2620`, cream `#FFF4EC`; a bold **Manrope** headline; product circles with a white ring; cocoa pill labels; icon spec rows (teal, wine, yellow and lilac were tried and rejected). Rules recorded with it: no repeated words on one image, specs of **both** products on every kit image, no shadow cards, no arch frames, no layered type overlap, no "waterproof", and keep the **bottom-left of the first image clear** (Myntra's rating chip covers it).

This predates the "no pink / peach / blush" decision for the website and conflicts with it. **Open question for the founder:** should marketplace images move to the new palette and fonts too? Until he answers, marketplace images keep their locked system, and the website, social media and ads use sections 4.1 to 5. Always check each portal's own image and video rules before sending (Myntra catalogue video: 960x1280, 30 to 45 s, up to 20 MB, file named `<styleID>.mp4`; A+ images: two per style, banner + long merged, JPG, folder = style ID).

---

## 5. Typography

All fonts are open-source (SIL Open Font License, Google Fonts): free for commercial use, self-hosted on the site (`theme-files/fonts/`).

| role | font | weights | style |
|---|---|---|---|
| Headlines (H1 to H3), big numbers, size results | **Barlow Condensed** | 600 / 700 / 800 | UPPERCASE, line-height 0.98, letter-spacing +0.02em |
| Body, UI, buttons, labels, prices | **Inter** | 400 / 500 / 600 / 700 | sentence case; labels uppercase |
| Wordmark | the supplied logo file | | never typeset |

Specs from the site:
- Body: Inter 400, 14 px / 1.6.
- Eyebrow labels: Inter 600, 11 px, letter-spacing 0.16em, uppercase, Walnut.
- Buttons: Inter 600, 12 px, letter-spacing 0.1em, uppercase; height 48 px; square.
- Product name on cards: Inter 700, 12.5 px, uppercase, tracking 0.03em. Price: Inter 500, 13 px.
- Section titles: Barlow Condensed 800, `clamp(28px, 3.4vw, 44px)`. Page titles up to `clamp(36px, 5vw, 64px)`. On phones 30 px.
- Big result numbers (bra size "34D"): Barlow Condensed 700, 54 to 92 px.

**Legacy:** the live theme also ships Hanken Grotesk and Instrument Serif. The new look does not use them. **Open question for the founder:** keep Instrument Serif for editorial italics (about page, quotes) or drop it.

**Hindi / Devanagari:** Barlow Condensed and Inter have no Devanagari glyphs. Suggested: Noto Sans Devanagari (Google Fonts, OFL), weight 400 for body and 700 for headlines.

**Rupee sign (₹):** tested on 2 Dec 2026: the self-hosted `latin` files of Inter and Barlow Condensed in this package (`theme-files/fonts/`) **do not contain the ₹ glyph**, so a browser draws it from a fallback font and it can look different on each device. For the website, add the `latin-ext` files of the same families (Google Fonts; `unicode-range` U+20A0-20C0 includes ₹) and check the glyph exists in the headline weights. In images, video and anything drawn from these font files, write prices as **"Rs 899"** (the Velomora team has used "Rs" in video since 26 Nov because the older brand fonts also lacked ₹). In Canva, Slides or Figma the full Inter has ₹.

**Substitutes** when you cannot use the real fonts (Canva, Slides, email): Barlow Condensed and Inter are both in Canva and Google Slides. Fallbacks: Arial Narrow for headlines, Segoe UI / system-ui for body.

---

## 6. Layout and interface

- **Square, flat, quiet:** 0 to 2 px radius, 1 px hairlines, no cards with shadows, no pills. Photography runs edge to edge.
- **Spacing:** page padding 24 px (16 px on phones), max content width 1440 px, gap between sections 88 px (64 px on phones). Mobile and tablet are first-class: every page was checked at 390, 768, 1024, 1440.
- **Buttons:** primary = Ink fill, white text; secondary = outlined; tertiary = underlined text. Uppercase tracked 12 px.
- **Icons:** thin line icons (about 1.5 to 1.75 px stroke), Ink or Wine.
- **Product card (v1.2, copied from skims.com):** photo 9:13 first, with a small floating quick-add circle at the bottom right; under it the colour dots (24 px, no name), a small tag line ("Sale"), the name in Inter 700 14 px, the struck MRP then the price in crimson, a small "% OFF" line, the rating. 4 across from 768 px with 1 to 4 px gaps, 2 across on phones edge to edge. Nothing sits on the photo except the quick-add circle, the progress line and the thin arrows.
- **Phones:** the product-page bar at the bottom has one action only, **Add to cart**, plus a chip that shows (and lets you change) size / colour; no second Buy now button. The burger menu looks like the desktop menu: uppercase tracked Inter 13 px rows with hairlines, links left, 4:5 photo tile right, a quiet scrim behind. The product page puts the **title first**; the Sale tag sits on the first photo; the four info accordions are tabs.
- **Motion:** quiet. Fades and slides under 0.4 s, no bounce, respect `prefers-reduced-motion`.

---

## 7. Photography direction

This is the look the whole redesign was built on (the "Skims-style luxury" direction the founder chose).

**Studio**
- Seamless **tonal warm-greige paper** (`#D8D0C8`), floor and wall merge, no horizon line. For stills a very light warm grey.
- One large soft key light from camera-left that sculpts the body with graduated shading, soft fill, only a faint soft shadow. 85 mm look, very sharp, natural film grade, fine grain. Low saturation, warm neutral.
- Shoot **4:5 portrait** with room around the subject so the frame also crops to 1:1, 2:3 and 9:16.

**Models and poses**
- Editorial, statuesque, confident. **Serious, direct, composed expression, not the smiling catalogue look.** Dynamic poses: S-curve, crossed legs, a hand at the neck or waist, mid-stride, a lunge.
- **Full-length first.** Then back, side, close-up, detail, the garment in a real outfit, a still of the product.
- **Variety is brand strength:** a different model for each product family, several skin tones (fair-wheatish, wheatish-dusky, deep), body sizes from slim to curvy (up to 3XL), bust sizes B/C and D+. The bridal story has its own bride.
- Hair clear of the product (low bun, ponytail, bob, pixie) so garment edges are visible.

**What to show**
- The product **worn**, edges lying flat and flush against the skin, nothing visibly peeling.
- Nipples never visible. Nothing explicit, nothing suggestive: modest, calm, non-sexual.
- Product held toward the camera only where it is unavoidable (kit heroes, because worn covers cannot be shown). Elsewhere product is worn or shown as a still.
- Stills: top-down flat-lays or ghost-mannequin on very light greige, macro of textures and edges.
- Occasions: gown, saree, lehenga with a backless choli, strapless dress, fitted skirt, gym, winter coat.

**Don't:** pink/peach/blush; flowers or props; gradients; stacked coloured backgrounds; fake "customer" photos; before-and-after of skin; cold black-and-white; heavy retouching that erases skin texture.

**Real photography:** the shoot brief (`docs/09-PHOTO-BRIEF.md`) lists every slot. The AI photos in the preview are stand-ins only (see `06-IMAGE-PROVENANCE.md`). Founder rule: real products only, never AI-generated products, in anything customers see.

---

## 8. If you generate images with AI (concepts only)

Rules learned the hard way on the 13 product galleries (for AI-assisted concepts and stand-ins, not for final product photography):
1. Describe the product exactly from a clean product photo reference, and say what it is NOT ("not padded cups, not a swimsuit, not a brief").
2. Adhesive patches are **ultra-thin and flat**, edges completely flush, no lifted or curling edges, two separate pads with bare skin between them.
3. Stick-on bras **cover only the breast**: always add "bare ribcage and back behind it, no band" so the garment never wraps to the back. The sculpt bodysuit has a back band (it is **not** backless): never show it under backless clothes.
4. One distinct model per product family; lock the face with the first approved image as a reference.
5. No text, logos or watermarks inside the picture (callouts are added afterwards in HTML).
6. Show the *result* when the product is hidden (necklines that stay flat, a smooth dress line), a *proof* image (a lifted edge showing the tab) and a *still* of the real product.
7. Hands: exactly five fingers; check anatomy and feet every time.
8. The image model's safety filter blocks bare-chest photos of nipple covers worn on a model. **Do not try to bypass the filter.** Use a real shoot for those images.
9. Always check the actual file before accepting (zoom on edges and hands). Reject images where fabric shows underlying shapes: use heavy matte crepe for dresses that must show nothing underneath.

---

## 9. Social media

### 9.1 Formats and safe zones

| format | size | notes |
|---|---|---|
| Feed post, carousel | **1080 x 1350 (4:5)** | the default; cover = a full-length model |
| Reel / Story | **1080 x 1920 (9:16)** | keep the top 250 px and bottom 340 px free of text and logo (app UI covers them); the main subject in the middle 1080 x 1250 |
| Reel cover | 1080 x 1920, but the 4:5 centre crop (1080 x 1350) must read on its own on the profile grid | |
| Highlight cover | 1080 x 1920, icon centred | Ink icon on Pearl, or Pearl icon on Soft black |
| Profile picture | the wordmark (or its "V" crop) centred on Pearl | readable at 110 px |
| Link / YouTube thumbnail | 1280 x 720 | headline in Barlow Condensed, max 4 words |

Margins: keep text at least **6% (64 px) from every edge**.

### 9.2 Background system (the question: "what background and colours?")

Pick the background from the **garment in the photo** (colour follows the photo), always flat, never a gradient:

| garment / topic | background | text | accent |
|---|---|---|---|
| beige, nude, skin-tone products | Greige `#D8D0C8` | Ink | none |
| ivory, white outfits | Oat `#F3EFE7` or Pearl `#FAF8F4` | Ink | Walnut for the tiny label |
| black garment | Soft black `#2A2829` | Pearl | none |
| wine / maroon lehenga, bridal | Wine `#6A1228` | Pearl | none |
| brown / caramel shades, deeper skin tones | Stone `#E6DFD2` | Ink | Walnut |
| education and size charts | Pearl `#FAF8F4` | Ink | Wine for the key number |

- **Maximum two colours plus the photo** in any post. Text is Ink on light, Pearl on dark.
- **Never** pink, peach, blush, glitter, stickers, gradients, drop shadows, or neon.
- Keep the same backdrop colour across a whole carousel so the swipe feels like one object.

### 9.3 Type on posts

- Headline: **Barlow Condensed 800, uppercase**, 2 to 6 words, 80 to 140 px on a 1080 canvas, tracking +0.02em, line-height 0.98.
- Support line: **Inter 500**, 28 to 34 px, sentence case, max 2 lines.
- Tiny label: Inter 600, 22 px, tracking 0.16em, uppercase (like the site's eyebrow).
- One idea per slide, left aligned or centred, not both in the same post.
- Logo: small wordmark at the bottom centre (about 160 px wide), in its own plum colours on light backgrounds or flat white on dark or photo, only on the last slide or the cover, not on every slide.

### 9.4 Post templates

1. **Hero look:** full-length model photo, headline lower third in the type above, wordmark small bottom centre. No box behind the text; if contrast is weak, place the text on a flat tonal strip of the same backdrop colour (not a gradient).
2. **Which piece for which outfit** (the best-performing education idea for this brand): carousel. Cover: "Backless choli?" Slide 2 to 5: one outfit per slide with the piece that goes under it (lift tape, adhesive bra, covers, shaper). Last slide: the size calculators and shop link.
3. **Size and fit:** a clean Pearl card with the key number in Wine (for example "S-M: waist 26 to 32 in"), the photo of the shaper beside it.
4. **Proof, not promise:** the "tab holds the neckline" macro, the "bends and stays" photo, a stretch test: show the result.
5. **Wedding season:** Bridal Confidence Kit story in one carousel (mehendi, sangeet, wedding, reception): one slide per function, matching the site's "Which piece, for which function" card.
6. **Care and reuse:** washing the covers under water, drying face-up; short, calm, no jargon.
7. **Customer words:** only real reviews, copied exactly, with permission; the photo must be the customer's own. Never write a testimonial yourself.

### 9.5 Captions

- Line 1 is the hook and must work before the "...more": the outfit or the problem, in plain words.
- 2 to 4 short lines, then one clear action (shop link in bio, WhatsApp, size calculator).
- 3 to 5 hashtags, specific not spammy (for example #invisiblebodywear #sareeblouse #weddingseason #shapewearindia #backlesscholi).
- Always say the shade or size when it matters ("Nude, 10 cm for a B-C cup").
- Do not claim: skin-lightening, "medical" results, "waterproof", "100% invisible under everything", fake scarcity.
- If a photo is AI-generated, label it as per the platform's rules (Instagram "AI info" label ON). Never present AI images as real customers.

### 9.6 Rhythm and consistency

- Grid: alternate full-length photo, still or education card, full-length photo. Do not put two coloured-background posts side by side unless they are the same garment story.
- Re-use the same few backdrop colours; the feed should look like one studio.
- Stories: one question or one outfit per frame; polls only about outfits (never about bodies).

---

## 10. Packaging and print (suggested)

- Plain box, no product names on the outside (the site promises "Discreet packaging: plain box, no product names").
- Print: Pearl or Oat stock, Ink print, the wordmark in its own plum colours, one small Wine detail at most. No gradients, no foil in pink or rose-gold.

---

## 11. Quick checklist before anything goes out

- [ ] Palette from Section 4 only; no pink/peach/blush; no gradient
- [ ] Barlow Condensed headline + Inter text; wordmark is the real file
- [ ] Photo is full-length or clearly composed; calm, direct expression; nothing explicit
- [ ] Product edges flat and flush; no band shown for stick-on products; bodysuit not shown under backless
- [ ] Claims are the live site's own words; nothing about skin colour; no "waterproof"
- [ ] Customer content is real; AI images labelled
- [ ] 4:5 or 9:16 safe zones respected; 64 px margins


---

<!-- ===== docs/05-COMPONENT-MAP.md ===== -->

# Component map

Status 2 Dec 2026 (package v1.2). For each part of the design: where it is, which markup it needs, which CSS block and JS function make it work, and what to do when porting to Shopify. Read with `01-HANDOFF-FOR-DEVELOPER.md` (markup change list M1 to M25 and CSS order) and `inventories/SK-CLASS-INDEX.md` (every new `sk-*` class with the files that use it, and the number of pages that carry it).

Conventions: **CSS block** = the comment heading you can search for in the file. `vm-*` = live theme class (unchanged). `sk-*` = new. Everything is gated by `body.sk`.

Script load order on every page (preview): `velomora.js` (live), `skeleton.js` (preview only), `sk-enhance.js`, `sk-cards.js`, `sk-pdp.js` (product pages). In `sk-cards.js` the function `window.skQuickAdd` replaces the older one in `sk-enhance.js`, so the `sk-quick*` code and CSS (the first quick-add panel) is **dead code**; do not port it.

---

## A. Global

| component | markup (root) | CSS block (file) | JS | behaviour and states | port note |
|---|---|---|---|---|---|
| Tokens, base type, buttons | `:root` variables; `.vm-btn` | "base", "buttons: square, small, tracked" (`skims.css`); tokens in `inventories/CSS-TOKENS.md` | none | Barlow Condensed headlines, Inter text; square buttons 48 px, 12 px tracked caps; primary = Ink fill, secondary = outline, ghost = underlined | `--blush`, `--rosewood`, `--malai`, `--mauve` hold warm neutrals; do not "fix" them to pink |
| Announcement bar | `.vm-announcement` (live) | "announcement + header" | none | offer text only; the countdown is removed (M2) | delete the timer markup or hide it |
| Header | `.vm-header`, `.vm-header__actions`, `.vm-header__burger`, `.vm-header__cart`, `.vm-iconbtn--md` | "announcement + header"; "Header v2" (nav centred, bigger logo, transparent over the hero until scroll); "Mobile header v3"; narrow-phone steps in "Responsive v2" | `sk-enhance.js` adds `sk-top` to `<body>` while the page is at the top (hero state) | desktop 30 px logo; at 1280 px and below a burger; actions 28 px wide, 4 px gap on phones, 26 px / 3 px under 360 px; logo shrinks to 15 px at 310 px | most visible regression risk: test at 310, 360, 390 |
| Mega menu tiles | `a.sk-mega__tile > img.sk-mega__img` inside the six dropdowns | "Header dropdown photos, footer v3" | none | photo tile (4:5, `mega-*.jpg`) beside the links | needs a metaobject or section settings for six images |
| Burger menu (below 1280 px) | `#VmMobileMenu.vm-header__mobile` > `a` rows and `details.sk-mnav` > `summary` + `div.sk-mnav__body` (links + `a.sk-mega__tile`) | "burger menu v2 (phones and tablets)" (`skims.css`, end of file) | the live `data-vm-burger` toggle in `velomora.js` (adds `.is-open`) | uppercase tracked 13 px rows, 56 px high, hairlines; opened group = links left, 4:5 photo tile right (132 px, 190 px from 600 px width) with an uppercase caption; full-height scrolling panel; a scrim dims the page (`body:has(.is-open)::after`) | the wrapper div exists because `<details>` ignores `display:grid` in older browsers |
| Footer | `.sk-ftr-acc` (details), giant wordmark (`velomora-logo-footer.svg`), `.sk-note` | "footer: white, short"; "Header dropdown photos, footer v3" | `sk-enhance.js` (accordion open on wide screens) | accordions on phones, open and inert on wide screens; WhatsApp tile steps aside near the footer | the wordmark file stays in its own plum gradient (`#4D3132` to `#836969`); CSS must not recolour it (the header turns it white only over the hero photo) |
| WhatsApp tile | live widget | "WhatsApp tile: soft black with a cream glyph" | none | soft black tile, cream glyph, thin cream ring on dark bands, wine on hover | CSS only |
| Scroll reveal | `[data-sk-reveal]` | "misc" | `skeleton.js` (preview) | quiet fade-up, off for reduced motion | optional; if you port, put it in `sk-enhance.js` |

## B. Home

| component | markup | CSS block | JS | behaviour | port note |
|---|---|---|---|---|---|
| Hero | `.vm-hero.sk-hero-real`, `video.sk-hero-video`, `.sk-hero-pause`, `.sk-hero-vid` | "hero: full-bleed photo..."; "Hero v2: fills the first screen so the whole model fits"; "Mobile header v3 + hero dock" | `sk-enhance.js` (loop controls) | photo fills the first screen with headroom above her head; copy bottom-left; two buttons + four category links form one block ("dock") with hover / tap animation; optional 8 to 10 s muted loop with pause button, poster when no file | the video file does not exist yet |
| Collection tiles | `.vm-collections` tiles, each with a second `img.sk-outfit` | "collection tiles: photo, label underneath" | none | outfit photo by default, product photo on hover (desktop) / slow crossfade (phone) | 4 tiles x 2 images |
| Signature ("Built for skin") | `.sk-outline` spans in the title | "Built for skin v2: wine canvas, photo and panel in one tone" | none | wine canvas because the garment in the photo is wine-adjacent; **re-pick colour when the real photo arrives** | the one place wine is used on the home page |
| Steps ("How to wear it right") | `.sk-step-media` + `.sk-step-real` in each `.vm-steps__card` | "How to wear it right: photographed steps" | none | white canvas, numerals on the photos, hairline 01 > 03 | 3 photos |
| Band | `.vm-band` | "band: full-bleed split" | none | full-bleed split photo / text | 1 photo |
| Reviews slider | `[data-sk-rev]`, `.sk-rev__track`, `.sk-rev__card`, `.sk-rev__arrows`, `.sk-rev__bar` | "Reviews: real photo reviews in a slider (home)" | `sk-enhance.js` (arrows, progress bar, drag, gentle autoplay) | 9 real photo reviews (`rev-*.jpg`), "View all reviews" to `/pages/reviews` | **feed from Judge.me, not from the static list** |
| Story ("Made with love") | `.sk-story-real`, `.sk-story__q`, `.sk-story__c`, `.sk-outline` | "Made with love: a bold statement on soft black" | `sk-enhance.js` (count-up once) | soft black closing dark moment before the pale footer | numbers are the live numbers |
| Marketplace band | `.vm-logostrip--band.sk-mkt-real`, `.sk-mkt-media`, `.sk-mkt-win`, `.sk-mkt-wintrack` | "marketplace band v3 / v4" | `sk-enhance.js` | photo-led band; logos slide endlessly through one fixed cream window; a logo shows its real brand colour inside the window | also on product pages (compact, no photo) |
| Trust strip | `.vm-trust` | "trust strip: one hairline row" | none | one hairline row | live content |

## C. Collection and product cards

| component | markup | CSS block | JS | behaviour | port note |
|---|---|---|---|---|---|
| Product card | `.vm-pcard` with `.vm-pcard__media[data-sk-cs]`, `data-sk-h` (handle), `data-sk-colour`; tag `span.vm-pcard__badge` (a direct child of the card since v1.2) | "product card, Skims anatomy" (`skims.css`); "frame" and **"cards v3: Skims geometry"** (`sk-cards.css`) | `sk-cards.js` | v1.2: photo 9:13, floating quick-add pill, dots 24 px, tag / name / prices / "% OFF" lines, 16 px text inset; full numbers in `01` M12 | a Liquid snippet; data attributes are how the JS finds the card |
| Card slider | `div.sk-cs__track > a.sk-cs__slide > img`, `button.sk-cs__btn` (`.sk-cs__prev` / `.sk-cs__next`) | "minimal arrows" | `sk-cards.js`: `go()`, `setSet()`, drag handlers | swipe, thin arrows (hover on desktop, faint on touch), trackpad, mouse drag, thin progress line, arrows loop; drag suppresses the click | first photo = full-length model |
| Colour dots | `button.sk-sw` inside `.sk-swatches` with `.sk-sw__name` | "colour dots" | `sk-cards.js`: `setColour()` | a real button per colour; swaps the photo set when the product has one; carried into quick shop; default = the colour the first photo shows (`DEFAULT_COLOUR`) | variant featured images in Shopify |
| Quick shop | built at run time: `.sk-qs`, `.sk-qs__overlay`, `.sk-qs__panel`, `.sk-qs__head`, `.sk-qs__media`, `.sk-qs__opts`, `.sk-qs__chips`, `.sk-qs__chip`, `.sk-qs__chip--c`, `.sk-qs__foot`, `.sk-qs__add`, `.sk-qs__more` | "quick shop (centred on wide screens, a bottom sheet on phones)" | `sk-cards.js`: `openSheet()`, `closeSheet()`, `window.skOpenQuickShop(handle)`, `window.skQuickAdd(form)` | shows **every** option (colour swatches with hex + chips); button reads "Select size" / what is missing, then "Add to bag · price"; centred panel desktop, bottom sheet phone; Escape and backdrop close; body gets `sk-qs-open` | replace `skCartAdd` with `POST /cart/add.js` using the variant id that matches the chosen options |
| Mobile shop toolbar | `.vm-shop__toolbar`, `.vm-shop__chips`, `.vm-shop__sort`, `.vm-shop__head`, `.vm-shop__count` | "mobile shop toolbar: one slim sticky line" (`sk-cards.css`) | none | at 749 px and below one 52 px sticky line: chips scroll sideways (fade at the right edge), sort box 106 px at the right; header text shortened to two lines | the theme's own `flex-direction:column` is overridden |
| Collection page | `.vm-shop` | "collection page" | none | centred title, sticky filter / sort bar, 4-up grid | live filters stay |

## D. Product page

| component | markup | CSS block | JS | behaviour | port note |
|---|---|---|---|---|---|
| Gallery | `.vm-gallery__stage`, `.vm-gallery__slide`, `.sk-gcount`, `.sk-progress` | "desktop gallery: the photos are stacked and you scroll DOWN through them"; "layout: draggable photo slider on the left, a sticky buy box on the right" (`sk-pdp.css`) | `sk-pdp.js`: counter, stacked-photo logic, extra slides cloned when a product has more photos than the live gallery; `sk-enhance.js`: progress bar + hover zoom | desktop: stacked photos you scroll through, counter pill follows; phone / tablet: swipe slider with a small counter; click opens the enlarged view | photos listed per product in `PRODUCT-DATA.md` |
| Tabs (product page) | `.vm-accordion.sk-tabs-on` > `div.sk-tabs` > `.sk-tabs__list` (`button.sk-tabs__tab`) + `.sk-tabs__panel` | "tabs (Skims)" (`sk-pdp.css`) | `sk-pdp.js` (section 2b) | the four accordions become tabs in a filled Oat band (hairlines, dividers); active tab = Pearl, bold, 3 px ink bar on top; arrow keys; scrolls sideways on phones; without JS the accordions remain | the bodies are the live `.vm-accordion__body` nodes, moved, not copied |
| Buy box | `.vm-buy`, `.vm-option__swatches`, `.vm-buy__trust`, `.vm-buy__ship [data-sk-assure]` | "buy box" | `sk-pdp.js` | pinned beside the gallery on desktop, scrolls inside itself (`overflow-y:auto`), 8 px inner room so swatch rings are not clipped; trust tags ("Skin-safe adhesive" or "Skin-safe silicone" + "Reusable and washable") on all products except tape and shapewear; secure-payment and discreet-packaging lines | keep the 8 px room; clipping was a real bug |
| Sticky bar | `.vm-sticky-atc` > `.vm-sticky-atc__row` with `img`, name, compare, price, **`button.sk-sticky-opt`** (option chip) and **`button.sk-sticky-add`** (the live `[data-vm-sticky-add]` "Add to cart" button); state class `sk-in`, `body.sk-sticky-on` | "sticky bar: slim, shows only once the buy buttons have scrolled away" (`sk-pdp.css`) | `sk-pdp.js` (show / hide), `sk-enhance.js` (builds the chip, keeps its text in step with the buy box), `sk-cards.js` (`skOpenQuickShop(handle, pre)` opens the option sheet) | appears only after the main buy buttons leave the screen; **only Add to cart (v1.1: no Buy now)**; the chip shows the chosen options ("30A") and a chevron, tapping it opens the quick shop sheet pre-filled with the buy box's choices; on phones the row is price + chip + button, 42 px high | the Add button must keep submitting the live product form |
| Why-women block | `.sk-wwc__ring`, `.sk-wwc__ringtext`, `.sk-outline` | "sections below: wine, ivory and black in turns" | none | headline in two weights plus the roundel (M17) | colours follow the garment photo; re-pick with real photos |
| "Features of ..." | `.sk-pv-*` classes (`sk-pv-i`, `sk-pv-h`, `sk-pv-b`, `sk-pv-name`, state `sk-pv-in`, `sk-pv-js`) | "'Features of ...': centred stage" | `sk-pdp.js` (entrance animation) | heading in two tones, numbered features, centred video stage that animates in | the video itself is live |
| Reviews (Judge.me) | live widget | "reviews (the Judge.me widget, restyled)"; "reviews: a leftover card on the last row stretches" | none | summary + bars left, reviews right; thumbnails removed in the preview; "View all reviews" link | **keep Judge.me live**, restyle only |
| Press ("As seen on") | `.vm-logostrip.vm-logostrip--plain` (the about page uses `.vm-press`) | '"As seen on": all the press logos' | none | all 11 logos centred, each sized to its own shape | 11 logo files |
| FAQ | `.vm-faq` | "FAQ: centred" | none | eyebrow + heading centred, one centred column | live content |
| "Paraben free ..." claims | the attribute marquee | "eight claims as one centred 4 x 2 table" | none | replaces a marquee that left 96 px of padding on one side | |
| Frequently bought together / Keep browsing | `.vm-fbt`, real `.vm-pcard`s | "frequently bought together + keep browsing" | `sk-cards.js` (cards) | real product cards instead of loading skeletons (M21) | |
| Section order | ids `...__main`, `__attributes`, `__why_women`, `__features`, `__popular`, `__video`, `__reviews`, `__press`, `__faq`, `__retailers` | "page rhythm: the spacing between sections is set here, once" | none (`build.py` `apply_section_order`) | founder's saved order (do not reset) | set in the product template JSON |

## E. Cart drawer

| component | markup | CSS block | JS | behaviour | port note |
|---|---|---|---|---|---|
| Drawer items | `.vm-drawer__controls`, `.vm-drawer__qty` (buttons + `.vm-drawer__qtynum`), `.vm-drawer__remove` (defined in the live `velomora.css`; the preview's `skeleton.js` renders them, the live theme renders them from Shopify's cart) | "cart drawer: items, recommendations, checkout"; "quantity stepper and remove in the brand's own style (no browser buttons)" | `skeleton.js` renders (preview); `sk-cards.js` `window.skDrawerExtras(cart)` adds extras | 36 px stepper with hairline border, "Remove" as an underlined link; bag count in the title; checkout enabled when the bag has items | the stepper and remove must keep working with Shopify's `/cart/change.js` |
| Recommendations | `.sk-recs`, `.sk-recs__row`, `.sk-recs__t`, `.sk-recs__s`, `.sk-recs__name`, `.sk-recs__price`, `.sk-recs__add` | same block | `sk-cards.js` | "Complete the look": up to 3 pieces from families **not** already in the bag; empty bag: "Start with these" (4) with `.sk-empty*` | `/recommendations/products.json` or a fixed family order |

## F. Tools and forms (`/pages/*`)

| component | markup | CSS block (`sk-tools.css`) | JS | behaviour | port note |
|---|---|---|---|---|---|
| Inputs, selects, toggles | `.vm-input`, `.vm-select-chev`, toggles | "inputs, selects, toggles, buttons" | none | square, hairline, 48 px; focus ring | |
| Bra size calculator figure | `.vm-bracalc__illustration` with CSS variables `--vm-bust-y: 43%` and `--vm-underbust-y: 52%` | "bra size calculator: figure + form" | live | the measuring figure is a torso photo with two bands (M24) | the **live script does the maths** |
| Results | `.vm-bracalc__result` and siblings | "results" | live | big condensed numbers (Barlow Condensed 700, 54 to 92 px), hairline tables | |
| Contact form | `.contact`, `.contact__fields`, `.field`, `.field__label`, `.field__input` (Shopify's own form classes) | "contact form" | none | labels stacked above fields (`flex-direction:column-reverse` because `skims.css` forces static labels); 56 px inputs; two columns from 640 px | |
| Shared rhythm | `.vm-container` | "shared rhythm" | none | **padding lives on `.vm-container`**, not on sections (because `body.sk main section{padding-block:0 !important}`) | |

## G. Blog, about, news, policies

Blog list, article, "More from the blog": "journal" and "prose" blocks in `skims.css`; centred condensed headlines, hairline tables, topic photos from `pool/`. About, news, certifications, contact, reviews: "content pages". Reviews page grid: "/pages/reviews: the live grid in the Skims look (flat, square, name + stars under the photo, no gradient)".

## H. Preview-only machinery (do not port)

`skeleton.js` (localStorage cart, network stubs), `sk-layout.js` + `sk-layout.css` (design-time section editor, switched off by `LAYOUT_EDITOR = False` in `build.py`), `window.skCards` / `window.skOptions` inline data (generated from `products.json`), the old `sk-quick*` panel, `site/_pages.html` (browse list of all pages), `vercel.json` (noindex).


---

<!-- ===== docs/06-IMAGE-PROVENANCE.md ===== -->

# Image provenance: what is real, what is AI, how to replace

Status 2 Dec 2026. Read this before any image from `preview-site/` goes near a customer. Every file is listed in `inventories/IMAGE-INVENTORY.csv` (293 images, pixels, size, how often used); this page explains where each family comes from.

## 1. The short version

| family | files (in `preview-site/assets/img/`) | origin | may go live as is? |
|---|---|---|---|
| Customer review photos | `rev-1` to `rev-9` (home slider, cropped 4:5), `rv-1` to `rv-12` (the 12 photo reviews on `/pages/reviews`) | **Real.** Customers' photos from the live Judge.me reviews, saved locally for the preview | They belong to Judge.me and the customers. On the live site keep Judge.me serving them. Do not edit, do not re-crop beyond the slider crop |
| Logos and icons | `assets/svg/*` (wordmark, footer logo, press logos x11, retailers x5, payment, attribute icons, "women with confidence" icons, signature script) | **Real**, taken from the live theme | Yes, they are the live files |
| Model and product photography | everything else: `*-g<n>.jpg` galleries, `card/`, `pool/`, `card-*.jpg`, `hero-*`, `band-desktop`, `marketplace-desktop`, `signature-desktop`, `tile-*`, `step-*`, `about-*`, `news-feature`, `mega-*` | **AI-generated** (Google Gemini 3 Pro Image) or crops / callout overlays made from those | **No.** Layout stand-ins and art-direction samples. Replace with the real shoot (`09-PHOTO-BRIEF.md`) |
| Blog photos | `pool/*.jpg` (70 files) used as article heroes, cards and tiles by topic | Crops of the AI gallery photos (`make_pool.py`), reused by topic | No. The live blog's own images should stay unless the founder chooses to replace them |
| Certificate, videos | none in the package | n/a | Keep the live ones |

**The founder's standing brand rule: real products only, never AI-generated products** (original `09-PHOTO-BRIEF.md`). AI was accepted for **model and mood imagery** when the founder approved this direction on 1 Dec 2026 (and noted that the existing Velomora shapewear product photos are AI-made too). Still, several preview images show reconstructed products: ghost-mannequin bodysuits, flat-lays, macros of adhesive edges, tape rolls. Those must be checked against the physical product, or replaced, before they appear as product photos.

## 2. How the AI photos were made (so you can redo or extend them)

- **Model:** Google Gemini 3 Pro Image (`gemini-3-pro-image`) through the REST API. Script: `image-generation/gemini.py` (reads the API key from `~/.gemini_api_key` outside the package; **no key is stored anywhere in this package**). About Rs 12 per image, 2K output, 3:4 or 4:5.
- **Cost log:** `image-generation/spend.log` lists 154 calls = Rs 1,848 as logged. Calls blocked by the safety filter are logged but were not billed, so the real total is lower; check the Google billing page for the true figure. The 283 original PNGs (324 MB) are not in the package; ask the founder if you need them.
- **Recipe per product:** (1) real product photos from the live site as references (`image-generation/refs/*_live_*`, `bra_*`, `nip_*`, `bunny_*`, `tape_rolls.jpg` and so on); (2) a text prompt in the luxury "Skims campaign" direction (`image-generation/*_prompt.txt`, written by the `make_*_prompts.py` scripts, which also say which shot is the hero and which are "locked" to it); (3) the first approved hero of each family is saved as that family's **model reference** (`refs/<family>_model_A.jpg`) and passed with every later prompt so the same woman appears in all shots of the product page; (4) `make_*_slides.py` sizes each result to 1400x1750 and draws the callouts (hairline leaders and tags with the product's own claims) in HTML, so **no text is ever generated inside a picture**; (5) `make_pool.py` writes clean 4:5 copies for cards and blog.
- **Casting rule:** a different model per product family, with variety of skin tone, build and age. Model reference files: `bs1_model_A` (beige bodysuit), `sh_model_A` (shaper shorts), `sculpt_model_A` (sculpt bodysuit), `tape_model_A2` / `tape_model_A4` (boob tape; tape pattern locked to A4), `dtape_model_A` (double-sided tape; face refs `dtape_face_A`, `dtape_face_A2`), `gb_model_A` (bridal kit, the bride), `gk_model_A` (gym kit), `lg_model_A` (legging, black; the brown-shade model is independent). The home hero (black satin gown), the "Built for skin" model (nude bodysuit), the three women on the band, the four outfit tiles and the how-to hands are separate one-offs.
- **Product references:** every prompt that shows a product also gets one or more real product photos, and the prompt says what the product is **not** (for example "not padded cups, not a swimsuit, not a brief"). The real photos used are in `refs/` (`*_live_*`, `bra_*`, `nip_*`, `bunny_*`, `lace_*`, `gb_*` stills).

## 3. Known AI limits (do not fight them, plan the shoot around them)

- The image model's safety filter **blocks bare-chest photos of nipple covers worn on a model** and a few tape side views. The workaround here was to show the *result* (the garment is smooth, nothing shows), a *proof* image (an edge, a tab) and a *still* of the product. We did **not** try to bypass the filter. These shots need a real shoot: full-length model wearing nipple covers, the three sizes shown on three women.
- Every photo was checked by eye; AI can still hide small errors (fingers, edges that look lifted, fabric that reveals what is underneath). Zoom in before accepting a replacement from any source.
- Fabric and adhesive details are plausible, not exact: grip-lining macro (sculpt bodysuit), the double-sided tape's two faces and liner, silicone edge macros. Check against the real product.
- Some live product photos on the live site also carry claims or details that the product text does not (see `07-CLAIMS-AND-OPEN-ITEMS.md`).

## 4. Where each photo is used

- Product pages: 13 galleries, listed with file names and alt texts in `inventories/PRODUCT-DATA.md`. File prefix to product: `lg` legging, `nip` medical-grade covers, `sh` shaper shorts, `bs1` tummy/butt-lift bodysuit, `lace` butterfly lace-up bra, `gk` gym kit, `bk` bridal kit, `sculpt` sculpt bodysuit, `bio` bio-glue covers, `bunny` Bunny Ups, `tape` boob tape, `dtape` double-sided tape, `bra` strapless adhesive bra.
- Product cards: `card/<key>.jpg` (800x1000); the key list per product is in `PRODUCT-DATA.md`. Rule: a card slides only through photos that are also on that product's page.
- Home: `hero-desktop.jpg`, `hero-mobile.jpg` (also `hero-desktop-v2-gown.jpg`, an earlier version), `signature-desktop.jpg`, `band-desktop.jpg`, `marketplace-desktop.jpg`, `tile-*` and `tile-outfit-*` (collection tiles and their outfit versions), `step-1` to `step-3`, `rev-*`.
- Header dropdowns: `mega-*.jpg` (6, cut from the product photos, no new generation).
- About and news: `about-hero.jpg` (2400x1053), `about-story.jpg` (1400x1477), `news-feature.jpg` (800x1200).
- Blog (184 articles + 11 lists): `pool/` by topic via `blog_topic()` in `build.py`.
- Files with **0** references in the inventory are leftovers from earlier rounds (for example `card/bio0.jpg`, `pool/bio0.jpg`); safe to delete.
- Missing on purpose: `assets/video/hero-loop.mp4` (the hero's optional 8 to 10 s muted loop). Until it exists the hero shows its poster photo.

## 5. How to replace a photo with real photography

1. Shoot to the brief (`09-PHOTO-BRIEF.md`). Deliver 4:5 portrait, sRGB, JPEG quality about 85, at least 2000 px on the long edge; shoot loose so the frame also crops to 1:1 and 2:3. **Card photos (v1.2) are shown in a 9:13 frame**, so also export each card's first photo at 9:13 (for example 800 x 1156) with the full-length model clearly inside it.
2. Export at the same ratio as the slot (inventory shows pixels): gallery 1400x1750, card 800x1000, hero as its file, tiles and steps as their files.
3. Save with the **same file name** over the old one (or change the name in the page and in `GALLERY_SETS` / `CARD_SETS` in `build-scripts/build.py` and rebuild). Keep the first photo of every product the **full-length standing model**.
4. Update the alt text (listed per file in `PRODUCT-DATA.md`); it must say what the picture shows, in plain words.
5. Remove callout overlays that no longer match, or redraw them (`make_*_slides.py` shows how: the claims are the product's own).
6. Re-run the checks in `08-QA-AND-TESTING.md` (broken images and ratio).

## 6. Disclosure and consent

- If AI images are used anywhere customers see them, follow the platform's AI-label rules (Instagram "AI info" label) and the ASCI guidelines. Never show an AI picture as a customer.
- Customer photos and quotes: real only, with permission. None were written or invented in this project.
- No skin-lightening or "fair skin" language in any caption or alt text.


---

<!-- ===== docs/07-CLAIMS-AND-OPEN-ITEMS.md ===== -->

# Claims to verify, risks and open questions

Status 2 Dec 2026 (package v1.2). Nothing here is hidden on purpose: this is the list of everything we are **not** sure about. Each item says who decides. "Founder" = Faiz. "Dev" = Rahman bhai.

Priority: **A** = fix or decide before the redesign goes live. **B** = should do soon after. **C** = nice to have.

---

## 1. Product claims and copy (founder to confirm, nothing here was invented)

| # | pri | item | what we saw | what the preview does | decision |
|---|---|---|---|---|---|
| C1 | A | **Double-sided tape: material.** | Live text says "ultra-transparent PET film". Live photos show coloured fabric tape (nude, brown, black) with a white liner. | Images follow the photos (fabric tape + liner). Text is the live text, unchanged. | Founder: which is true? Fix the text or the photos. |
| C2 | A | **All-in-One Sculpt Bodysuit under backless wear.** | Live copy says it works under backless dresses / deep-back saree blouses. The garment has a band across the back, so it would show. | The preview never shows it under backless wear (strapless dress only). Live text unchanged. | Founder: reword the live claim, or keep it and accept the risk of returns / complaints. |
| C3 | B | **Shaper Shorts: claims on the live photos** ("4 steel bones", "anti-chafing", "targeted tummy control") that the product text does not make. | Seen on the live product photos. | None repeated in alt texts, callouts or cards. | Founder: confirm whether they are true; if yes add them to the text. |
| C4 | A | **"Loved by 12,000+ Ladies worldwide"** on the legging page. | Appears in the live legging description. | Left as the live text; never used in new copy. | Founder: confirm the number or remove. |
| C5 | B | **Grip-lining macro** (sculpt bodysuit, `sculpt-g4-grip.jpg`). | The photo is an AI illustration of a silicone grip lining. | Used as a stand-in. | Replace with a real macro. |
| C6 | B | **Nipple-cover sizes.** | Live variant labels say 8 CM (A cup), 10 CM (B-C), 13 CM (D-D+). The live "Three Sizes" image (and so our size photo `nip-g6-sizes.jpg` and its alt text) says 7.7 / 10.2 / 13 cm. | Alt text says 7.7 cm for A cup, 10 cm for B-C, 13 cm for D-D+. | Founder: confirm the real diameters; align the labels, the photo and the alt text. |
| C7 | B | **MRP and discount percentages.** | Legging Rs 899 vs MRP Rs 1,899; Bridal kit Rs 1,699 vs Rs 3,999; shorts Rs 599 vs Rs 1,499, and so on (all in `PRODUCT-DATA.md`). | Shown as on the live site (strike-through and "% off"). | Founder: confirm each MRP is a real list price (the brand promise is "Honestly priced"). |
| C8 | C | **Live-site mistakes copied on purpose** (the visible text of 219 pages matches live exactly; the 13 product pages differ only by the JavaScript-added "BUY NOW / Powered by Shiprocket" button): an accordion titled "Product two-liner", and the size guide on the strapless-bra page (the hero product page), which the 1 Dec audit found to be the wrong one. | Live. | Copied, not fixed (rule: same text). | Founder: fix on live when convenient. |
| C9 | C | **Bridal kit option names carry emoji** on live (e.g. "Choose Nipple Cover (Invisible Under Every Bridal Look)" with a bride emoji). The brand guideline says no emoji on the website. | Live data. | Quick shop shows shortened names without emoji; product page shows live names. | Founder: keep or remove emoji in the Shopify option names (needs variant-option rename). |
| C10 | A | **Review counts disagree on live.** | The home eyebrow says "1,400+ verified reviews"; `/pages/reviews` shows about 3,800. The saved review photos' file names show bulk uploads (for example 8 bodysuit reviews within 8 seconds on 12 Aug 2026, 3 bra reviews in one second on 16 Jun 2026). | Left as live; the preview only restyles. Nothing was added or invented. | Founder: reconcile the numbers; check that every review shown is genuine before promoting reviews in ads (platforms and consumer rules treat fake reviews seriously). |
| C11 | B | **Audit findings from 1 Dec that design alone cannot fix.** | No COD / returns / pincode-delivery line on product pages; rating counts differ between places. | Not added (rule: no new copy). The buy box keeps the live lines plus two assurance lines (secure payment, discreet packaging). | Founder: decide if a COD / returns line should be added (copy). |

### 1b. New text that is NOT on the live site (the only words we added)

The rule was "same words as live". These interface and assurance strings are the exceptions. **The founder must approve each one before launch**, because some are statements about the business.

| where | text | origin | check |
|---|---|---|---|
| every product page, buy box | "Secure payment: UPI, cards, partial COD" | new (payment methods and partial COD are live facts: the cart note says partial COD, PREPAID5) | confirm wording |
| every product page, buy box | "Discreet packaging: plain box, no product names" | new | **a promise to customers: confirm it is true for every order and every marketplace** |
| product pages except tape and shapewear | "Skin-safe adhesive" or "Skin-safe silicone" + "Reusable and washable" | founder's request (2 Dec). "Skin-safe" and "reusable and washable" exist on live pages | confirm the first tag is true per product (covers = silicone, tapes and bras = adhesive) |
| home reviews | button "View all reviews" | founder's request | none |
| quick shop (every card, and the product-page bar's option chip) | "Quick shop", "Select <option>", "Add to bag · price"; chip fallback text "Options" | new interface text | none |
| cart drawer | "Your bag (n)", "Complete the look", "Pieces that go with what is in your bag.", "Start with these", "Our most-loved pieces.", empty state "Your bag is empty. Nothing here yet. Your secret's safe with us.", "Remove" | new interface text (the tone line "Your secret's safe with us" echoes the live site) | confirm tone |
| header dropdowns | photo tiles only | no new words | none |

## 2. Photography

| # | pri | item | decision |
|---|---|---|---|
| P1 | A | **All model and product photos are AI stand-ins** (see `06-IMAGE-PROVENANCE.md`). Founder's rule: real products only. | Plan the real shoot (`09-PHOTO-BRIEF.md`); until then do not publish AI product stills, flat-lays or macros as product photography. |
| P2 | A | **Photos that do not exist yet and cannot be generated:** a full-length model **wearing** nipple covers (bare-chest images are blocked by the model's safety filter; we did not try to bypass it); the three-women sizes photo; a real tape side view; a real macro of each edge. | Shoot list. |
| P3 | B | If AI images are used in ads or on social, platform AI labels and ASCI rules apply. | Founder / ads team. |
| P4 | B | Customer review photo thumbnails on product pages were removed in the preview (they belong to Judge.me). | Keep Judge.me's live widget; restyle only. |
| P5 | C | Hero loop video (`assets/video/hero-loop.mp4`) is not made; poster photo shows. | Shoot with the real photos. |
| P6 | C | Files with zero references (inventory) are leftovers. | Delete on the live theme. |

## 3. Design decisions that are not final

| # | pri | question | current state |
|---|---|---|---|
| D1 | A | **Marketplace listing palette** (blush `#F9D9CC`, coral `#EE8A74`, cocoa `#3E2620`, cream `#FFF4EC`, locked 21 Nov 2026) conflicts with the web rule "no pink / peach". | Marketplace images keep their own palette. Founder: unify, or keep two systems. |
| D2 | B | Keep **Instrument Serif** (editorial italics) and **Hanken Grotesk**, or drop them from the live theme? | The new look uses neither. Files stay in the theme. |
| D3 | B | **Devanagari** typeface for Hindi posts / pages. | Suggested Noto Sans Devanagari. Not tested on the site. |
| D4 | B | The preview's section order is the founder's saved order (product: main, attributes, why_women, features, popular, video, reviews, press, faq, retailers). | Do not reset without asking. |
| D5 | C | Hero text colour on photos: white over a flat tint (no gradient). Check again with real photos. | Works with the AI hero. |
| D6 | C | Section colours on product pages (wine, ivory, soft black in turns, `sk-pdp.css`) were chosen for the AI garments. With real garments, re-pick colours by the "colour follows the photo" rule. | Re-check at the shoot. |

## 4. Engineering risks

| # | pri | risk | what to do |
|---|---|---|---|
| E1 | A | **Only tested in Chromium (Playwright) at emulated widths** (390, 768, 1024, 1440 and narrow steps down to 310 px). Not tested in real Safari (iOS), Firefox, Samsung Internet, or on a real phone. Things that most often differ: sticky positions, `aspect-ratio`, `mask-image` (the filter chips fade), `overflow` clipping, `position:sticky` inside scroll boxes, autoplay. | Test on a real iPhone and an Android mid-range phone before launch (`08-QA-AND-TESTING.md`, manual list). |
| E2 | A | **Theme coupling.** The look is layered over the live theme's `vm-*` classes. A theme update that renames or restructures them can break rules. | Keep everything behind `body.sk`; retest after any theme update. |
| E3 | B | The preview's cart (`skeleton.js`) is a stand-in. Quick shop and drawer recommendations are wired to it. | Rewire to Shopify (`01` section 7). |
| E4 | B | Some rules use `!important` to beat the live CSS (for example section padding, header icon sizes). | Replace with higher specificity when porting if you can. |
| E5 | B | Image weight: the preview ships JPEG at 800 to 2400 px, not served through Shopify's image CDN. | On Shopify use `image_url` with widths, `srcset`, WebP/AVIF, `loading="lazy"` below the fold, a preloaded hero. |
| E6 | B | The preview is `noindex`. SEO of live pages (titles, meta, canonical, structured data, alt text) must not change by accident. | Port markup only; diff the `<head>`. |
| E7 | B | Accessibility: the new look keeps visible focus rings and names on colour dots, but a full audit (screen reader, keyboard, contrast of every state) has not been done. Mute text `#8A8378` on Pearl is 3.5:1 (large or non-essential text only). | Run an audit before launch. |
| E8 | C | Reduced motion is respected for the scroll reveal; other animations (hero crossfade, marketplace slider, story count-up) should be re-checked. | QA. |
| E9 | C | Site 74 MB, 293 images. | Fine for a preview; optimise at launch. |
| E10 | A | **The rupee sign is not in the self-hosted fonts.** Tested 2 Dec 2026: `inter-latin.woff2` and the three `barlow-condensed-*.woff2` files (Google's `latin` subset) have no U+20B9, so every price (`₹899`) is drawn by a fallback font that differs per phone and computer. | Add the `latin-ext` subset of both families with `unicode-range`, check that Barlow Condensed has the glyph, and keep prices in Inter. Re-check cards, product pages, drawer, quick shop. |
| E11 | B | **Card photos are cropped.** Since v1.2 the card frame is Skims' 9:13 but the AI card files are 4:5, shown with `object-fit:cover` (about 13 % of the width is cut). Hands or elbows near the edge can touch the crop. | Real card photos should be shot / exported 9:13. Check every first card photo at 345 x 498 and 195 x 281. |

## 5. Things the preview cannot show (keep the live behaviour)

Certificate image; real reviews and review photos (Judge.me); videos; Shiprocket checkout / Buy now; calculators' maths; search suggestions; newsletter and contact submission; WhatsApp widget; legal text. See `01-HANDOFF-FOR-DEVELOPER.md` section 12.

## 6. Decision log from the founder (for context)

- 1 Dec 2026: "ekdum Skims jaisi website"; neutral warm palette, no pink / peach, no cold black-and-white; colour follows the garment in the photo; Skims' own wine `#6A1228` and soft black `#2A2829` as the two statement colours.
- 1 to 2 Dec 2026: product pages and cards: first photo full-length model, slider on cards, selectable colour dots, quick shop with all options, minimal arrows, cart-drawer recommendations; tools pages styled to match; no new images except for tools pages; things that stay as live: certificate, reviews, videos, calculators' logic, checkout.
- 2 Dec 2026: trust tags ("Skin-safe adhesive / silicone" + "Reusable and washable") on every product page except tape and shapewear.


---

<!-- ===== docs/08-QA-AND-TESTING.md ===== -->

# QA and testing

Status 2 Dec 2026 (package v1.2). Two parts: (1) the automated checks we ran on the preview, and how to run them again; (2) the manual checklist for real devices, which was **not** done (only emulated widths in Chromium were tested).

---

## 1. Automated checks

### Setup (once)

```powershell
pip install playwright pillow lxml numpy opencv-python
playwright install chrome           # the scripts start Google Chrome (channel="chrome"); skip if Chrome is already installed
python make_workspace.py          # builds workspace/ (links: _build -> build-scripts, site -> preview-site)
python serve_preview.py 4361      # in one terminal; leave it running
```

The scripts were written inside the original project, where the scripts live in `_build/` next to `site/`, and they open `http://localhost:4361`. `make_workspace.py` recreates that layout without copying 74 MB (a folder link on Windows, a symlink on Mac / Linux, a copy as the last resort). Run every command below from `workspace/_build/`:

```powershell
cd workspace/_build
python -X utf8 pdp_sweep.py
```

### What each script checks

| script | checks | last result (2 Dec 2026) |
|---|---|---|
| `pdp_sweep.py` | all 13 product pages at phone (390), tablet (768) and desktop (1440): horizontal overflow, console errors, failed requests, sticky bar present, size picker present | 13 pages, all ok |
| `pdp_test.py [handle]` | one product page, functional: desktop stacked photos scroll with the page, counter follows, click opens the enlarged view, buy box pinned and scrollable inside, Buy now, sticky bar; phone / tablet: swipe slider, counter, thumbnails | ok on 2 Dec 2026 from this package (strapless bra page): 6 stacked photos, counter 01/06 to 03/06, enlarged view opens, buy box pinned, Buy now opens the cart, phone swipe and thumbnails work, 0 overflow, errors: none |
| `cards_test.py` | product cards on `/collections/all`: slider arrows move the photo, colour dot changes the photo, quick shop opens with all options and the button text changes ("Select size", then "Add to bag"), checkout enables with items, drawer recommendations | slider moved, colour dot changes photo, checkout enabled, errors: none |
| `crawl_check.py [width]` | loads **every page** (232): JS errors, horizontal overflow, broken images. Run at 1440 and at 390 | 232 pages at 1440 and 390: 0 problems |
| `fix3_test.py` | v1.1 fixes on phone (390) and tablet (820): the burger menu opens, an opened group shows its photo tile (image loaded), the product-page sticky bar has no Buy now, its option chip shows the chosen size and opens the option sheet pre-filled, choosing another size and "Add to bag" fills the drawer, and the bar's own "Add to cart" fills the drawer. `fix3_shots.py` writes before / after phone screenshots (`_shots/fix3/`) | all true, errors: none |
| `swatch_clip.py [handle...]` | is any colour swatch, or its selected ring, clipped by an ancestor? (the bug that hit the first colour block) | 0 clipped |
| `page_sheet.py tag width scale /path1 /path2 ...` | contact sheet: several pages side by side, full length, for eyeballing (writes `_shots/resp/<tag>.jpg`) | n/a (visual aid) |
| `contentcheck.py` | compares the visible text of each page with the live HTML saved in `raw/` (main + header + footer) | 219 pages identical; the 13 product pages differ only by the "BUY NOW / Powered by Shiprocket" button the live site adds with JavaScript |
| `audit.py [all]` | overflow + console-error audit of pages | run earlier in the project; not re-run for this handoff |
| `hover_test.py` | hover animation on tablet with a mouse and desktop | run earlier; not re-run for this handoff |
| `enh_test.py`, `layout_test.py` | home enhancements; the design-time layout editor (switched off in this package) | not re-run |

When you port the look to Shopify, the same scripts can be pointed at the preview theme URL: change `http://localhost:4361` in the `goto` calls (it is one string per file) and, for `crawl_check.py` / `pdp_sweep.py`, the list of pages.

### Rebuild check

`build.py` rebuilds all 232 pages from `raw/` in a few seconds. On 2 Dec 2026 a fresh run from this package (in a temporary copy) produced HTML identical to `preview-site/` (apart from the `?v=` cache stamps), so the package is complete and reproducible.

### What "pass" means

- No page has a horizontal scrollbar at 390 or 1440 px.
- No console errors; no failed network requests (the preview's stubs are meant to answer all calls).
- No broken image.
- Every product card slides, every colour dot changes the photo (where the product has a photo set for that colour), quick shop's button always says what is missing.
- On every product page the sticky bar appears only after the main buy buttons have scrolled away.

---

## 2. Manual checklist (do this on real devices)

Devices to cover: iPhone (Safari, current iOS), a mid-range Android phone (Chrome), a small phone (width 320 to 360), an iPad (Safari), a laptop at 1280 and a desktop at 1440 / 1920 (Chrome and Safari, plus Firefox on desktop).

### Everywhere
- [ ] Page loads with no layout jump; fonts show (Barlow Condensed headlines, Inter text), no fallback flash that moves content.
- [ ] No sideways scroll on any page.
- [ ] Tap targets are comfortable (at least 40 px); buttons and links show a visible focus ring with the keyboard.
- [ ] Reduced-motion setting on: no scroll reveal, no autoplay motion.

### Header and footer
- [ ] Burger menu (phone and tablet): uppercase rows; opening a group shows links on the left and a photo tile on the right; page dims behind; scrolls when long; closes with the burger.
- [ ] Phone: burger left, logo centred and fully visible, search / account / bag tight at the right (28 px each, 4 px apart), down to 310 px width.
- [ ] Dropdowns open on hover (desktop) and are reachable from the keyboard; photo tile shows.
- [ ] Announcement bar shows the offer line (no countdown).
- [ ] Footer: three accordions on phones (tap opens), open lists on wider screens; giant wordmark in real colour; the WhatsApp tile steps aside near the footer.

### Home
- [ ] Hero fills the first screen, headline and buttons are readable on the photo; pause button works when a video is present.
- [ ] Four collection tiles: outfit photo, product photo on hover (desktop) / crossfade (phone).
- [ ] "How to wear it right": three photo cards.
- [ ] Reviews slider: arrows, drag, autoplay pauses on touch; "View all reviews" goes to `/pages/reviews`.
- [ ] "Made with love": numbers count up once; marketplace logo slider runs.

### Collections
- [ ] Phone: one slim sticky line (chips scroll sideways; sort at the right) and at least two product rows visible under it.
- [ ] Card: first photo is the full-length model, not cropped; arrows (hover on desktop, faint on touch) loop; swipe works; progress line moves.
- [ ] Colour dots select, show a name, and the photo changes where a set exists.
- [ ] Cards (v1.2, compare with skims.com): photo 9:13; 4 across from 768 px, 2 across (edge to edge) below; quick-add circle bottom right; arrows thin and dark, visible on touch; no colour name next to the dots; tag, name, struck MRP + crimson price, "% OFF" line in that order; no overlap of text and photo.
- [ ] Product page (v1.2): the title is the first thing in the buy box; the Sale tag is on the first photo; the four tabs switch panels and scroll sideways on a phone.
- [ ] Quick shop: centred panel on desktop, bottom sheet on phone; all options; button text; Escape / backdrop closes.

### Product page
- [ ] Desktop: photos stacked, scroll down through them; counter pill follows; buy box pinned beside them and scrolls inside itself; **first colour swatch ring not clipped**.
- [ ] Phone: swipeable slider with a small counter pill; thumbnails.
- [ ] Trust tags show on every product except tape and shapewear.
- [ ] Sticky bar: shows only after the buy buttons leave; one button "Add to cart" (no Buy now); the chip beside it shows the chosen size / colour and opens the option sheet; choosing there and adding works; on a 320 px phone price + chip + button fit on one line.
- [ ] Sections in the saved order; video, reviews, press (11 logos), FAQ, marketplace band.

### Cart drawer
- [ ] Opens from the bag and after "Add to bag"; stepper (minus / number / plus) and Remove link look like the brand's own, not browser buttons; discount field; subtotal; checkout.
- [ ] "Complete the look" with up to 3 pieces; empty state "Start with these" with 4.

### Tools and forms
- [ ] Bra size calculator: figure with two bands, inputs, toggles, results; converter; body shape; shapewear size finder; what-to-wear-under: all readable at 390 px, results block uses the big condensed numbers.
- [ ] Contact form: labels above fields, errors visible.
- [ ] **The live scripts still compute the results** (the preview's forms do not).

### Live-only items (must be unchanged)
- [ ] ISO certificate image, reviews and review photos (Judge.me), videos, Shiprocket checkout, discount codes, COD rules, search suggestions, newsletter, WhatsApp widget, legal text.

### Performance and SEO
- [ ] Lighthouse (mobile) on home, one collection, one product: LCP image preloaded, no layout shift from images (every image has width and height or an aspect-ratio box), total image weight sensible.
- [ ] `<head>` of every page unchanged: title, meta description, canonical, structured data, hreflang if any.
- [ ] Open Graph images still resolve.

### Final
- [ ] Rollback test: remove `class="sk"` from `<body>` and confirm the page returns to the old look.


---

<!-- ===== docs/inventories/PRODUCT-DATA.md ===== -->

# Product data (13 products)

Handles are the site's URLs (`/products/<handle>`). Prices are the first variant in `_build/products.json` (all variants of a product have the same price). Photo lists come from `GALLERY_SETS` / `CARD_SETS` in `_build/build.py`.

## Velomora One-Seam Shaping Fleece Fur Legging
- URL: `/products/one-seam-shaping-fleece-legging-brown-color`
- Price: ₹899 (MRP ₹1,899)
- Variants: 14
- Option **Color**: Brown, Black
- Option **Size**: S, M, L, XL, 2XL, 3XL, 4XL
- Product page photos (7):
  - `lg-g1.jpg`: Model in the sheer black fleece-lined legging with a cropped ivory knit sweater: bare-leg look with thermal warmth
  - `lg-g2.jpg`: Model walking in a long camel coat over the black fleece-lined legging: warm and smooth
  - `lg-g3.jpg`: Model in the Brown fleece-lined legging with a charcoal mini skirt: it blends with her skin tone so the legs look bare
  - `lg-g4.jpg`: Close-up of the wide high waistband of the legging lying flat over the tummy: high-waist tummy control
  - `lg-g5.jpg`: Back view of the legging showing the V-hip design that lifts and rounds the hips
  - `lg-g6.jpg`: The legging turned inside out showing the soft thermal fleece lining under the sheer outer fabric
  - `lg-g7.jpg`: The legging in Black and Brown, folded, available in sizes S to 4XL
- Card slider photos (`assets/img/card/<key>.jpg`): lg1, lg2, lg3, lg4, lgf, lgg; first = full-length model
- Colour dots that swap photos: {"BROWN": ["lg3", "lgg", "lg1", "lg4", "lgf"]}
- Colour shown by the first photo: black

## Reusable Nipple Covers - Non-Adhesive Medical-Grade Silicone
- URL: `/products/medical-grade-nipple-cover`
- Price: ₹720 (MRP ₹999)
- Variants: 18
- Option **Color**: Nude, Caramel
- Option **Size**: 8CM ( A cup size ), 10CM ( B-C cup size ), 13CM ( D-D+ cup size )
- Option **Pair (Choose one)**: 1 Pair:  Save 10%, 2 Pair: Save 15%, 3 Pair: Save 20%
- Product page photos (8):
  - `nip-g1-model.jpg`: Model wearing the Velomora medical-grade silicone nipple covers, seamless coverage
  - `nip-g2-closeup.jpg`: Close-up of the nipple covers on the chest: seamless coverage, grippy rather than sticky
  - `nip-g3-caramel.jpg`: The Caramel shade of the nipple covers on a deeper skin tone
  - `nip-g4-front.jpg`: Model in a thin white ribbed top: nothing shows under the fabric
  - `nip-g8-glue-vs-no-glue.jpg`: Glue vs no glue: a plain smooth silicone cover beside the Bio-Glue cover with its adhesive ring and adhesive-free centre
  - `nip-g5-product.jpg`: The medical-grade silicone nipple covers in Nude and Caramel, with the tapered edge in profile
  - `nip-g6-sizes.jpg`: The three sizes: 7.7 cm for A cup, 10 cm for B-C cup and 13 cm for D-D+ cup
  - `nip-g7-edge.jpg`: Macro of the 0.05 mm ultra-thin tapered edge of the silicone nipple cover
- Card slider photos (`assets/img/card/<key>.jpg`): nip1, nip3, nip4, nip2; first = full-length model
- Colour shown by the first photo: nude

## Velomora High-Waisted Thigh Shaper Shorts for Women – Seamless Tummy, Waist, Hip & Thigh Control
- URL: `/products/women-body-shaper-camisole`
- Price: ₹599 (MRP ₹1,499)
- Variants: 4
- Option **Color**: BEIGE, BLACK
- Option **Size**: XS-L, XL-3XL
- Product page photos (6):
  - `sh-g1.jpg`: Model wearing the beige high-waisted thigh shaper shorts: tummy, waist, hips and thighs
  - `sh-g2.jpg`: Back view of the shaper shorts: smooth hips and thighs with flat leg hems
  - `sh-g3.jpg`: Close-up of the wide high waistband of the shaper shorts, smooth over the tummy
  - `sh-g4.jpg`: Model in a fitted pencil skirt with the shaper shorts underneath: a smooth line
  - `sh-g5.jpg`: Inside of the shaper shorts showing the soft cotton crotch panel
  - `sh-g6.jpg`: The high-waisted shaper shorts in Beige and Black, sizes XS-L and XL-3XL
- Card slider photos (`assets/img/card/<key>.jpg`): sh1, sh2, sh3, sh4, she, shf; first = full-length model
- Colour shown by the first photo: beige

## Women’s Shapewear | Butt Lifting & Waist Compressor Bodysuit | Full Body Shapewear
- URL: `/products/womens-tummy-butt-lifting-bodysuit`
- Price: ₹899 (MRP ₹2,100)
- Variants: 6
- Option **Color**: BLACK, BEIGE
- Option **Size**: S (For XS-M sized body), M (For L-XL sized body), L (For XL-XXXL sized body)
- Product page photos (6):
  - `bs1-g1.jpg`: Model wearing the beige seamless scoop-neck bodysuit with thin adjustable straps, smooth from bust to thigh
  - `bs1-g2.jpg`: Back view of the bodysuit: adjustable straps, a smooth seamless back and the butt-lift panel
  - `bs1-g3.jpg`: Close-up of adjusting a thin shoulder strap on the bodysuit: smooth seamless neckline
  - `bs1-g4.jpg`: Side profile of the bodysuit showing smooth tummy control
  - `bs1-g5.jpg`: Model in a fitted long dress with the bodysuit underneath: a smooth line with nothing showing
  - `bs1-g6.jpg`: The bodysuit in Beige and Black, Sensil blend of 77% nylon and 23% spandex, sizes S, M and L
- Card slider photos (`assets/img/card/<key>.jpg`): b1, b2, b3, b4, b5, b6; first = full-length model
- Colour shown by the first photo: beige

## Adhesive Breathable Extra Cleavage Backless|Strapless Stick On Bra | Reusable Up to 30 Times
- URL: `/products/butterfly-lace-up-stick-on-bra`
- Price: ₹689 (MRP ₹1,000)
- Variants: 6
- Option **Color**: BLACK, BEIGE
- Option **Cup size**: A-B, C, D-D++
- Product page photos (5):
  - `lace-g1-front.jpg`: Model wearing the black Velomora butterfly lace-up stick-on bra, full length, front view
  - `lace-g2-closeup.jpg`: Model pulling the two drawstring cords of the butterfly lace-up stick-on bra to adjust the fit
  - `lace-g3-side-v2.jpg`: Side view of the butterfly lace-up stick-on bra, showing the wing-shaped cup and the hanging cords
  - `lace-g4-detail.jpg`: Detail: butterfly-wing cups, strap-free backless support and the adjustable lace-up fit
  - `lace-g5-product.jpg`: Detail: black butterfly bra with lace-up and a beige one turned over showing the plant-based glue and the glue-free nipple area
- Card slider photos (`assets/img/card/<key>.jpg`): lace1, lace3, lace2, lace4; first = full-length model
- Colour shown by the first photo: black

## Velomora Gym Athleisure set | Bodysuit + Nipple Covers
- URL: `/products/shapewear-kit-bundle`
- Price: ₹1,099 (MRP ₹1,398)
- Variants: 10
- Option **Bodysuit size**: S, M, L, XL, XXL
- Option **Nipple cover size**: 8CM- Diameter, 10CM- Diameter
- Product page photos (7):
  - `gk-g1.jpg`: Model in the black sculpting bodysuit holding up a pair of reusable silicone nipple covers: the Gym Athleisure Set
  - `gk-g2.jpg`: Model in a deep yoga lunge wearing the bodysuit: it stays smooth in movement
  - `gk-g3.jpg`: Close-up of the bodysuit: adjustable straps, chest support, smooth and seamless
  - `gk-g4.jpg`: Back view of the bodysuit showing the smooth back and hip lift support
  - `gk-g5.jpg`: A fingertip pressing a soft silicone nipple cover, in Nude and Caramel
  - `gk-g6.jpg`: Silicone nipple covers rinsed under running water: washable and reusable 50+ times
  - `gk-g7.jpg`: The kit laid flat: the sculpting bodysuit in sizes S to XXL with nipple covers in 8 cm or 10 cm
- Card slider photos (`assets/img/card/<key>.jpg`): gk1, gk2, gk3, gk4, gkpress, gkwash, gkg; first = full-length model

## Velomora Bridal Confidence Kit | Nipple cover+Uplift+Adhesive Bra+Shapewear
- URL: `/products/bridal-confidence-kit`
- Price: ₹1,699 (MRP ₹3,999)
- Variants: 96
- Option **👰🏻‍♀️Choose Nipple Cover (Invisible Under Every Bridal Look)**: Nude/8cm, Nude/10cm, Caramel/8cm, Caramel/10cm
- Option **👰🏻‍♀️ Uplift & Adhesive Bra (Strap-Free Cleavage in Seconds)**: S, M, L, XL
- Option **👰🏻‍♀️ Shapewear (From Mehendi to Reception)**: Beige/S-M, Beige/L, Beige/XL-XXL, Black/S-M, Black/L, Black/XL-XXL
- Product page photos (7):
  - `bk-g1.jpg`: A bride getting ready in a wine-red lehenga skirt and the beige strapless shaper, holding a pair of silicone nipple covers: the Bridal Confidence Kit
  - `bk-g2.jpg`: Bride from behind in a backless choli with only dori ties: nothing on the back, no band
  - `bk-g3.jpg`: Bride in a fitted champagne reception gown with one smooth line from bust to hip
  - `bk-g4.jpg`: Bride in a fitted ivory and gold saree with a smooth line and nothing showing underneath
  - `bk-g5.jpg`: The four pieces of the kit laid flat: full-body shaper, strapless adhesive bra, Rabbit Bunny Ups lift and silicone nipple covers in Nude and Caramel
  - `bk-g6.jpg`: Which piece for which function: nipple covers for mehendi and haldi, the shaper for sangeet, Bunny Ups for a backless choli, the adhesive bra with the shaper for the reception
  - `bk-g7.jpg`: Choose three sizes: nipple covers by diameter, the bra and uplift S to XL, the shapewear by waist
- Card slider photos (`assets/img/card/<key>.jpg`): gb1, gb2, gb3, gb4, gbe; first = full-length model

## Detachable Straps | Butt Lifting & Waist Compressor Bodysuit | Full Body Shapewear
- URL: `/products/all-in-one-sculpt-bodysuit-detachable-straps`
- Price: ₹1,450 (MRP ₹1,813)
- Variants: 6
- Option **Color**: Black, Beige
- Option **Size**: S-M ( Waist 26-32" ), L ( Waist 33-38" ), XL ( Waist 39-44" )
- Product page photos (6):
  - `sculpt-g1-hero.jpg`: Model wearing the beige all-in-one sculpting bodysuit strapless: seamless, smooth from bust to thigh
  - `sculpt-g2-back.jpg`: Back view of the sculpting bodysuit with the straps crossed, showing the seamless back and butt-lift panels
  - `sculpt-g3-straps.jpg`: Close-up of clipping a detachable strap onto the ruched bandeau top of the bodysuit
  - `sculpt-g4-grip.jpg`: Inside the top edge of the bodysuit: the silicone grip lining that holds it in place without straps
  - `sculpt-g5-dress.jpg`: Model in a fitted strapless column dress: a smooth line from bust to hem, nothing shows underneath
  - `sculpt-g6-sizes.jpg`: The sculpting bodysuit in Black and Beige with detachable straps, sized by waist 26-32, 33-38 and 39-44 inches
- Card slider photos (`assets/img/card/<key>.jpg`): sc1, sc2, sc3, sc4, scd, sf; first = full-length model
- Colour shown by the first photo: beige

## Bio-Glue Nipple Covers | Plant-Based, Non-Greasy
- URL: `/products/bio-glue-silicone-nipple-cover`
- Price: ₹799 (MRP ₹1,200)
- Variants: 12
- Option **Color**: Nude, Caramel
- Option **Size**: 8CM, 10CM
- Option **Choose one**: 1 Pair, 2 Pair, 3 Pair
- Product page photos (4):
  - `bio-g1-presenting.jpg`: Model presenting a Bio-Glue nipple cover: plant-based adhesive ring and adhesive-free centre
  - `bio-g2-inside-outside.jpg`: Bio-Glue nipple cover inside and outside: plant-based glue ring, adhesive-free centre, plain matte outside
  - `bio-g3-glue-vs-no-glue.jpg`: Glue vs no glue: a plain smooth silicone cover beside the Bio-Glue cover with its adhesive ring and adhesive-free centre
  - `bio-g4-active.jpg`: Model in a fitted sports top: the covers stay in place all day
- Card slider photos (`assets/img/card/<key>.jpg`): bio2, bio1, bio3; first = full-length model
- Colour shown by the first photo: nude

## Rabbit Bunny Ups Breast Lift Tape | Reusable
- URL: `/products/breast-uplift`
- Price: ₹599 (MRP ₹838)
- Variants: 3
- Option **Size**: Small ( A cup ), Medium ( B-C cup ), Large ( D- D+ cup )
- Product page photos (5):
  - `bunny-g1-front.jpg`: Model wearing the Velomora Rabbit Bunny Ups breast lift pads, full length, front view
  - `bunny-g2-closeup.jpg`: Close-up of the Rabbit Bunny Ups lift pads stuck flat on a model, edges invisible
  - `bunny-g3-lift.jpg`: A hand pulling the rabbit ear of the Bunny Ups up and outward to lift the breast
  - `bunny-g4-detail.jpg`: Detail: push-up rabbit ear, ultra-thin 0.02 inch edge and soft fabric
  - `bunny-g5-product-v2.jpg`: Detail: the Bunny Ups outer fabric and the inside with plant-based adhesive and breathable heart-shaped hole
- Card slider photos (`assets/img/card/<key>.jpg`): bunny1, bunny2, bunny3, bunny4; first = full-length model

## Boob Tape for Women | Bio-Glue, 5 m Roll
- URL: `/products/boob-tapes`
- Price: ₹899 (MRP ₹1,600)
- Variants: 3
- Option **Color**: Black, Brown, Nude
- Product page photos (6):
  - `tape-g1-front.jpg`: Model wearing the Velomora boob tape as a lift: shoulder strips and overlapping strips across the bust, no bra
  - `tape-g2-closeup.jpg`: Close-up of the boob tape lift: shoulder strips lifting the bust, strips lying flat against the skin
  - `tape-g3-brown.jpg`: Model with deeper skin wearing the Brown shade of the Velomora boob tape, holding the roll
  - `tape-g4-apply.jpg`: Hands pulling a length of boob tape off the roll: cut it to the length you need
  - `tape-g5-plunge.jpg`: Model in a plunge-neck black satin dress: the tape lifts the bust and nothing shows
  - `tape-g6-rolls.jpg`: Velomora boob tape, 5 cm wide, 5 m rolls in Nude, Brown and Black, with plant-based adhesive
- Card slider photos (`assets/img/card/<key>.jpg`): tape1, tape2, tape3, tape4, tape5, tapes; first = full-length model
- Colour dots that swap photos: {"BROWN": ["tape3", "tape1", "tape2", "tape4", "tape5", "tapes"]}
- Colour shown by the first photo: nude

## Double-Sided Fashion Tape - Skin to Fabric Hold
- URL: `/products/double-side-adhesive-boob-tape`
- Price: ₹499 (MRP ₹899)
- Variants: 3
- Option **Color**: Black, Nude, Brown
- Product page photos (7):
  - `dtape-g1-tape-worn.jpg`: Model wearing double-sided tape along the neckline of her dress: it sticks to her skin and holds the fabric
  - `dtape-g2-full-length.jpg`: Model in a deep-plunge wrap dress whose neckline stays flat against her chest
  - `dtape-g3-bending.jpg`: Model bending forward and the plunge neckline of her dress stays exactly in place
  - `dtape-g4-tab.jpg`: A small tab of double-sided tape holding the edge of a neckline to the skin
  - `dtape-g5-skin-fabric.jpg`: Demo on a forearm: the tape sticks to the skin on one side and to the fabric on the other
  - `dtape-g6-saree.jpg`: Model in a silk saree with the pallu lying flat on the shoulder without pins
  - `dtape-g7-rolls.jpg`: Velomora double-sided boob tape in Nude, Brown and Black with the adhesive face and white liner
- Card slider photos (`assets/img/card/<key>.jpg`): dt3, dt1, dt2, dt4, dt5, dtf; first = full-length model
- Colour shown by the first photo: nude

## Strapless Backless Adhesive Bra for Women | Stick-On Invisible Bra
- URL: `/products/strapless-adhesive-bra`
- Price: ₹599 (MRP ₹912)
- Variants: 24
- Option **Size**: 30A, 32A, 34A, 36A, 38A, 40A, 30B, 32B, 34B, 36B, 38B, 40B, 30C, 32C, 34C, 36C, 38C, 40C, 30D, 32D, 34D, 36D, 38D, 40D
- Product page photos (6):
  - `bra-g1-front.jpg`: Model wearing the Velomora strapless backless adhesive bra in nude, full length, front view
  - `bra-g2-closeup.jpg`: Close-up of the Velomora strapless adhesive bra worn on a model
  - `bra-g3-side.jpg`: Side view of the strapless adhesive bra, showing its slim profile
  - `bra-g4-back.jpg`: Back view: the strapless backless adhesive bra leaves the back completely bare
  - `bra-g5-detail.jpg`: Detail: 3D moulded cup, ultra-thin 0.3 mm edge, deep V cleavage and strong front clasp
  - `bra-g6-product-v2.jpg`: Detail: lycra fabric, 4-layer adhesive coating, washable and reusable up to 40+ times
- Card slider photos (`assets/img/card/<key>.jpg`): bra1, bra3, bra4, bra2, bra5; first = full-length model


---

<!-- ===== docs/inventories/CSS-TOKENS.md ===== -->

# CSS design tokens (`site/assets/css/skims.css`, `:root`)

| token | value |
|---|---|
| `--ink` | `#2a2722` |
| `--ink-2` | `#2a2722` |
| `--ink-3` | `#625c52` |
| `--mute` | `#8a8378` |
| `--pearl` | `#faf8f4` |
| `--line` | `#e6e0d6` |
| `--tint` | `#f3efe7` |
| `--blush` | `#efe9de` |
| `--sand` | `#e6dfd2` |
| `--malai` | `#e8dfcf` |
| `--brown` | `#7b5e48` |
| `--sale` | `#b3261e` |
| `--font-display` | `'Barlow Condensed','Arial Narrow',sans-serif` |
| `--font-body` | `'Inter','Segoe UI',system-ui,sans-serif` |
| `--ink-1` | `#2a2722` |
| `--mauve` | `#8a8378` |
| `--line-1` | `#e6e0d6` |
| `--line-2` | `#d6cfc3` |
| `--blush-tint` | `#efe9de` |
| `--cream-0` | `#faf8f4` |
| `--cream-1` | `#f3efe7` |
| `--cream-2` | `#e6dfd2` |
| `--rosewood` | `#7b5e48` |
| `--rosewood-deep` | `#5f4635` |
| `--surface-page` | `#faf8f4` |
| `--surface-alt` | `#f3efe7` |
| `--surface-card` | `#faf8f4` |
| `--surface-promo` | `#f3efe7` |
| `--grad-warmth` | `#faf8f4` |
| `--grad-wordmark` | `#2d2a26` |
| `--r-sm` | `2px` |
| `--r-md` | `2px` |
| `--r-lg` | `2px` |
| `--r-xl` | `2px` |
| `--r-pill` | `2px` |
| `--shadow-rest` | `none` |
| `--shadow-lift` | `none` |
| `--shadow-overlay` | `0 12px 40px -18px rgba(0,0,0,.3)` |
| `--gap` | `88px` |
| `--pad` | `24px` |
| `--wrap` | `1440px` |
