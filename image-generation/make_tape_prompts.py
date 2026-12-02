"""Writes the boob-tape gallery prompts (tape_B..F_prompt.txt). The model and the tape pattern are locked to tape_A4 (refs/tape_model_A4.jpg).
python -X utf8 make_tape_prompts.py"""
import pathlib
from PIL import Image
H = pathlib.Path(__file__).parent
im = Image.open(H / "out/tape_A4_0.png").convert("RGB")
im.resize((round(im.width * 1400 / im.height), 1400)).save(H / "refs/tape_model_A4.jpg", quality=90)

LOCK = """The FIRST attached photo shows the exact model and the exact tape application to keep: the same woman with the identical face, fair ivory skin, sleek centre-parted low bun, small gold studs and figure; and the tape on her chest exactly as it is there: a wide vertical strip of tape over each shoulder running down to a rectangular patch of two or three overlapping horizontal strips that completely covers and lifts each breast, a warm light-tan beige matching her skin with no pink cast, matte woven texture, every edge perfectly flat and flush against the skin. The SECOND attached image shows the real tape rolls (5 cm wide, matte woven fabric). Do NOT copy any text or background from the references."""
STUDIO = """STUDIO: seamless very light neutral warm-grey paper backdrop running down to the floor with no horizon line, soft even large-source light from the front-left that flatters the face and skin, a gentle soft shadow on the floor. Medium-format camera, 85mm lens look, very sharp on face, skin and tape texture, natural film-like grade, very fine grain. Only neutral colours (light grey, stone, cream, charcoal, black) plus the natural skin tone and the tape colour."""
TAIL = """Tasteful, modest, calm, elegant, completely non-sexual commercial product photography for an online store. STRICT RULES: no text, letters, logos or watermark anywhere. No props. No bright or saturated colours, no pink, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, symmetrical tape pattern. Natural real skin texture, no plastic look. Photorealistic and premium."""
HEAD = "A premium fashion-brand e-commerce studio photograph in the style of a Skims product page. Portrait 4:5 frame.\n\n"

P = {}
P["B"] = HEAD + LOCK + """

FRAMING: a medium close-up of the same woman, front-facing, framed from just below her nose (only her lips and chin visible) down to her navel, shoulders square, arms relaxed and slightly away from her torso. The tape is the hero: very sharp, showing the matte woven texture, the neat overlapping strips and the flat flush edges.

""" + STUDIO + "\n\n" + TAIL

P["C"] = HEAD + LOCK + """

POSE AND FRAMING: full-length, the same woman turned about 40 degrees to her left in a three-quarter view, head turned back toward the camera with a soft smile, one hand resting lightly on her hip, head to feet fully visible including both bare feet on the floor, figure centred. She wears the same charcoal-grey wide-leg tailored trousers. The side view shows the lifted, rounded shape of the taped bust, the vertical strip over the shoulder, and the bare ribcage and bare back behind it: the tape covers only the breasts and the two shoulder strips, with NO band or tape wrapping round to the back.

""" + STUDIO + "\n\n" + TAIL

P["D"] = HEAD + """The FIRST attached photo shows the exact model to keep: the same woman with the identical face, fair ivory skin, sleek centre-parted low bun, small gold studs and figure. Do not copy her chest, trousers or background from it.

FRAMING AND POSE: full-length, standing, facing the camera, head to feet fully visible with the hem of the dress just above the floor and bare feet or neat nude heels, figure centred, a relaxed natural stance with a soft confident smile.

OUTFIT: a floor-length, sleeveless black satin evening dress with a deep plunging V neckline falling to the middle of her chest, held by two thin straps at the shoulders, smooth fitted bodice and a fluid skirt. The dress sits close and flat against a smooth, lifted, supported bust; no bra and no tape are visible anywhere, nothing shows, no lines, no straps other than the dress's own. Modest and elegant: the plunge shows only a narrow V of her sternum.

""" + STUDIO + "\n\n" + TAIL

P["E"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT (the attached image shows the exact real product): three rolls of Velomora boob tape, each 5 cm wide, matte fine-woven stretch fabric, in three shades: one BLACK, one NUDE (a warm light tan-beige) and one BROWN (a warm medium-dark brown). Reproduce the rolls exactly: same width, same woven texture, same white cardboard core, the same tightly wound look.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the three rolls standing upright in a calm, slightly staggered arrangement, centred, with a length of the NUDE tape unrolled in a gentle S-curve across the surface in front of them, one end lifting slightly to show the soft adhesive underside. Generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp so the woven texture is clearly visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the product colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere (do not copy any text from the reference). No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Exactly three rolls. Photorealistic, premium, calm, clean product photography."""

P["F"] = """A premium fashion-brand e-commerce still in the style of a Skims product page: only a pair of hands and the product, no face, no body. Portrait 4:5 frame.

PRODUCT (the attached image shows the exact real product): Velomora boob tape, a 5 cm wide roll of matte, fine-woven stretch fabric tape in the NUDE shade (a warm light tan-beige) with a white cardboard core.

COMPOSITION: close-up of two fair-skinned, elegant hands with short clean natural nails: the left hand holds the roll from the side, the right hand pulls a length of tape off the roll and holds its end taut, the tape forming a gentle arc, showing the matte woven fabric and its soft adhesive underside at the lifted end. Seamless very light neutral warm-grey backdrop, centred, generous empty space above and below (for labels to be added later). Hands and wrists only, wearing nothing.

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the skin tone and the product colour.

STRICT RULES: no text, letters, logos or watermark anywhere. No jewellery, no other props, no face, no torso. Correct anatomy: exactly five fingers on each hand. No bright or saturated colours, no pink, no gradients. Photorealistic, premium, calm."""

for k, v in P.items():
    (H / f"tape_{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
