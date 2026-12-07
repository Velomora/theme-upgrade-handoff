# Velomora redesign: developer handoff (for Rahman bhai)

Status date: 2 Dec 2026 (package v1.2; see `../CHANGELOG.md`). Written so that nothing needs to be guessed. If something here and the code disagree, the code in `preview-site/` and `theme-files/` wins, and please tell us.

---

## 0. In one page

- **What this is:** a finished design for the whole Velomora website (232 pages) as a *static, clickable preview*. It is the live Shopify theme's own markup (same `vm-*` class names, same text) with a new "Skims-style" look layered on top: warm ivory page, uppercase condensed headlines, square corners, full-length model photography, a photo slider on every product card, quick shop, a better cart drawer, restyled calculators.
- **What you do:** port the look onto the live Shopify theme. Almost all of it is **CSS** (6 files, load order in section 5). A small amount is **markup** (list in section 6) and **JavaScript** (4 files, section 7). The preview's own cart (`skeleton.js`) is a stand-in and must be replaced by Shopify's cart.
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
| 1 | `skims.css` (99 KB) | the look: tokens, type, buttons, header, footer, hero, home sections, collection grid, blog, forms | all |
| 2 | `sk-cards.css` (18 KB) | product card slider, colour dots, quick shop sheet, cart drawer items / recommendations, mobile shop toolbar | all |
| 2b | `sk-home.css` (12 KB) | **v1.3** home page polish: one section rhythm (88 px, 64 px on phones), tablet hero, card rows that line up, tile arrows, contrast and small-text fixes. Load it from the home template only, after `sk-cards.css` | home (`/`) |
| 2c | `sk-home-try.css` (8 KB) | **v1.3 trials, not decided** (`docs/07` D11 to D15): hero buttons on desktop, solid header over the hero, collection labels on the photos, the Wine newsletter band. Each block is switched on by a class on `<html>` from `sk-home-try.js`. Port only the blocks the founder keeps, into `sk-home.css` | home (`/`), preview only for now |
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
| M3 | footer | the three link columns become `<details class="sk-ftr-acc">` accordions on phones (open and inert on wider screens); giant real-colour wordmark; WhatsApp float tile steps aside near the footer. **v1.3:** in the brand column, WhatsApp and email become links, each on its own line. The address and ISO line move into the fine print row (`.vm-footer__legalrow.sk-ftr-reg`) with the same words. You can also do this in the footer Liquid | `skims.css`, `sk-enhance.js` |
| M4 | header dropdowns | six dropdowns get a photo tile (`a.sk-mega__tile`) next to the links (Shop all bras, Shapewear, Nipple covers, Boob tape, Kits, Resources). **v1.3:** each product link carries `data-sk-img` with its photo (in Liquid, the linked product's featured image); `sk-enhance.js` swaps it into the tile on hover or focus and underlines the item shown | `skims.css`, `sk-enhance.js`; images `mega-*.jpg` |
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
| M16 | product page gallery | extra slides cloned so a product can have more photos than the live gallery; counter `.sk-gcount` (**v1.4:** a square tag, 11 px); stacked vertical photos on desktop | `sk-pdp.css`, `sk-pdp.js` |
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
| M27 | product page (all 13) | **v1.2:** the four accordions of `.vm-accordion` (Product two-liner, Product description, Fabric & specs, How to use) become Skims-style **tabs** (v1.2: a filled Oat band, active tab Pearl with a 3 px ink top bar; **v1.4:** plain text tabs on one hairline, the open tab ink with a 2 px ink rule under it, no band or dividers): `sk-pdp.js` builds `div.sk-tabs > div.sk-tabs__list[role=tablist] > button.sk-tabs__tab[role=tab]` and moves each `.vm-accordion__body` out of its `<details>` as `.sk-tabs__panel[role=tabpanel]`; the `<details>` are hidden (`.vm-accordion.sk-tabs-on > details`). Titles and bodies are the live text; arrow keys move between tabs; the tab row scrolls sideways on phones. Without JS the original accordions still work | `sk-pdp.css` ("tabs"), `sk-pdp.js` |
| M28 | product page buy box | **v1.2:** title first: `div.vm-buy__badges` ("Sale") moves from above the title to the top-left of the first photo (`.vm-gallery__stage > .vm-buy__badges`, 9 px caps; **v1.4:** 11 px); buy box top padding 16 px | `sk-pdp.css`, `build.py` |
| M29 | every product card's quick-add button | **v1.3:** the icon-only `.vm-pcard__add button` needs a name screen readers can say: `aria-label="Add to bag: {{ product.title | escape }}"`. The preview adds it from `sk-cards.js`; once the card snippet has it, that JS block can go | `sk-cards.js` |
| M31 | product page images | **v1.4:** the first gallery photo is fetched first (`fetchpriority="high"`, never lazy); every other image below the header gets `loading="lazy" decoding="async"` except the payment icons on Buy now; the six desktop dropdown photos are lazy on every page. In Liquid this is `image_tag` with `loading: 'eager', fetchpriority: 'high'` on the first media and `loading: 'lazy'` elsewhere, plus `widths` and `sizes` so phones get a smaller file (see `docs/05`, D) | `build.py` (`pdp_image_loading`) |
| M30 | announcement bar offer code | **v1.3:** optional. The preview turns the code in the bar's `<strong>` into `<button class="sk-code">` with a copy icon (`offerCode()` in `sk-enhance.js`), so the section's text setting stays as it is. To render it in Liquid instead, output the same button and drop that JS block. **v1.4:** `offerCode()` also takes the code in the product page's PREPAID5 line (`.vm-buy__prepaid > span`) and keeps the words before and after it as plain text; styled in `sk-pdp.css` (Wine) | `sk-enhance.js`, `sk-pdp.css` |

---

## 7. JavaScript

| file | does | production? |
|---|---|---|
| `sk-enhance.js` | footer accordions, footer contact links and fine print, hero loop controls, marketplace slider, review slider, story count-up, header top state, gallery progress bar, sticky-bar option chip (opens the option sheet) | yes (port) |
| `sk-home-try.js` | **v1.3 trials:** sets the `try-*` classes on `<html>` (`?try=off` or `?try=hero,news` in the address picks them) and shortens card names for trial T4 | **No.** Preview switch. If T4 is kept, use a short-name metafield in the card snippet instead |
| `sk-pdp.js` | gallery counter + stacked-photo logic, sticky bar show / hide, "Features of" video entrance, **v1.2: builds the tabs from the accordions** (v1.1: the old Buy now handler is gone); **v1.4:** the WhatsApp tile steps aside while the page scrolls down | yes (port) |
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

Mobile specifics worth knowing: collection filter chips are one sticky 52px line (chips scroll sideways, sort box at right); the product gallery is a swipe slider with a tiny counter pill top-right; the header is burger left, logo centred, three 28px icons tight at the right (v1.3: each with a taller invisible tap area, see `05` Header).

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
