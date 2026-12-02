# Photo brief (original, 1 Dec 2026)

> **Note.** This brief was written **before** the AI stand-in photos existed. The slot counts (1,525 placeholders, 515 non-journal) are those of the first skeleton; the final design uses about 293 images (see `inventories/IMAGE-INVENTORY.csv`) and one product page lists its photos in `inventories/PRODUCT-DATA.md`. The look, casting and shot list still apply to the real shoot. `inventories/ORIGINAL-IMAGE-SLOTS.csv` is the original slot list. Section 7 of `02-BRAND-GUIDELINES.md` is the current direction, and `06-IMAGE-PROVENANCE.md` says what the AI stand-ins cover.

---


Nothing is shot yet. This brief turns the 1,525 placeholders in `IMAGE-SLOTS.csv` into one shoot. Brand rule: real products only, never AI-generated products. Studio-style, same look on every frame.

## Look (all product frames)
- One seamless warm-grey backdrop (test "greige" #E4E0DB to #D9D3CC), floor and wall merge. Flat, no props, no gradients.
- One large soft light high on one side, gentle fill. Skin keeps its texture, low saturation, warm neutral grade.
- Shoot 4:5 portrait with room around the subject so every frame also crops to 2:3 (cards), 5:6 (product gallery) and 1:1.
- Casting: three Indian models (fair-wheatish, wheatish-dusky, deep) and two bust sizes (B/C and D+). Print the model's size in the shot notes. Shade of the product matched to the skin.
- Nothing hand-held toward the camera. Nipples never visible: product in place or the arm / crop covers.

## What the skeleton needs (515 non-journal slots; journal articles reuse these)
| Where | Count | Ratio | What |
|---|---|---|---|
| Product gallery, 13 products | ~10 each | 4:5 | on-body front / side / back-arms-up, product alone, pack, macro, size and fit, shades |
| Product cards (home, collections, related) | ~60 | 4:5 (shown 2:3) + a second frame for hover | one clean on-body or ghost frame + one alternate |
| Home hero | 1 + loop | 16:9 and 9:16 | campaign image plus an 8 to 10 s muted loop of the product on body (`site/assets/video/hero-loop.mp4`, then rebuild) |
| Collection tiles (4) | 4 | 4:5 | one hero frame per range |
| Page heroes and split sections | ~20 | 2.3:1 and 4:5 | about, news, calculators |
| Product videos / reels | 54 slots | 9:16 | apply, wear test, before / after |

## Shot list (priority order)
1. Hero campaign, backless or deep-neck occasion outfit, three-quarter back view. Plus a tight crop for mobile.
2. Strapless adhesive bra on body: front, side, back with arms raised (the strap-free proof).
3. One-side-only before / after on one body.
4. Invisible proof: identical tight crops of a thin white tee, without vs with nipple covers. Repeat in a thin kurti and a satin blouse.
5. Outfit pairs (same model, same pose): bare product vs in the outfit. Backless, strapless, deep V, saree blouse with a deep back, lehenga choli.
6. Application sequence, 5 frames (clean skin, peel, place and lift, press edges, remove) plus one continuous 20 to 30 s vertical video.
7. Breast lift tape, 4 frames. Bunny Ups on body and overhead.
8. Nipple covers: shades in a diagonal line-up (light to deep), dome side + skin side, on three skin tones, rinse and reuse.
9. Double-sided tape in use (hands and fabric only).
10. Zip Sculpt shapewear, 6 frames per style: front, side, back, panel macro, fabric macro, second body. A "under a fitted dress" frame.
11. Pack and contents flat-lay, kit still-life on one flat colour.
12. Macro of the adhesive and the edge lying flat.

## Handing over
Name files `IMG-xxxx.jpg` (the id in `IMAGE-SLOTS.csv`) so a build can drop them into the right slot, 2000 px on the long edge, sRGB, JPEG 85. Hero loop: H.264 MP4, under 4 MB, no audio.
