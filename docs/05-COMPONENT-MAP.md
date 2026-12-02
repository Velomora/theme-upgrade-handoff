# Component map

Status 2 Dec 2026 (package v1.3). For each part of the design: where it is, which markup it needs, which CSS block and JS function make it work, and what to do when porting to Shopify. Read with `01-HANDOFF-FOR-DEVELOPER.md` (markup change list M1 to M25 and CSS order) and `inventories/SK-CLASS-INDEX.md` (every new `sk-*` class with the files that use it, and the number of pages that carry it).

Conventions: **CSS block** = the comment heading you can search for in the file. `vm-*` = live theme class (unchanged). `sk-*` = new. Everything is gated by `body.sk`.

Script load order on every page (preview): `velomora.js` (live), `skeleton.js` (preview only), `sk-enhance.js`, `sk-cards.js`, `sk-pdp.js` (product pages). In `sk-cards.js` the function `window.skQuickAdd` replaces the older one in `sk-enhance.js`, so the `sk-quick*` code and CSS (the first quick-add panel) is **dead code**; do not port it.

---

## A. Global

| component | markup (root) | CSS block (file) | JS | behaviour and states | port note |
|---|---|---|---|---|---|
| Tokens, base type, buttons | `:root` variables; `.vm-btn` | "base", "buttons: square, small, tracked" (`skims.css`); tokens in `inventories/CSS-TOKENS.md` | none | Barlow Condensed headlines, Inter text; square buttons 48 px, 12 px tracked caps; primary = Ink fill, secondary = outline, ghost = underlined | `--blush`, `--rosewood`, `--malai`, `--mauve` hold warm neutrals; do not "fix" them to pink |
| Announcement bar | `.vm-announcement` (live), `.sk-code` | "announcement + header"; "v1.3: announcement bar" | `sk-enhance.js` (**v1.3:** `offerCode()`) | offer text only; the countdown is removed (M2). **v1.3:** 34 px bar in Wine with Pearl text on every page (open item D10), and the code is a square chip that copies on tap | delete the timer markup or hide it; the chip is M30 |
| Header | `.vm-header`, `.vm-header__actions`, `.vm-header__burger`, `.vm-header__cart`, `.vm-iconbtn--md` | "announcement + header"; "Header v2" (nav centred, bigger logo, transparent over the hero until scroll); "Mobile header v3"; narrow-phone steps in "Responsive v2" | `sk-enhance.js` adds `sk-top` to `<body>` while the page is at the top (hero state) | desktop 30 px logo; at 1280 px and below a burger; actions 28 px wide, 4 px gap on phones, 26 px / 3 px under 360 px; logo shrinks to 15 px at 310 px | most visible regression risk: test at 310, 360, 390 |
| Mega menu tiles | `a.sk-mega__tile > img.sk-mega__img` inside the six dropdowns | "Header dropdown photos, footer v3" | none | photo tile (4:5, `mega-*.jpg`) beside the links | needs a metaobject or section settings for six images |
| Burger menu (below 1280 px) | `#VmMobileMenu.vm-header__mobile` > `a` rows and `details.sk-mnav` > `summary` + `div.sk-mnav__body` (links + `a.sk-mega__tile`) | "burger menu v2 (phones and tablets)" (`skims.css`, end of file) | the live `data-vm-burger` toggle in `velomora.js` (adds `.is-open`) | uppercase tracked 13 px rows, 56 px high, hairlines; opened group = links left, 4:5 photo tile right (132 px, 190 px from 600 px width) with an uppercase caption; full-height scrolling panel; a scrim dims the page (`body:has(.is-open)::after`) | the wrapper div exists because `<details>` ignores `display:grid` in older browsers |
| Footer | `.sk-ftr-acc` (details), giant wordmark (`velomora-logo-footer.svg`), `.sk-note` | "footer: white, short"; "Header dropdown photos, footer v3"; "v1.3: footer newsletter band and columns" | `sk-enhance.js` (accordion open on wide screens) | accordions on phones, open and inert on wide screens; WhatsApp tile steps aside near the footer | the wordmark file stays in its own plum gradient (`#4D3132` to `#836969`); CSS must not recolour it (the header turns it white only over the hero photo) |
| WhatsApp tile | live widget | "WhatsApp tile: soft black with a cream glyph" | `sk-enhance.js` (**v1.3:** hides from the top of the footer, class `sk-ftr-in`) | soft black tile, cream glyph, thin cream ring on dark bands, wine on hover | CSS, plus the footer observer in `sk-enhance.js` |
| Scroll reveal | `[data-sk-reveal]` | "misc" | `skeleton.js` (preview) | quiet fade-up, off for reduced motion | optional; if you port, put it in `sk-enhance.js` |

## B. Home

| component | markup | CSS block | JS | behaviour | port note |
|---|---|---|---|---|---|
| Hero | `.vm-hero.sk-hero-real`, `video.sk-hero-video`, `.sk-hero-pause`, `.sk-hero-vid` | "hero: full-bleed photo..."; "Hero v2: fills the first screen so the whole model fits"; "Mobile header v3 + hero dock" | `sk-enhance.js` (loop controls) | photo fills the first screen with headroom above her head; copy bottom-left; two buttons + four category links form one block ("dock") with hover / tap animation; optional 8 to 10 s muted loop with pause button, poster when no file | the video file does not exist yet |
| Collection tiles | `.vm-collections` tiles, each with a second `img.sk-outfit` | "collection tiles: photo, label underneath" | none | outfit photo by default, product photo on hover (desktop) / slow crossfade (phone) | 4 tiles x 2 images |
| Signature ("Built for skin") | `.sk-outline` spans in the title | "Built for skin v2: wine canvas, photo and panel in one tone" | none | wine canvas because the garment in the photo is wine-adjacent; **re-pick colour when the real photo arrives** | the one place wine is used on the home page |
| Steps ("How to wear it right") | `.sk-step-media` + `.sk-step-real` in each `.vm-steps__card` | "How to wear it right: photographed steps" | none | white canvas, numerals on the photos, hairline from the first dot to the last card's right edge (**v1.3:** it used to stop at the third dot) | 3 photos |
| Band | `.vm-band` | "band: full-bleed split" | none | full-bleed split photo / text | 1 photo |
| Reviews slider | `[data-sk-rev]`, `.sk-rev__track`, `.sk-rev__card`, `.sk-rev__arrows`, `.sk-rev__bar` | "Reviews: real photo reviews in a slider (home)" | `sk-enhance.js` (arrows, progress bar, drag, gentle autoplay) | 9 real photo reviews (`rev-*.jpg`), "View all reviews" to `/pages/reviews` | **feed from Judge.me, not from the static list** |
| Story ("Made with love") | `.sk-story-real`, `.sk-story__q`, `.sk-story__c`, `.sk-outline` | "Made with love: a bold statement on soft black" | `sk-enhance.js` (count-up once) | soft black closing dark moment before the pale footer | numbers are the live numbers |
| Marketplace band | `.vm-logostrip--band.sk-mkt-real`, `.sk-mkt-media`, `.sk-mkt-win`, `.sk-mkt-wintrack` | "marketplace band v3 / v4" | `sk-enhance.js` | photo-led band; logos slide endlessly through one fixed cream window; a logo shows its real brand colour inside the window | also on product pages (compact, no photo) |
| Trust strip | `.vm-trust` | "trust strip: one hairline row" | none | one hairline row | live content |

**v1.3, home only:** `sk-home.css` loads after `sk-cards.css` on the home page. Its numbered comment headings (1 to 12) cover the section rhythm (each `.shopify-section` wrapper gives 88 px, 64 px on phones, and the sections add no margin or padding of their own), the panel headline size, the tablet hero, card rows, the "Built for skin" phone rows, tile arrows, the band subline, the story colon, the trust strip (contrast, and a gapless 2 x 2 grid below 990 px), phone text sizes and the marketplace band (as tall as its photo, logo tiles cropped to their middle 45 %, touching the trust strip above and the footer below while it is the last section). Port it as one file loaded from the home template.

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
