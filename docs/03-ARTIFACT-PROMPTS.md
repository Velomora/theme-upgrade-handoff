# Prompts for the shareable artifact pages

Status 2 Dec 2026 (package v1.2). Four ready-to-paste prompts (the fourth makes a visual preview of the website itself). Each one makes a single self-contained web page (a Claude artifact) that can be published and shared as a link:

1. **Developer Handoff Hub**: for Rahman bhai. Everything he needs to port the redesign, in one searchable page.
2. **Brand Guidelines**: for the whole team, agents and freelancers.
3. **Social Media Kit**: an interactive post maker and caption checker that bakes the brand rules in.

## How to use (5 steps)

1. **Put the zip somewhere with a link.** Upload `Velomora-Handoff-Package.zip` to Google Drive (share: "anyone with the link can view") or any file host. Copy that link: it is `{{ZIP_URL}}` below.
2. **The website preview is already online:** https://velomora-redesign-preview.vercel.app (Vercel, public, `noindex`; deployed from `preview-site/`). That is `{{PREVIEW_URL}}` below. If you skip this, leave it as "run `python serve_preview.py`" (the prompts cover that).
3. Open Claude (claude.ai) in a **new chat**. **Attach the files** listed under the prompt. Attachments matter: the prompts tell Claude to copy tables from them exactly.
4. Paste the prompt. Replace `{{ZIP_URL}}`, `{{PREVIEW_URL}}` and `{{CONTACT}}` first.
5. When the artifact appears: check it against the "Done when" list at the end of the prompt, ask for fixes in the same chat (section 4 of this file has fix-it lines), then **Publish** and copy the link.

Why attachments, not just text: the tables (23 markup changes, 232 pages, 293 images, 13 products) are too long to paste. Each prompt says: *if a file is not attached, show "attach <file name>" in that place instead of inventing content.* That rule stops made-up data.

---

## 1. Prompt: Developer Handoff Hub

**Attach:** `CHANGELOG.md`, `docs/01-HANDOFF-FOR-DEVELOPER.md`, `docs/02-BRAND-GUIDELINES.md`, `docs/05-COMPONENT-MAP.md`, `docs/06-IMAGE-PROVENANCE.md`, `docs/07-CLAIMS-AND-OPEN-ITEMS.md`, `docs/08-QA-AND-TESTING.md`, `docs/inventories/PAGE-INVENTORY.csv`, `docs/inventories/IMAGE-INVENTORY.csv`, `docs/inventories/PRODUCT-DATA.md`, `docs/inventories/CSS-TOKENS.md`, `docs/inventories/SK-CLASS-INDEX.md`, and `theme-files/svg/velomora-wordmark.svg`.

~~~~text
You are building ONE self-contained, single-file HTML page (a Claude artifact) called "Velomora redesign: developer handoff". It is for a Shopify developer (Rahman bhai) who must port a finished website design onto the live Velomora Shopify theme. He should be able to do the whole job from this page without asking anyone anything. Attached files are the source of truth. COPY from them; do not summarise away rows, do not invent.

RULES FOR CONTENT
- Every table in the attached files must appear in full (all rows). Where I say "transcribe", copy the rows exactly (file names, class names, numbers, hex codes, URLs).
- If a file I mention is not attached, show a clear box "Data missing: attach <file name>" in that place. Never invent data.
- Plain English, short sentences, no jargon without a one-line explanation. The reader may not be a native English speaker.
- Links: Download package = {{ZIP_URL}}. Open the website preview = {{PREVIEW_URL}} (if it still says the placeholder, show "Run: python serve_preview.py, then open http://localhost:4361"). Contact the founder = {{CONTACT}}.

PAGE STRUCTURE (left sticky navigation on desktop; a "Jump to" select on mobile; each section has an anchor)
0. Hero strip: title, one-sentence summary ("a finished 232-page design as a clickable preview; port the CSS, a little markup and four JS files onto the live Shopify theme"), two buttons (Download package, Open preview), a line "Package v1.2, 2 Dec 2026". Directly under it a "What is new in v1.1" box transcribed from the attached CHANGELOG.md (if the file is not attached, show "Data missing: attach CHANGELOG.md").
1. Start here: "5 things to know" (from section 0 of 01-HANDOFF-FOR-DEVELOPER.md) and the 6-step rollout from section 15 as a checklist with tick boxes (state in memory only; do not use localStorage).
2. Package map: the folder tree from section 1 as a styled tree, each folder with a one-line meaning.
3. Run the preview: the commands from section 3 in copyable code blocks (copy button on each).
4. CSS to port: transcribe the table in section 5 (order matters, so number the rows and show the file sizes and which pages load them). Then the "specificity gotchas" as four small warning cards. Then the design tokens table from CSS-TOKENS.md with a colour chip next to every colour value.
5. Markup changes: transcribe M1 to M28 from section 6 as a filterable table (filter chips: all / every page / home / product / cart / tools / blog; text search). Each row expandable.
6. JavaScript: the table from section 7, with the badges "port" and "preview only" (red). Below it "What to replace when porting sk-cards.js" as a numbered list.
7. Components: transcribe the tables of 05-COMPONENT-MAP.md (A to H) as accordions, one per group. Add a search box that searches component names, class names and file names. Add a second tab "Class index" with SK-CLASS-INDEX.md as a searchable table.
8. Pages: all 232 rows of PAGE-INVENTORY.csv as a virtualised or paginated table (50 per page) with type filter chips, text search and a row count. Show the by-type counts on top (1 home, 8 collections, 13 product, 5 tool, 5 info, 4 policy, cart, 11 blog list, 184 articles).
9. Products: 13 cards from PRODUCT-DATA.md (title, URL, price and MRP, options, number of photos, file names of product-page photos as a small list with their alt texts).
10. Keep as the live site: the list in section 12 of 01-HANDOFF-FOR-DEVELOPER.md as a red-bordered panel titled "Do NOT rebuild these. Keep exactly as live."
11. Images and AI: a clear yellow warning box with the key facts from 06-IMAGE-PROVENANCE.md (all model and product photos are AI-generated stand-ins; real = review photos, logos, icons; founder's rule: real products only). Then the provenance table, the replace-a-photo steps, and IMAGE-INVENTORY.csv as a searchable, paginated table.
12. QA: the scripts table and the manual checklist from 08-QA-AND-TESTING.md (checkable boxes).
13. Open items: transcribe every row of 07-CLAIMS-AND-OPEN-ITEMS.md with a filter on priority A / B / C and a column for who decides. Show the count of A items in the nav badge.
14. Brand rules, short: the 12 rules of 00-AGENT-BRIEF.md (if attached) or the colour and font tables of 02-BRAND-GUIDELINES.md, with copy-hex buttons.
15. Footer: "Questions: {{CONTACT}}". "The founder decides all colour, copy and photo questions."

DESIGN (the page itself must follow the Velomora brand)
- Page background Pearl #FAF8F4; alternate bands Oat #F3EFE7; panels Stone #E6DFD2; text Ink #2A2722; secondary text #625C52; hairlines #E6E0D6; accent Walnut #7B5E48 only for tiny labels; warnings: yellow-beige #F3E9C8 with ink text; "do not rebuild" panel: border #B3261E 1px with #B3261E title text.
- NO pink, peach, blush, rose; NO gradients; NO box shadows; NO rounded corners (0 to 2px); 1px hairline borders. No emoji.
- Fonts from Google Fonts: Barlow Condensed (600, 700, 800) for headings: UPPERCASE, line-height 0.98, letter-spacing 0.02em; Inter (400 to 700) for everything else; body 15px/1.6. Eyebrow labels: Inter 600 11px, uppercase, letter-spacing 0.16em, Walnut. Buttons: Inter 600 12px uppercase tracking 0.1em, 48px high, square; primary = Ink fill with white text.
- Logo: inline the attached velomora-wordmark.svg exactly as given (do not retype the name in a font, do not recolour it). Height 28px in the top bar.
- Code blocks: #FFFFFF background, 1px hairline, monospace 13px, a "Copy" button.
- Responsive from 360px to 1600px; no horizontal page scroll; tables scroll inside their own box on small screens. Print stylesheet: hide navigation, show all accordions open.
- Accessibility: real headings, keyboard-operable accordions, visible focus ring 2px Ink, colour contrast at least 4.5:1 for body text.
- No external requests except Google Fonts. No tracking. Do not use localStorage or sessionStorage.

DONE WHEN
- Counts match: 28 markup rows (M1 to M28), 232 page rows, 293 image rows, 13 product cards, every open-item row of file 07, every component row of file 05.
- Search works in sections 5, 7, 8, 11 and 13.
- Nothing in the page is invented; missing files show the "Data missing" box.
- It looks like the Velomora website: Pearl page, condensed uppercase headings, square corners, no pink, no gradient.
~~~~

---

## 2. Prompt: Brand Guidelines

**Attach:** `docs/02-BRAND-GUIDELINES.md`, `docs/00-AGENT-BRIEF.md`, `docs/inventories/CSS-TOKENS.md`, `theme-files/svg/velomora-wordmark.svg`. (No photos needed.)

~~~~text
You are building ONE self-contained, single-file HTML page (a Claude artifact): "Velomora brand guidelines v1.0". Audience: designers, social-media editors, ad people, freelancers and AI agents who make anything with the Velomora name. Source of truth: the attached 02-BRAND-GUIDELINES.md and 00-AGENT-BRIEF.md. Copy their facts exactly (hex codes, sizes, rules). If a file is not attached, show "Data missing: attach <file>" instead of inventing.

SECTIONS (sticky side navigation; anchors)
1. Brand in one minute: what Velomora is, the four promises (Skin-safe, Climate-tested, Tones that match, Honestly priced), the four lines ("Held by nothing. Owned by you." / "Everything invisible." / "Built for skin, not just outfits." / "Dress with purpose, walk with confidence."), who she is.
2. Voice: do and don't, as two columns. Include the never-list (skin-lightening, medical claims, "waterproof", body shaming, fake urgency, fake quotes).
3. Logo: show the attached wordmark inline on Pearl and (using CSS filter brightness(0) invert(1)) white on a Soft black panel; rules; clear-space diagram drawn with CSS (height of the V on all sides); minimum sizes. Wordmark colours are part of the artwork (plum #4D3132 to #836969): never recolour it, never retype it.
4. Colour: swatch cards for every colour in the guideline's palette table, each with name, hex, role, a "Copy hex" button, and the WCAG contrast figures from the contrast table (computed in JS from the hex values and compared with the table). Group: page and panels / text / accents / dark / price / product shade dots / logo. Then the six rules (no pink etc.) as numbered cards, with two small "right" and "wrong" example tiles drawn in CSS (wrong = a pink block, a gradient strip, stacked coloured blocks). Then a "colour follows the photo" explainer: a row of 4 tiles garment -> section colour (beige -> Greige #D8D0C8, black -> Soft black #2A2829, wine -> Wine #6A1228, ivory -> Oat #F3EFE7) using flat grey-beige placeholder shapes for the garment (no images).
5. Typography: live specimens loaded from Google Fonts: Barlow Condensed 800 uppercase headline "HELD BY NOTHING. OWNED BY YOU." and Inter body sample; a spec table (role, font, weight, size, case, tracking, line-height) transcribed from the guideline; the Devanagari suggestion (Noto Sans Devanagari) with a short Hindi specimen line labelled "specimen only, not brand copy"; the substitute list.
6. Layout and UI: working examples built with CSS: primary, secondary, tertiary buttons, an input, a product-card skeleton (4:5 frame, colour dots, name, price, MRP strike-through, red "34% off"), square corners, hairlines, spacing numbers (24 / 16 page padding, 88 / 64 section gap, 1440 max).
7. Photography: the direction as short rule cards (studio, light, models and poses, what to show, what never). Use flat Greige 4:5 placeholders with captions instead of photographs. A "variety" matrix (skin tones x sizes x bust sizes).
8. AI images: the nine rules from the guideline as a checklist, with the warning that the filter-blocked shots must be shot for real.
9. Social media: (a) formats table; (b) two scaled diagrams drawn in CSS: 1080x1350 feed and 1080x1920 story with the safe zones shaded (top 250 px, bottom 340 px, 64 px side margins); (c) the background-system table as a visual grid: each row shows a small post mock (flat background colour, Barlow Condensed headline "BACKLESS CHOLI?", Inter support line) in the right colours; (d) type on posts; (e) the seven post templates; (f) caption rules; (g) rhythm and consistency.
10. Marketplaces: the locked listing palette shown as chips with an amber note "Open question for the founder: unify with the web palette?". Include the portal rules listed.
11. Packaging and print.
12. Before anything goes out: the checklist, interactive tick boxes in memory only.
13. Download and contact: package link {{ZIP_URL}}, contact {{CONTACT}}.

DESIGN OF THE PAGE: follow the brand exactly. Pearl #FAF8F4 page, Oat #F3EFE7 alternate bands, Stone #E6DFD2 panels, Ink #2A2722 text, #625C52 secondary, hairlines #E6E0D6, Walnut #7B5E48 for tiny labels, Wine #6A1228 only on the colour-follows-the-photo wine tile and the size-chart key number example. NO pink, peach, blush, rose; NO gradients (the logo artwork excepted); NO shadows; corners 0 to 2px. Headings Barlow Condensed 800 uppercase, line-height 0.98, tracking 0.02em; everything else Inter 15px/1.6; labels Inter 600 11px uppercase tracking 0.16em; buttons 12px uppercase tracking 0.1em, 48px, square. No emoji. Responsive 360 to 1600 px; print stylesheet. Only external request: Google Fonts. Do not use localStorage.

DONE WHEN: every colour in the guideline appears as a copyable swatch with correct hex and computed contrast; both format diagrams are to scale (4:5 and 9:16) with the safe zones; the background-system grid shows six post mocks with legible text; nothing pink or gradient anywhere on the page; no invented facts.
~~~~

---

## 3. Prompt: Social Media Kit (interactive)

**Attach:** `docs/02-BRAND-GUIDELINES.md` (section 9 is the main source), `docs/00-AGENT-BRIEF.md`, `theme-files/svg/velomora-wordmark.svg`.

~~~~text
You are building ONE self-contained, single-file HTML page (a Claude artifact): "Velomora social media kit". It is a small tool for the social-media team and AI agents. Source of truth: the attached 02-BRAND-GUIDELINES.md (section 9 and the colour and type sections) and 00-AGENT-BRIEF.md. If a file is not attached, show "Data missing: attach <file>". Do not invent brand facts.

THREE TABS

TAB 1: POST MAKER
- Controls: format (Feed post 1080x1350 | Story or Reel 1080x1920), garment colour (Beige / nude, Ivory or white, Black, Wine or maroon, Brown or caramel, Education / size chart), headline text (default "BACKLESS CHOLI?"), support line (default "The lift tape that disappears under it."), tiny label (optional, default "VELOMORA"); show a small note "placeholder text, not approved copy" next to the defaults, wordmark position (none, bottom centre), text alignment (left or centred), "Show safe zones" toggle, "Show photo area" toggle.
- Colour logic, exactly as in section 9.2 of the guideline: Beige -> background Greige #D8D0C8, text Ink #2A2722; Ivory -> Oat #F3EFE7, Ink, label Walnut #7B5E48; Black -> Soft black #2A2829, text Pearl #FAF8F4; Wine -> Wine #6A1228, text Pearl; Brown -> Stone #E6DFD2, Ink, label Walnut; Education -> Pearl #FAF8F4, Ink, key number in Wine. Flat colour only.
- Preview: a scaled mock of the post (keep the exact ratio) with a flat Greige-toned "photo" placeholder block (labelled "Model photo, full length") and the text in the right place: headline Barlow Condensed 800 UPPERCASE, line-height 0.98, tracking 0.02em (80 to 140 px on the 1080 canvas, auto-fit to 2 to 6 words), support line Inter 500 (28 to 34 px), tiny label Inter 600 22 px tracking 0.16em uppercase, 64 px margins. Safe zones: for stories shade the top 250 px and the bottom 340 px; for all formats outline the 64 px margin.
- Live checks beside the preview: contrast ratio of text on background computed in JS (show pass or fail for 4.5:1), headline word count (2 to 6), margin respected, "max two colours plus the photo" (always true here), wordmark shown only once.
- Buttons: "Copy spec" (copies a plain-text spec: size, background hex, text hex, fonts, sizes, positions, safe zones, wordmark rule) and "Download PNG" (draw the mock on a canvas at full size; if fonts are not ready, wait for document.fonts.ready; if downloading is not possible in this environment, hide the button).
- Inline the attached velomora-wordmark.svg for the wordmark (white via CSS filter brightness(0) invert(1) on dark backgrounds; as given on light backgrounds). Never retype or recolour it.

TAB 2: CAPTION CHECKER
- A textarea. Live checks, each with a pass or warn and a short reason:
  1) First line (before the first line break) is at most 125 characters and contains the hook (show the first line highlighted as "what shows before '...more'").
  2) Banned or risky words, case-insensitive: waterproof, fair, fairness, whitening, skin lightening, skin-lightening, glow like, cure, treat, medical-grade claims beyond the product copy (warn), 100% invisible, guaranteed, limited stock, hurry, last chance (fake urgency), "only 2 left".
  3) Em dash or en dash characters (warn: use a comma or a hyphen).
  4) Emoji count: more than 1 is a warn.
  5) Hashtags: 3 to 5 is ideal; warn outside this range.
  6) Exclamation marks: more than 1 is a warn.
  7) A clear action is present (shop link in bio, WhatsApp, size calculator, see more): warn if none of those words appear.
  8) Mentions of shade or size when the post names a product (warn only; explain).
  9) AI-image reminder: a checkbox "This post uses an AI-generated image" -> shows "Turn the platform's AI label ON; never present it as a customer".
- A "good caption pattern" box from the guideline (hook, 2 to 4 short lines, one action, 3 to 5 hashtags) and three example captions written in the brand voice (calm, plain, specific; Indian outfit context; no slang), each labelled "Example only, not approved copy". Provide the examples in English with a short Hinglish variant for each.

TAB 3: RULES AND GRID
- The background-system table from section 9.2 shown as six clickable swatches (clicking sets Tab 1).
- The seven post templates from section 9.4 as cards.
- A 3x3 grid planner: nine squares (4:5), each assignable one of "Full-length photo", "Education card", "Still / proof", "Quote from a real review"; a warning when two coloured-background posts that are not the same garment story sit side by side, and when there are more than 3 coloured backgrounds in the 9.
- A "Brand rules in 12 lines" panel from 00-AGENT-BRIEF.md.

DESIGN (the page must follow the brand): Pearl #FAF8F4 page, Oat #F3EFE7 bands, Stone #E6DFD2 panels, Ink #2A2722 text, hairlines #E6E0D6, Walnut #7B5E48 for tiny labels, sale/danger text #B3261E only for warnings. NO pink, peach, blush, rose; NO gradients (the logo artwork excepted); NO shadows; corners 0 to 2px. Headings Barlow Condensed 800 uppercase; body Inter 15px/1.6; labels Inter 600 11px uppercase tracking 0.16em; buttons 12px uppercase tracking 0.1em, 48px, square, primary Ink fill. No emoji in the interface. Responsive 360 to 1600px. Only external request: Google Fonts (Barlow Condensed, Inter). Do not use localStorage.

DONE WHEN: all six colour presets give exactly the hex values above; changing the format keeps the exact ratio; the contrast number updates live and matches a manual calculation; safe zones show on story; the caption checker flags "waterproof" and "fair skin" and em dashes; the grid planner warns on adjacent coloured posts; nothing pink or gradient.
~~~~

---

## 4. Prompt: Live visual preview (the website itself, without Vercel)

Use this when Rahman bhai (or his Claude) should **see** the design instead of running `python serve_preview.py` or opening a Vercel link. The artifact is an interactive, annotated mock of the design (Desktop / Tablet / Phone switch, Annotate mode with class names, M numbers and files, a Spec panel, and the spec as JSON inside the page).

- **Prompt:** the full text is in `docs/visual-preview/PROMPT-live-preview-artifact.txt` (copy all of it).
- **Attach (18 files):** the 14 screenshots in `docs/visual-preview/` (`d01` to `d09`, `p01` to `p07`; list and meaning in that folder's `README.md`), plus `docs/05-COMPONENT-MAP.md`, `docs/02-BRAND-GUIDELINES.md`, `docs/01-HANDOFF-FOR-DEVELOPER.md`, `docs/inventories/CSS-TOKENS.md`.
- Photos in the artifact are flat tonal placeholders (an artifact cannot carry the real photos); the screenshots are the visual truth, the artifact carries the structure, numbers and behaviour. For the real thing, use the zip and `python serve_preview.py`.
- Replace `{{CONTACT}}` inside the prompt before sending.

## 5. Fix-it lines (paste into the same chat if the artifact is off)

- "The page uses rounded corners / shadows / a gradient. Remove them: corners 0 to 2px, no shadows, no gradients (only the logo artwork has a gradient)."
- "I see pink or peach. Replace with the Pearl / Oat / Stone palette from the prompt. No pink anywhere."
- "A table is shortened. Transcribe every row of that table from the attached file; the count must match."
- "You retyped the logo. Use the attached velomora-wordmark.svg inline, unchanged."
- "The headings are not Barlow Condensed 800 uppercase. Fix the font and the case."
- "Remove everything you invented that is not in the attached files; show 'Data missing' instead."
- "Make it work on a 360px phone: no sideways scroll, tables scroll inside their box."
- "Remove localStorage (it is not available here); keep ticks in memory."

## 6. After publishing

Put the three links in `README-START-HERE.md` (section "Links") and send Rahman bhai the Handoff Hub link plus the zip link. Send the Brand Guidelines and Social Media Kit links to anyone who makes Velomora creatives. If a source file changes (a new colour, a new open item), re-run the prompt with the updated attachment and republish; do not edit the artifact by hand.
