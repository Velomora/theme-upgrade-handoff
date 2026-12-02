"""One markdown file with the whole handoff text (for sending / for another Claude to read in one go).
python -X utf8 make_all_in_one_md.py"""
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent.parent / "Velomora-Handoff"
OUT = H / "Velomora-Handoff-ALL-IN-ONE.md"
PREVIEW = "https://velomora-redesign-preview.vercel.app"
PARTS = [
    ("README-START-HERE.md", "Start here"),
    ("CHANGELOG.md", "Changelog"),
    ("docs/00-AGENT-BRIEF.md", "00 Agent brief (one page)"),
    ("docs/01-HANDOFF-FOR-DEVELOPER.md", "01 Developer handoff"),
    ("docs/02-BRAND-GUIDELINES.md", "02 Brand guidelines"),
    ("docs/05-COMPONENT-MAP.md", "05 Component map"),
    ("docs/06-IMAGE-PROVENANCE.md", "06 Image provenance"),
    ("docs/07-CLAIMS-AND-OPEN-ITEMS.md", "07 Claims and open items"),
    ("docs/08-QA-AND-TESTING.md", "08 QA and testing"),
    ("docs/inventories/PRODUCT-DATA.md", "Product data (13 products)"),
    ("docs/inventories/CSS-TOKENS.md", "CSS design tokens"),
]
head = f"""# Velomora website redesign: complete handoff in one file

Package v1.2, 2 Dec 2026. This single file holds the text of the handoff so it can be sent, downloaded or read by an AI in one go.

- **Live preview (public, every page, real photos):** {PREVIEW}
- **Full package (zip, 131 MB: preview site, CSS / JS, build scripts, image prompts, all documents, inventories, screenshots):** `Velomora-Handoff-Package-v1.2.zip`
- **Not in this file** (they are in the zip): the full page list (`docs/inventories/PAGE-INVENTORY.csv`, 232 pages), the image list (`IMAGE-INVENTORY.csv`, 293 images), the class index (`SK-CLASS-INDEX.md`), the design diary (`docs/04`), the photo brief (`docs/09`), the artifact prompts (`docs/03`), reference screenshots (`docs/visual-preview/`).
- Founder decides all colour, copy, photo and claim questions.

## Contents
""" + "\n".join(f"{i}. {t}" for i, (_, t) in enumerate(PARTS, 1)) + "\n"

out = [head]
for rel, title in PARTS:
    body = (H / rel).read_text(encoding="utf8").strip()
    out.append(f"\n\n---\n\n<!-- ===== {rel} ===== -->\n\n" + body + "\n")
OUT.write_text("".join(out), encoding="utf-8")
print(OUT, round(OUT.stat().st_size / 1024), "KB", len("".join(out).splitlines()), "lines")
