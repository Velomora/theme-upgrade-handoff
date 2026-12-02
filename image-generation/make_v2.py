"""Colour-led hero (black gown on soft-black) and band (wine outfits on wine), in parallel. python -I -X utf8 make_v2.py [hero2 band2]"""
import subprocess, sys, pathlib
H = pathlib.Path(__file__).parent

HERO = """A premium fashion-brand studio campaign photograph for the website hero of an intimates brand. Wide 16:9 landscape frame. A luxurious, moody, low-key editorial mood in the spirit of a high-end shapewear campaign.

SUBJECT: one Indian woman, late twenties, a high-fashion editorial model. Indian features: dark brown eyes, strong defined eyebrows, high cheekbones, a long elegant neck, warm medium-deep brown skin. Real skin with visible fine pores and a soft luminous sheen catching the light on her shoulders, spine and arm, no plastic or airbrushed look, no heavy makeup. Dark hair sleek and pulled back into a low bun so the neck, shoulders and back are visible. No jewellery, no bindi, no traditional costume.

OUTFIT: a plain matte-satin black gown with a deep open back falling low to the waist, thin simple straps, no embellishment. Everything she wears is pure black.

POSE (quiet and sculptural): three-quarter back view, weight resting on one hip, face turned into a clean side profile looking away from the camera at a point out of frame, calm serious expression, not smiling. One hand rests lightly at her waist, the other arm hangs naturally. Her back, shoulder blades and the line of her spine are the focus.

FRAMING: she stands in the right half of the frame, shown from the head down to mid-thigh. The left 40 percent of the frame is empty, clean seamless background with generous negative space for a headline.

STUDIO: a seamless SOFT-BLACK charcoal paper backdrop, the exact tone #2A2829, floor and wall merging with no horizon line, with a very gentle natural fall-off. One large soft key light from high camera-left shaping her back and arm, plus a subtle rim light along her shoulder and spine that separates the black gown from the dark background. Low-key, rich and quiet. Medium-format camera, 85mm lens, extremely sharp on skin and fabric, very fine film grain. Colours: only soft black, charcoal and the natural skin tone. Black on black, tone on tone.

STRICT RULES: no text, letters, logos or watermark anywhere. No props, flowers or objects. No bright, saturated or pink colours, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, natural proportions, no distortion of the back or spine. Photorealistic, premium, calm, aspirational, expensive-looking.
"""

BAND = """A premium fashion-brand studio campaign photograph of three confident Indian women walking together toward the camera. Landscape 4:3 frame. A rich, tone-on-tone, luxurious editorial mood: everything in the picture is deep wine red.

THE THREE WOMEN (three clearly different individuals, no two faces alike):
- LEFT: tall and slim, deep brown skin, a sharp elegant face, hair sleek in a centre-parted low bun. She wears a plain deep wine-red satin slip dress with thin straps.
- CENTRE (one step closer to the camera): medium height with a natural hourglass figure, warm medium-brown skin, long dark wavy hair worn loose over one shoulder. She wears a plain deep wine-red satin cami top with a matching long bias-cut wine-red satin skirt.
- RIGHT (one step behind): petite and athletic, light wheatish skin, a sleek chin-length black bob. She wears a plain fitted deep wine-red ribbed bodysuit with matching high-waisted wide wine-red trousers.
All three are Indian, early to mid thirties, high-fashion editorial models with real skin texture (visible fine pores, soft natural sheen on shoulders and arms), minimal makeup, no jewellery, no traditional costume, no bindi.

POSE AND ACTION: side by side, staggered in depth so nobody overlaps anybody, caught mid-stride with a confident, relaxed, unhurried walk. Shoulders back, chins level, calm serious expressions, not smiling, gaze to the camera or just past it. Arms swing naturally. Quiet and powerful, like a luxury lingerie campaign, not a catwalk show.

FRAMING: from just above the knee up to the head, all three fully inside the frame with a little space around them.

STUDIO: a seamless deep wine-red paper backdrop, the exact tone #6A1228, floor and wall merging with no horizon line, a very gentle natural fall-off to slightly darker corners. One very large soft key light from high camera-left giving gentle shaping and soft shadows falling to the right. The outfits are the SAME deep wine red as the backdrop, tone on tone, with only slight differences in satin sheen, so the figures are defined by their skin and the light on the fabric. Medium-format camera, 85mm lens, extremely sharp on skin and fabric, very fine film grain. Colours: only deep wine red in its shades plus natural skin tones.

STRICT RULES: no text, letters, logos or watermark anywhere. No props, bags, flowers or objects. No other bright colours, no pink, no peach, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, natural proportions and arm positions, no merged or extra limbs, three distinct faces. Photorealistic, premium, calm, expensive-looking.
"""

JOBS = {"hero2": (HERO, "16:9"), "band2": (BAND, "4:3")}
names = sys.argv[1:] or list(JOBS)
procs = []
for n in names:
    text, ratio = JOBS[n]
    pf = H / f"{n}_prompt.txt"
    pf.write_text(text, encoding="utf-8")
    procs.append((n, subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(H / "gemini.py"), n, str(pf), "--ratio", ratio],
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
for n, p in procs:
    out, _ = p.communicate(timeout=520)
    print(n, "->", out.strip()[-120:])
