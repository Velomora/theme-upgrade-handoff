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
