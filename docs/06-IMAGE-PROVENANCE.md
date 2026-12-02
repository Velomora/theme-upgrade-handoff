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
