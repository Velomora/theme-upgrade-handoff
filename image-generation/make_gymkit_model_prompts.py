"""Model + flat-lay prompts for the Gym Athleisure Set gallery (gk_A hero holding covers, gk_B movement, gk_C torso, gk_D back, gk_G flat-lay).
The stills gk_E (press) and gk_F2 (washing) come from make_gymkit_prompts.py. Luxury SKIMS-campaign direction.
python -X utf8 make_gymkit_model_prompts.py [lock]   ('lock' writes refs/gk_model_A.jpg from out/gk_A_0.png)"""
import pathlib, sys
from PIL import Image
H = pathlib.Path(__file__).parent
if "lock" in sys.argv:
    im = Image.open(H / "out/gk_A_0.png").convert("RGB")
    im.resize((round(im.width * 1400 / im.height), 1400)).save(H / "refs/gk_model_A.jpg", quality=90)

STYLE = """STYLE: a luxury campaign photograph in the exact spirit of a SKIMS campaign: quiet luxury, sculptural, tonal and high-end, with confident, editorial, high-fashion styling and expensive retouching (never a smiling catalogue or marketplace look)."""
STUDIO = """STUDIO: seamless soft tonal warm-greige paper backdrop (about #D8D0C8) running down to the floor with no horizon line, a large soft key light from camera-left that sculpts the body with gentle graduated shading, plus soft fill, only a faint soft shadow on the floor and an evenly lit backdrop. Medium-format camera, 85mm lens look, very sharp on face, skin and fabric, natural film-like grade, very fine grain. Only neutral colours (light grey, stone, cream, oat, charcoal, black) plus the natural skin tone and the garment colour."""
TAIL = """Tasteful, modest, calm, elegant, completely non-sexual commercial product photography for an online athleisure and shapewear store. STRICT RULES: a luxury SKIMS-campaign look, never a smiling catalogue look; no text, letters, logos or watermark anywhere (do not copy any text, graphics, models or backgrounds from the reference photos). No props other than described. No bright or saturated colours, no pink, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, two feet. Natural real skin texture, no plastic look. Photorealistic and premium."""
HEAD = "A premium fashion-brand e-commerce studio photograph in the style of a Skims product page. Portrait 4:5 frame.\n\n"
NL = chr(10) * 2

PRODUCT = """PRODUCT (the attached product photos show the exact real garment: reproduce it exactly): the Velomora gym athleisure sculpting bodysuit in BLACK: a seamless, one-piece, matte, fine-knit stretch nylon-spandex bodysuit with a scoop neckline and two thin adjustable shoulder straps each with a tiny slider, a smoothly shaped bust with a soft built-in lining that gives chest support with NO visible cup lines or seams, a smooth tummy-control body and fitted mid-thigh-length leg openings (like cycling shorts) with clean flat hems. The surface is smooth and even from bust to thigh: no rolls, no bulges, no ridges and no lines at the neckline, the waist or the leg hems; the edges lie flat against the skin."""
MODEL = """a NEW model, a different woman from any previous photo: a statuesque, strikingly beautiful Indian supermodel in her late twenties with a strong, toned athletic build (defined shoulders and arms, a defined waist and powerful hips and thighs), a sculpted square-oval face with high cheekbones and a defined jaw, large dark almond eyes with a fierce, smouldering, direct gaze, thick straight brows, full lips with a muted nude gloss and a calm, serious, self-assured expression (no smile). FAIR-WHEATISH, luminous warm skin with a golden undertone and a dewy sheen on the shoulders, collarbones, arms and thighs, natural real skin texture. Her hair is slicked back into a sleek, glossy, high top-knot bun, so her face, neck, shoulders and the straps are completely clear. A small gold stud in each ear."""
LOCK = """The FIRST attached photo shows the exact model and garment to keep: the same woman with the identical face, fair-wheatish skin, sleek high top-knot bun, gold studs and athletic build, wearing the same black seamless scoop-neck bodysuit with two thin adjustable straps and mid-thigh legs. Do NOT copy the background, framing, pose or the discs in her hands unless said below. The other attached photos show the real garment (do not copy their models, text, backgrounds or graphics)."""

P = {}
P["A"] = HEAD + STYLE + f"""

One full-length model, head to feet fully visible INCLUDING both bare feet on the floor, with a little empty floor space below the feet and a little empty space above the head, figure centred.

SUBJECT: {MODEL}

{PRODUCT} She wears ONLY this bodysuit.

THE KIT: in each hand she holds up one reusable silicone nipple cover: a thin, flat, round, matte, skin-toned disc about 9 cm wide in the light NUDE shade (a warm light tan-beige), very slightly domed, with a razor-thin tapered edge, seen flat-on to the camera, raised to just above shoulder height beside her face, fingers lightly pinching the rim; the discs do NOT touch her body.

POSE: a confident, sculptural editorial stance: torso turned about 25 degrees, weight on her back leg with the front leg crossed slightly in front and the knee softly bent, one hip pushed out in an S-curve, both arms bent with the elbows out and the covers held up beside her head; chin slightly lowered, eyes locked on the camera.

""" + STUDIO + NL + TAIL

P["B"] = HEAD + STYLE + NL + LOCK + """

POSE AND FRAMING: full-length, an athletic, dynamic editorial yoga-lunge pose: a deep high lunge with the front knee bent over the ankle and the back leg extended straight behind her with the heel lifted, her torso upright and slightly twisted, both arms stretched up and out overhead with the fingers open, chin lifted slightly and her gaze fierce and direct into the camera (no smile); head to feet fully visible, figure centred with a little space around. She wears the black bodysuit with clean, minimal, matte-white low-top trainers and short white socks. The bodysuit stays perfectly smooth and flat in the deep movement: no rolls, no ridges, no wrinkles, no straps slipping. No covers in her hands.

""" + STUDIO + NL + TAIL

P["C"] = HEAD + STYLE + NL + LOCK + """

POSE AND FRAMING: a close-up of her upper body, framed from just below her nose (only her lips and chin visible) down to her upper thighs, front-facing, shoulders square, one hand resting on her waist and the other arm hanging relaxed. The scoop neckline lies flat and flush, the thin straps with their small sliders are clearly visible, the bust is smoothly supported with no visible cup lines, and the smooth, flat tummy and defined waist are clearly visible. Very sharp on the knit texture, the straps and the clean edges. No covers in her hands.

""" + STUDIO + NL + TAIL

P["D"] = HEAD + STYLE + NL + LOCK + """

POSE AND FRAMING: full-length, seen from behind at a three-quarter angle, the same woman looking back over her shoulder at the camera with a calm, serious, smouldering expression (no smile), one hand at the back of her top-knot, the other resting at her lower back, one hip pushed out in an elegant S-curve, both bare feet visible, head to feet fully visible, figure centred. The two thin straps run straight down her back to a low scoop; the smooth seamless back, the gently lifted rounded hips and the clean flat leg hems are fully visible: the garment sits smooth and even with no rolls or ridges. No covers in her hands.

""" + STUDIO + NL + TAIL

P["G"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT (the attached photos show the exact real products): the Velomora gym athleisure set: (1) a seamless sculpting bodysuit in light warm sand-BEIGE (about #E2C9A8), matte fine-knit, scoop neckline with two thin adjustable straps, a smoothly shaped bust, a smooth body and mid-thigh legs, laid out flat and smoothed, front view, straps splayed neatly; and (2) the reusable silicone nipple covers: thin, flat, round, matte skin-toned discs about 9 cm wide, a pair in NUDE (a warm light tan-beige) and a pair in CARAMEL (a warm medium-brown), with razor-thin tapered edges. Reproduce the products exactly. Do NOT copy any text, icons, flowers, beads, blankets or backgrounds from the references.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line), seen from directly above: the beige bodysuit laid flat in the upper two thirds of the frame, centred, and in front of it at the bottom, neatly side by side with a clear gap, the pair of Nude covers and the pair of Caramel covers lying flat. Generous empty space around (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp so the knit texture is visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the product colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere. No other props, no hands, no body, no flowers. No bright or saturated colours, no pink, no gradients or coloured light. Photorealistic, premium, calm, clean product photography."""

for k, v in P.items():
    (H / f"gk_{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
