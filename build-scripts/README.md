# build-scripts

The Python that produced `preview-site/` from the live pages, plus the tests. **You do not need any of this to port the design**; it is the audit trail and the way to regenerate or test the preview.

- `raw/` : the 232 live pages saved read-only on 1 Dec 2026 (`fetch.py`). `build.py` reads them.
- `build.py` : keeps the live markup and class names, applies the changes M1 to M25 (`docs/01`, section 6), writes the site. Product data is in `products.json`; the founder's saved section order in `section_order.json`; review data in `reviews_home.json` / `reviews_page.json`. Constants to know: `GALLERY_SETS` (product page photos), `CARD_IMAGES` / `CARD_SETS` / `COLOUR_SETS` / `DEFAULT_COLOUR` (cards), `PDP_ORDER`, `LAYOUT_EDITOR` (False).
- Tests: `pdp_sweep.py`, `pdp_test.py`, `cards_test.py`, `crawl_check.py`, `swatch_clip.py`, `contentcheck.py`, `page_sheet.py`, `audit.py` (see `docs/08-QA-AND-TESTING.md`). Run them through `make_workspace.py` at the package root.
- `make_handoff_inventory.py`, `make_class_index.py`, `assemble_handoff.py` : made the inventories and this package.
- `neutral.py`, `warm.py`, `v1-soft-look/`, `v2-skims-cool/`, `v3-warm-pink/` : earlier looks (v3 is the rejected pink version). Kept for history only.
- Install: `pip install -r requirements.txt` then `playwright install chrome` (the scripts start Google Chrome with `channel="chrome"`; skip if Chrome is installed).
- Some image scripts under `image-generation/` point at the founder's computer (`C:/Users/HP/Downloads/...`); the inputs they need are copied into `image-generation/refs/`.
