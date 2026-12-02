"""Writes the double-sided (skin to fabric) tape gallery prompts dtape_A..F_prompt.txt.
The product is hidden when worn, so the gallery shows the RESULT (necklines that stay flat), the PROOF (a lifted edge showing the tab holding skin and fabric on its two faces),
a forearm demo (skin on one side, fabric on the other), a saree pallu use, and the product still with the liner.
A = hero (first, no model ref). B, C, E are locked to the hero (refs/dtape_model_A.jpg). D and F are independent.
python -X utf8 make_dtape_prompts.py [lock]   ('lock' also writes refs/dtape_model_A.jpg from out/dtape_A_0.png)"""
import pathlib, sys
from PIL import Image
H = pathlib.Path(__file__).parent
if "lock" in sys.argv:
    im = Image.open(H / "out/dtape_A3_0.png").convert("RGB")
    im.resize((round(im.width * 1400 / im.height), 1400)).save(H / "refs/dtape_model_A.jpg", quality=90)

MODEL = """a NEW model, a different woman from any previous photo: a strikingly beautiful Indian woman, late twenties, a top international editorial model, tall and elegant with a naturally graceful figure. FAIR, luminous wheatish-ivory skin with a warm golden undertone, natural real skin texture, no plastic or over-smoothed look. A softly rounded oval face with high cheekbones, large deep-set dark-brown eyes with long natural lashes, thick softly arched brows, a straight nose, full natural lips with a gentle warm smile, a long neck. Polished natural makeup. Long, glossy, softly layered chestnut-brown hair with a slightly off-centre parting, worn BEHIND her shoulders so it frames her face but leaves her neck, shoulders and the whole neckline clearly visible. Small pearl studs in her ears only."""
DRESS = """a floor-length, sleeveless, mocha-brown crepe wrap dress with a deep plunging V neckline: two crossing front panels with a fitted waist and a soft tie at the left hip, a fluid skirt. The edges of the plunging V lie COMPLETELY FLAT AND FLUSH against her body along their whole length: no gaping, no lifting away from the skin, no wrinkles, no folds, no sagging, nothing pulled or sliding, as if held perfectly in place. No bra, no straps and no tape visible; nothing shows except the dress itself."""
STUDIO = """STUDIO: seamless VERY LIGHT, bright, neutral warm-grey paper backdrop (about #E6E2DC, almost white-grey, nothing like taupe or brown) running down to the floor with no horizon line, soft even large-source light from the front-left that flatters the face and skin, a gentle soft shadow on the floor. Medium-format camera, 85mm lens look, very sharp on face, skin and fabric, natural film-like grade, very fine grain. Only neutral colours (light grey, stone, cream, oat, charcoal) plus the natural skin tone."""
TAIL = """Tasteful, modest, calm, elegant, completely non-sexual commercial product photography for an online store. STRICT RULES: no text, letters, logos or watermark anywhere. No props. No bright or saturated colours, no pink, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, two feet. Natural real skin texture, no plastic look. Photorealistic and premium."""
HEAD = "A premium fashion-brand e-commerce studio photograph in the style of a Skims product page. Portrait 4:5 frame.\n\n"
LOCK = """The FIRST attached photo shows the exact model and dress to keep: the same woman with the identical face, fair wheatish-ivory skin, long chestnut-brown hair worn behind her shoulders, pearl studs and figure, wearing the same deep mocha-brown matte crepe wrap dress with the deep plunging V neckline. Do NOT copy the background or framing from it unless said below."""

P = {}
P["A"] = HEAD + f"""One full-length model, standing, facing the camera, head to feet fully visible INCLUDING both bare feet on the floor, with clear empty floor space below the feet and a little empty space above the head, figure centred.

SUBJECT: {MODEL}

OUTFIT: she wears {DRESS}

POSE: a relaxed, natural, elegant stance: weight on one leg, a gentle S-curve, one hand resting lightly at her hip, the other arm loose, shoulders soft, a calm confident gaze into the camera, head tilted a few degrees.

""" + STUDIO + "\n\n" + TAIL

P["B"] = HEAD + LOCK + f"""

FRAMING AND POSE: a medium close-up, front-facing, framed from just below her nose (only her lips and chin visible) down to her navel, with her leaning slightly forward from the waist as if reaching for something, hands out of frame. Even leaning forward, the edges of the plunging V neckline lie completely flat and flush against her body along their whole length, with NO gaping and NO gap between the fabric and her skin; the matte crepe crossover is smooth and undisturbed. Very sharp on the fabric texture and the clean flat edge of the neckline.

""" + STUDIO + "\n\n" + TAIL

P["C"] = HEAD + LOCK + f"""

FRAMING AND POSE: a close-up of the neckline area only, framed from her collarbones down to just above her waist, front-facing, her face not visible. With the fingertips of one hand she gently lifts the edge of the crepe neckline a few millimetres away from her skin on the upper part of the V, near her collarbone, to show what holds it: a small, thin, rectangular tab of skin-toned double-sided tape, a warm light tan matching her skin, stuck flat to her skin on one side and to the underside of the fabric edge on its other side; the glossy sticky face of the tape is just visible where the fabric is lifted. The rest of the neckline stays flat and flush. Her other hand is out of frame. Calm, clinical, tasteful, like a how-it-works product photo. Very sharp on the tab, the skin and the crepe.

""" + STUDIO + "\n\n" + TAIL

P["D"] = """A premium fashion-brand e-commerce still-life in the style of a Skims product page. Portrait 4:5 frame. A how-it-works demonstration with a bare forearm and a scrap of fabric, no face, no torso.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): a fair, elegant bare forearm and hand with short clean natural nails, resting palm-down diagonally across the frame. On the back of the forearm, a small rectangle of deep mocha-brown matte crepe fabric is held in place by a small, thin rectangular tab of skin-toned double-sided tape (a warm light tan): half of the tab is stuck to the skin of the forearm and the other half is stuck to the underside of the fabric's edge. With the fingertip of the other hand the far corner of the fabric is lifted a little, so that the tab is clearly visible holding the fabric to the skin on its two faces: skin on one side, fabric on the other. Wrist and forearm only, wearing nothing.

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream, oat) plus the skin tone and the tape colour.

STRICT RULES: no text, letters, logos or watermark anywhere. No jewellery, no other props, no face, no torso. Correct anatomy: exactly five fingers on each hand. No bright or saturated colours, no pink, no gradients. Photorealistic, premium, calm."""

P["E"] = HEAD + LOCK + """

FRAMING AND POSE: full-length, the same woman now in a three-quarter standing pose, head to feet fully visible including both bare feet on the floor, figure centred with empty floor space below the feet and a little above the head. She wears a soft stone-grey silk saree with a slim charcoal border, draped neatly in the classic style with a matching fitted sleeveless blouse; the pallu falls from her left shoulder down her back and over her arm, and lies smooth and flat and perfectly in place on the shoulder, with no pin, no gather, no slipping and no bunching. Her hair is worn behind her shoulders as before. A relaxed, elegant stance with a soft smile toward the camera. No tape visible.

""" + STUDIO + "\n\n" + TAIL

P["F"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT (the attached images show the exact real product): Velomora double-sided boob tape: rolls of 5 cm wide matte, fine-woven stretch fabric tape in three shades, NUDE (a warm light tan-beige), BROWN (a warm medium-dark brown) and BLACK, wound on a white cardboard core. Each roll has a smooth WHITE paper release liner on its sticky face: the white liner is visible wound into the side of the roll and where a length is pulled out. Reproduce the rolls exactly: same width, same woven texture, same white core, same white liner.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the three rolls standing upright in a calm, slightly staggered arrangement, centred, with a length of the NUDE tape unrolled in a gentle S-curve across the surface in front of them, one end curling up to show the glossy adhesive face and the white paper liner partly peeled back from it. Generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp so the woven texture and the glossy adhesive are clearly visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the product colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere (the references contain printed words: do NOT copy any of them). No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Exactly three rolls. Photorealistic, premium, calm, clean product photography."""


P["G"] = HEAD + LOCK + """

FRAMING AND POSE: a three-quarter-length shot, head to mid-thigh, front-facing, her face fully visible with a calm warm smile, centred with a little empty space above her head. She is showing how the double-sided tape holds the dress: on her LEFT side of the neckline (the viewer's right) the dress panel is pressed completely flat against her chest and held there; on her RIGHT side of the neckline (the viewer's left) she has folded the edge of the dress panel back by a few centimetres with the fingertips of that hand, so a thin strip of skin-toned double-sided tape is clearly visible stuck flat to her skin along the inside of the neckline edge, a warm light tan matching her skin, with its sticky face still exposed where the fabric will be pressed onto it. The tape is a thin neat strip lying flat on the skin, edges flush. Her other hand rests relaxed at her side. Tasteful, calm, clinical how-it-works feel: the tape is worn on her skin and the dress is the garment that is stuck onto it. Very sharp on her face, the tape strip, the skin and the fabric.

""" + STUDIO + "\n\n" + TAIL

P["H"] = HEAD + LOCK + """

FRAMING AND POSE: full-length, the same woman seen from the front at a slight three-quarter angle, BENDING FORWARD from the waist at about 45 degrees as if reaching down toward the floor with one hand, her head up and her face turned toward the camera with a soft smile, both bare feet on the floor, head to feet fully visible, figure centred with a little space around. The point of the picture: even bent right over, the plunging V neckline of the dress stays completely flat and flush against her chest, exactly where it was, with NO gaping, NO gap between the fabric and her skin and NO fabric falling forward or sliding open; the crossover panels stay smooth as if glued to her body, while the skirt and the tie hang naturally. The rest of the dress moves naturally. No tape visible.

""" + STUDIO + "\n\n" + TAIL

for k, v in P.items():
    (H / f"dtape_{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
