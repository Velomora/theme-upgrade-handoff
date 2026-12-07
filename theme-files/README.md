# theme-files

The new look, separated for porting. See `docs/01-HANDOFF-FOR-DEVELOPER.md` sections 5 to 7.

| folder | what | port? |
|---|---|---|
| `css/` | `skims.css`, `sk-cards.css`, `sk-home.css` (home page only), `sk-pdp.css`, `sk-tools.css`: load in this order after the live CSS | yes |
| `js/` | `sk-enhance.js`, `sk-pdp.js`, `sk-cards.js` | yes (replace the preview's cart calls, see doc 01 section 7) |
| `fonts/` | Barlow Condensed 600 / 700 / 800 and Inter (latin), woff2, self-hosted | yes |
| `svg/` | logos, press / retailer / payment logos, icons, signature script. `velomora-wordmark.svg` is the logo (plum gradient is part of the artwork, never recolour) | these are the live files |
| `_preview-only/` | `skeleton.js` (localStorage cart + network stubs), `sk-layout.js` / `.css` (design-time section editor) | **no** |
| `live-reference/` | the live theme's own CSS / JS / fonts as they were on 1 Dec 2026, unchanged, for diffing | no (reference) |

Everything new is gated by `<body class="sk">`: remove the class and the live look returns.
