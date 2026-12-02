"""Generate the three remaining collection tiles in parallel (each ~Rs 12). python -I -X utf8 make_tiles.py [name ...]"""
import subprocess, sys, pathlib
H = pathlib.Path(__file__).parent
W = pathlib.Path("C:/Users/HP/Downloads/Velomora GST Report Apr-Sep 2026/Myntra-Photos-14Nov/_web")

STYLE = """
STUDIO: seamless warm greige paper backdrop (soft warm grey with a stone tone), no horizon line. One very large soft key light from high camera-left with gentle shaping and a soft shadow falling to the right. Medium-format camera, 85mm lens, extremely sharp on skin, fabric and product. Muted, low-saturation, warm-neutral grade with very fine film grain. Only neutral colours (greige, stone, cream, charcoal, white) plus the natural skin tone and the product colour.

STRICT RULES: no text, letters, logos or watermark anywhere (do not copy any text from the reference). No props other than what is described. No bright or saturated colours, no pink, no peach, no gradients or coloured light. Correct anatomy: natural proportions, exactly five fingers on each hand, symmetrical and flat-fitting product. Photorealistic, premium, calm, expensive-looking, nothing suggestive.
"""

TILES = {
    "tile_tape": dict(ref=W / "boob-tapes/2.jpg", prompt="""A premium fashion-brand studio product photograph for an e-commerce collection tile. Portrait 4:5 frame. Skims-style quiet luxury studio look.

REFERENCE IMAGE: the attached photo shows the exact product that must appear: a roll of skin-coloured, matte, stretchy fabric boob tape, applied in strips across the bust to lift and support it. Reproduce the tape exactly: the same matte beige fabric, the same width of strip, the same way the strips cross and lift. Show the roll of tape too, held in one hand. Do NOT copy the model, face, shirt, background or any text from the reference.

SUBJECT: a different Indian woman, late twenties, editorial high-fashion model with warm wheatish-medium skin so that the beige tape matches her skin tone. Real skin with visible fine texture and a soft healthy sheen, no plastic look. Dark hair sleek and tied back. She wears the beige tape across her bust in a supportive lift pattern and a crisp plain white linen shirt worn open and relaxed like a jacket, plus charcoal tailored trousers. No jewellery.

POSE: standing front-on, shoulders relaxed and back, chin level, one hand holding the roll of tape low at her waist, the other arm relaxed. The taped, lifted bust and the roll are clearly visible. Calm, elegant, not a catalogue pose.

FRAMING: cropped from just below the nose (only lips and chin visible) down to the waist-hip, the chest in the middle of the frame.
""" + STYLE),
    "tile_shape": dict(ref=W / "womens-tummy-butt-lifting-bodysuit/6.png", prompt="""A premium fashion-brand studio product photograph for an e-commerce collection tile. Portrait 4:5 frame. Skims-style quiet luxury studio look.

REFERENCE IMAGE: the attached photo shows the exact garment to dress the new model in: a black seamless shaping bodysuit with a scoop neckline, thin straps and thigh-length legs, a smooth matte knit. Use ONLY that garment: same black colour, same smooth seamless construction, same cut, same strap style. Do NOT copy the model, face, hair, pose or background from the reference.

SUBJECT: a different Indian woman, early thirties, an editorial high-fashion model with warm medium-brown skin, natural curvy hourglass figure, real skin texture and soft sheen on the shoulders and arms, no plastic look. Dark hair sleek in a low ponytail. No jewellery.

POSE (quiet and sculptural): standing in a side-profile to three-quarter view, one hand resting lightly on her hip, shoulders relaxed, the line of her waist and hips shown smoothly by the bodysuit, face turned away and mostly not visible. Calm and elegant, unforced.

FRAMING: cropped from the collarbone down to mid-thigh, the figure filling the frame, nothing cut awkwardly.
""" + STYLE),
    "tile_covers": dict(ref=W / "bio-glue-silicone-nipple-cover/8.jpg", prompt="""A premium fashion-brand studio product photograph for an e-commerce collection tile. Portrait 4:5 frame. Skims-style quiet luxury studio look.

REFERENCE IMAGE: the attached photo shows the exact product that must appear: reusable round silicone nipple covers, thin and matte, with ultra-thin edges that blend into the skin, worn one on each side of the chest. Reproduce the product exactly: the same round shape and size, thin matte finish, no visible text. In the new picture the covers are in the CARAMEL shade (a warm caramel brown) so that they match her skin tone. Do NOT copy the model, face, skirt, background or any text from the reference.

SUBJECT: a different Indian woman, late twenties, editorial high-fashion model with deep brown skin, real skin texture and a soft healthy sheen on the shoulders and collarbones, no plastic look. Dark hair sleek and tied back. She wears only the caramel nipple covers on her bare chest and a high-waisted charcoal satin midi skirt. No jewellery.

POSE: standing in a relaxed slight three-quarter turn, shoulders back, chin level, one hand resting lightly on her hip, the other arm relaxed. The two round covers sit flat and clearly visible on her chest. Calm and elegant, nothing suggestive.

FRAMING: cropped from just below the nose (only lips and chin visible) down to the hips, chest in the middle of the frame.
""" + STYLE),
}

names = sys.argv[1:] or list(TILES)
procs = []
for n in names:
    t = TILES[n]
    pf = H / f"{n}_prompt.txt"
    pf.write_text(t["prompt"], encoding="utf-8")
    procs.append((n, subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(H / "gemini.py"), n, str(pf), "--ref", str(t["ref"]), "--ratio", "4:5"],
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
for n, p in procs:
    out, _ = p.communicate(timeout=500)
    print(n, "->", out.strip()[-200:])
