"""The four New arrivals product-card images (2:3), each ~Rs 12. python -I -X utf8 make_cards.py [name ...]"""
import subprocess, sys, pathlib
H = pathlib.Path(__file__).parent
W = pathlib.Path("C:/Users/HP/Downloads/Velomora GST Report Apr-Sep 2026/Myntra-Photos-14Nov/_web")
R = H / "refs"

STYLE = """
STUDIO: seamless warm greige paper backdrop (soft warm grey with a stone tone), no horizon line. One very large soft key light from high camera-left with gentle shaping and a soft shadow falling to the right. Medium-format camera, 85mm lens, extremely sharp on skin, fabric and product. Muted, low-saturation, warm-neutral grade with very fine film grain. Only neutral colours (greige, stone, cream, charcoal, white, black) plus the natural skin tone and the product colour.

STRICT RULES: no text, letters, logos or watermark anywhere (do not copy any text from the references). No props other than what is described. No bright or saturated colours, no pink, no peach, no gradients or coloured light. Correct anatomy: natural proportions, exactly five fingers on each hand, symmetrical and flat-fitting product. Photorealistic, premium, calm, expensive-looking, nothing suggestive, clean fashion-product photography.
"""

HEAD = "A premium fashion-brand studio product photograph for an e-commerce product card. Portrait 2:3 frame. Skims-style quiet luxury studio look.\n\n"

CARDS = {
    "card_bra": dict(refs=[R / "bra_2.jpg", R / "bra_1.jpg"], prompt=HEAD + """REFERENCE IMAGES: the attached photos show the exact product to reproduce: a strapless, backless stick-on bra made of two smooth moulded nude fabric cups joined at the centre by a small front clasp, with a deep V between the cups and soft stitch-free edges, no straps and no band. Reproduce this product exactly: the same moulded cup shape, the same smooth beige fabric, the same small clasp at the centre front, the same soft edges. Do NOT copy the model, face, background or any text from the references.

SUBJECT: a different Indian woman, late twenties, an editorial high-fashion model with light wheatish skin so that the beige cups match her skin. Real skin texture and a soft sheen on the shoulders and collarbones, no plastic look. Dark hair sleek in a low bun. She wears the stick-on bra and high-waisted stone-coloured linen trousers. No jewellery.

POSE: standing front-on with a slight three-quarter turn, shoulders back, chin level, one hand resting lightly on her hip, the other arm relaxed. The bra, its centre clasp and the smooth lifted shape of the cups are the focus, clearly visible.

FRAMING: cropped from just below the nose (only lips and chin visible) down to the hips, chest centred.
""" + STYLE),
    "card_bunny": dict(refs=[W / "breast-uplift/9.jpg"], prompt=HEAD + """REFERENCE IMAGE: the attached photo shows the exact product to reproduce: a reusable fabric "bunny ups" lift pad, a soft matte skin-beige fabric pad with a round cup and one rabbit-ear shaped lifting tab that rises upward and outward on the outer upper side of each breast. Reproduce this product exactly: same shape, same rabbit-ear tab, same matte beige fabric colour, same size, ultra-thin edges blending into the skin. One pad on each side, symmetrical, ears pointing up and slightly outward. Do NOT copy the model, face, background, skirt or any text from the reference.

SUBJECT: a different Indian woman, early thirties, an editorial high-fashion model with warm wheatish skin so the beige pads match her skin. Real skin texture, soft sheen, no plastic look. Dark hair in a sleek high ponytail. She wears the lift pads on her chest and high-waisted black tailored trousers. No jewellery.

POSE: standing front-on, shoulders relaxed and back, chin level, both arms hanging naturally at her sides, calm and elegant. The two pads and their rabbit-ear tabs are clearly visible.

FRAMING: cropped from just below the nose down to the hips, chest in the middle of the frame.
""" + STYLE),
    "card_covers": dict(refs=[W / "medical-grade-nipple-cover/5.jpg", W / "bio-glue-silicone-nipple-cover/8.jpg"], prompt=HEAD + """REFERENCE IMAGES: the attached photos show the exact product and how it is worn: two thin round matte silicone skin-cover discs with a soft low dome and ultra-thin edges, one on each side of the chest, lying flat. Reproduce this product and this placement exactly: round, thin, matte, symmetrical. In the new picture the discs are in the NUDE shade (a light beige-tan) matching the model's light skin, slightly deeper than her skin so that the round shape shows. Do NOT copy the model, face, clothes, background, hands or any text from the references.

SUBJECT: a different Indian woman, mid twenties, an editorial high-fashion model with fair-to-light wheatish skin, real skin texture and a soft healthy sheen, no plastic look. Dark hair sleek, parted in the centre and tucked behind her ears. She wears the two nude discs on her chest and high-waisted black tailored trousers. No jewellery.

POSE: standing front-on, shoulders back, chin level, arms relaxed and hanging at her sides so nothing hides the chest, calm and elegant.

FRAMING: cropped from just below the nose (only lips and chin visible) down to the hips, chest centred, the two round discs clearly visible.
""" + STYLE),
    "card_tape": dict(refs=[W / "boob-tapes/2.jpg"], prompt=HEAD + """REFERENCE IMAGE: the attached photo shows the exact product to reproduce: matte, stretchy fabric boob tape applied in strips across the bust to lift and support it, with the roll held in the hand. Reproduce the tape exactly: same matte fabric, same strip width, same way the strips cross and lift. In the new picture the tape is in the BROWN shade (a warm medium-dark brown) that matches the model's deep skin. Show the roll of tape in her hand. Do NOT copy the model, face, shirt, background or any text from the reference.

SUBJECT: a different Indian woman, late twenties, an editorial high-fashion model with deep brown skin, real skin texture and a soft healthy sheen, no plastic look. Dark hair sleek and pulled back. She wears the brown tape across her bust in a supportive lift pattern and high-waisted white tailored trousers. No jewellery.

POSE: standing front-on, shoulders back, chin level, one hand holding the roll of brown tape low near her hip, the other arm relaxed. The taped, lifted bust and the roll are clearly visible. Calm, elegant, nothing suggestive.

FRAMING: cropped from just below the nose (only lips and chin visible) down to the hips, chest in the middle of the frame.
""" + STYLE),
}

names = sys.argv[1:] or list(CARDS)
procs = []
for n in names:
    t = CARDS[n]
    pf = H / f"{n}_prompt.txt"
    pf.write_text(t["prompt"], encoding="utf-8")
    cmd = [sys.executable, "-I", "-X", "utf8", str(H / "gemini.py"), n, str(pf), "--ratio", "2:3"]
    for r in t["refs"]:
        cmd += ["--ref", str(r)]
    procs.append((n, subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
for n, p in procs:
    out, _ = p.communicate(timeout=520)
    print(n, "->", out.strip()[-160:])
