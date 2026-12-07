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
- [ ] Dropdowns open on hover (desktop) and are reachable from the keyboard; photo tile shows. The name whose photo shows is underlined. Pointing at or tabbing to another product swaps the photo and caption, and the first comes back on close.
- [ ] Announcement bar shows the offer line (no countdown). Tapping the code copies it and shows a tick; the bar is Wine with Pearl text on every page.
- [ ] Footer: three accordions on phones (tap opens), open lists on wider screens; giant wordmark in real colour; the WhatsApp tile steps aside near the footer; WhatsApp and email in the brand column are links that open WhatsApp and the mail app; the address and ISO line sit in the fine print above the copyright line.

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
- [ ] Desktop: photos stacked, scroll down through them; the square counter follows (12 px inside the first photo, level with the Sale tag); buy box pinned beside them and scrolls inside itself; **first colour swatch ring not clipped**.
- [ ] Phone: swipeable slider with a small square counter; thumbnails.
- [ ] Trust tags show on every product except tape and shapewear.
- [ ] Sticky bar: shows only after the buy buttons leave; one button "Add to cart" (no Buy now); the chip beside it shows the chosen size / colour and opens the option sheet; choosing there and adding works; on a 320 px phone price + chip + button fit on one line.
- [ ] Sections in the saved order; video, reviews, press (11 logos), FAQ, marketplace band.
- [ ] v1.4: in the buy box only the size chips, Add to cart, Buy now and the PREPAID5 code chip have frames; the PREPAID5 line is Wine and tapping the code copies it (a tick shows); the tabs are text on one hairline with a 2 px ink rule under the open one. The WhatsApp tile slides away while you scroll down and comes back when you scroll up; in DevTools (Network, Img) only the first photo and the first screen load at first, the rest as you scroll; "Popular this week" prices and ratings line up across the row; the review page buttons fit on one row on a phone.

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
