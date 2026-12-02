# Visual preview pack (reference screenshots + the artifact prompt)

Made 2 Dec 2026 from the finished preview (package v1.2), real browser screenshots, JPEG. Purpose: give another Claude (or a person) the exact look of the design without running the preview or deploying it. Use with `PROMPT-live-preview-artifact.txt`, which turns them into an interactive, annotated artifact.

| file | size | what it shows | main components (see `../05-COMPONENT-MAP.md`) |
|---|---|---|---|
| `d01-home-top.jpg` | 1440 x 900 | home, first screen: announcement bar, transparent header over the hero, hero text, buttons, category links | header, hero (M5) |
| `d02-home-new-arrivals.jpg` | 1440 x 900 | home, "New arrivals" product grid | cards (M12) |
| `d03-collection-cards.jpg` | 1440 x 900 | collection page, filter toolbar, 4 cards across, first card hovered (arrows visible) | toolbar, cards (M12), arrows |
| `d05-product-top.jpg` | 1440 x 900 | product page top: stacked photo, SALE tag on the photo, title first, price, size chips, buttons | gallery (M16), buy box, Sale tag (M28) |
| `d06-product-buybox-tabs.jpg` | 1440 x 900 | product page, buy box scrolled to the end: assurance lines, the four tabs, how-to strip | tabs (M27) |
| `d07-quick-shop.jpg` | 1440 x 900 | quick shop panel opened from a card (button disabled until a size is chosen) | quick shop (`sk-qs`) |
| `d08-desktop-dropdown.jpg` | 1440 x 560 | header dropdown "Shapewear" with the photo tile | mega menu (M4) |
| `d09-cart-drawer.jpg` | 1440 x 900 | cart drawer with one item and "Complete the look" | drawer |
| `p01-home-top.jpg` | 390 x 844 | phone home, first screen | header, hero |
| `p02-collection-cards.jpg` | 390 x 844 | phone collection: 2 cards across, edge to edge, sticky toolbar | cards (M12) |
| `p03-product-top.jpg` | 390 x 844 | phone product page: slider, thumbnails, title, price | gallery, buy box |
| `p05-product-sticky-bar.jpg` | 390 x 844 | phone product page with the sticky bar (price, option chip, Add to cart) | sticky bar (M15) |
| `p06-option-sheet.jpg` | 390 x 844 | the option sheet opened from the sticky bar's chip | quick shop (bottom sheet) |
| `p07-burger-menu.jpg` | 390 x 844 | phone burger menu with the Shapewear group open (links left, photo tile right) | burger menu (M26) |

The photos in the screenshots are AI stand-ins (see `../06-IMAGE-PROVENANCE.md`).

**How to use the prompt:** open a new chat, attach these 14 JPEGs plus `docs/05-COMPONENT-MAP.md`, `docs/02-BRAND-GUIDELINES.md`, `docs/01-HANDOFF-FOR-DEVELOPER.md` and `docs/inventories/CSS-TOKENS.md` (18 files), then paste the contents of `PROMPT-live-preview-artifact.txt`. Publish the artifact and send its link to Rahman bhai. To remake the screenshots after a design change: start the preview and run `python -X utf8 build-scripts/make_visual_pack.py <output folder>` (from the original project layout, see `../08-QA-AND-TESTING.md`).
