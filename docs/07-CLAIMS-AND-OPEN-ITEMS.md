# Claims to verify, risks and open questions

Status 2 Dec 2026 (package v1.3). Nothing here is hidden on purpose: this is the list of everything we are **not** sure about. Each item says who decides. "Founder" = Faiz. "Dev" = Rahman bhai.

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
| C12 | B | **Home hero claims: "India's first comfort-led invisible bodywear" and "Medical-grade".** | Both are in the live hero text. | Left as the live text (v1.3 changed design only). | Founder: keep proof on file for both, or soften the wording. |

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
| D7 | B | **Home: every "New arrivals" card says "Sale".** When all four carry the tag, it singles nothing out. | Unchanged (live data). Founder: show the tag only on real markdowns? |
| D8 | C | **Home: cards show full listing titles** ("Strapless Backless Adhesive Bra for Women \| Stick-On Invisible Bra"), written for marketplace search. | Unchanged. A short display name (for example a metafield) would sit better four across. |
| D9 | B | **Home: the marketplace band is the last section** before the footer, so it points shoppers to other stores as they finish the page. | Unchanged, it is the saved order (D4). Founder: move it higher, or keep it last. |
| D10 | B | **Offer bar in Wine** (`#6A1228`, Pearl text, 11.4:1) on every page, so the PREPAID5 offer stands apart from the soft-black hero and the pearl header. The brand guide (rule 2) keeps bars neutral. | **v1.3** uses Wine. Founder: keep Wine, or go back to Pearl (delete the Wine block in the "v1.3: announcement bar" part of `skims.css`). |
| D11 | B | **Home hero on desktop: buttons instead of underlined links** (trial T1). "Shop now" filled in Cream, "How to wear it" outlined, category links in a thin frame. Easier to see as clickable; the founder chose underlined links. | Trial in `sk-home-try.css`. Founder: keep the trial or the underlined links. |
| D12 | B | **Header solid Pearl over the hero** (trial T2) instead of see-through with white icons at the top of the page. | Trial. Founder: solid or see-through. |
| D13 | B | **Collection labels on the photos** (trial T3): a flat soft-black strip at the bottom of each tile and a small 01 to 04. It covers the hem of each outfit; the founder chose outfit-first tiles with the label underneath. | Trial. Founder: labels on or under the photos. |
| D14 | B | **Short product names on cards** (trial T4, follows D8): the listing title cut at its first " \| " or " - ", without " for Women". | Trial on the home page only, done in the script. If yes: a short-name metafield used by the card snippet on every page. |
| D15 | B | **Newsletter band in Wine on the home page** (trial T5). With the offer bar (D10) and "Built for skin", that is three Wine areas on one page; the brand guide asks for one accent per screen. | Trial. Founder: Wine or Oat. If Wine, set the Google button inside it to `data-theme="dark"`. |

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
