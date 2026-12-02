"""Prompts for the other two shapewear galleries, in the luxury SKIMS-campaign direction approved for the sculpt bodysuit:
  bs1_*  = Women's Tummy Butt Lifting Bodysuit (adjustable straps, scoop neck)      -> bs1_A..F_prompt.txt
  sh_*   = High-Waisted Thigh Shaper Shorts (tummy, waist, hips, thighs)              -> sh_A..F_prompt.txt
A is the hero (product refs only). The rest are locked to the hero (refs/bs1_model_A.jpg / refs/sh_model_A.jpg), stills use product refs.
python -X utf8 make_shape_prompts.py [lockbs1=bs1_A_0.png] [locksh=sh_A_0.png]"""
import pathlib, sys
from PIL import Image
H = pathlib.Path(__file__).parent
for a in sys.argv[1:]:
    if a.startswith("lockbs1="): src, dst = a.split("=", 1)[1], "refs/bs1_model_A.jpg"
    elif a.startswith("locksh="): src, dst = a.split("=", 1)[1], "refs/sh_model_A.jpg"
    else: continue
    im = Image.open(H / "out" / src).convert("RGB")
    im.resize((round(im.width * 1400 / im.height), 1400)).save(H / dst, quality=90)

STYLE = """STYLE: a luxury campaign photograph in the exact spirit of a SKIMS campaign: quiet luxury, sculptural, tonal and high-end, with confident, editorial, high-fashion styling and expensive retouching (never a smiling catalogue or marketplace look)."""
STUDIO = """STUDIO: seamless soft tonal warm-greige paper backdrop (about #D8D0C8) running down to the floor with no horizon line, a large soft key light from camera-left that sculpts the body with gentle graduated shading, plus soft fill, only a faint soft shadow on the floor and an evenly lit backdrop. Medium-format camera, 85mm lens look, very sharp on face, skin and fabric, natural film-like grade, very fine grain. Only neutral colours (light grey, stone, cream, oat, charcoal, black) plus the natural skin tone and the garment colour."""
TAIL = """Tasteful, modest, calm, elegant, completely non-sexual commercial product photography for an online shapewear store. STRICT RULES: a luxury SKIMS-campaign look, never a smiling catalogue look; no text, letters, logos or watermark anywhere (do not copy any text or graphics from the reference photos). No props. No bright or saturated colours, no pink, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, two feet. Natural real skin texture, no plastic look. Photorealistic and premium."""
HEAD = "A premium fashion-brand e-commerce studio photograph in the style of a Skims product page. Portrait 4:5 frame.\n\n"
NL = chr(10) * 2

# ------------------------------------------------------------------ bodysuit 1
BS1_PRODUCT = """PRODUCT (the attached product photos show the exact real garment: reproduce it exactly): a seamless, one-piece, all-in-one body-shaping bodysuit in BEIGE, a light warm sand-beige (about #C9B29E), matte, fine-knit, smooth stretch nylon-spandex (Sensil-type) with a very subtle knit texture. Its top is a smooth scoop-neck camisole bodice with TWO THIN SPAGHETTI SHOULDER STRAPS, each with a tiny adjustable slider, and no cups, no padding, no lace; the bodice is smooth and even. It continues as a smooth tummy-control body down to fitted mid-thigh-length leg openings (like cycling shorts, hem a hand's width above the knee) with clean flat hems. No visible seams. The surface is smooth and even from bust to thigh: no rolls, no bulges, no ridges and no lines at the neckline, the waist or the leg hems; the edges lie flat against the skin."""
BS1_MODEL = """a NEW model, a different woman from any previous photo: a statuesque, strikingly beautiful Indian supermodel in her mid twenties, tall and long-limbed, a slim-athletic body with a defined waist and rounded hips, an elongated oval face with a sculpted jawline and high cheekbones, deep-set large dark eyes with a smouldering, direct gaze, strong straight brows, full lips with a muted nude gloss and a calm, serious, self-assured expression (no smile). VERY FAIR, luminous porcelain-ivory skin with a dewy sheen on the shoulders, collarbones and thighs, natural real skin texture. Her hair is a sleek, glossy, jet-black chin-length bob with a sharp deep side parting, tucked behind her ears so her neck, shoulders and the straps are completely clear. A small gold stud in each ear."""
BS1_LOCK = """The FIRST attached photo shows the exact model and garment to keep: the same woman with the identical face, very fair porcelain skin, sleek jet-black chin-length bob with a deep side parting, gold studs and slim-athletic figure, wearing the same beige seamless scoop-neck bodysuit with two thin adjustable spaghetti straps and mid-thigh legs. Do NOT copy the background or framing from it unless said below. The other attached photos show the real garment (do not copy their models, text or backgrounds)."""

P = {}
P["bs1_A"] = HEAD + STYLE + f"""

One full-length model, head to feet fully visible INCLUDING both bare feet on the floor, with a little empty space above the head and below the feet, figure centred.

SUBJECT: {BS1_MODEL}

{BS1_PRODUCT} She wears ONLY this bodysuit.

POSE: a dynamic, sculptural editorial pose in mid-stride: her torso turned about 35 degrees to the camera, the back foot on its toes and the front leg stepping forward with a soft bent knee, one hip pushed out in a strong S-curve, one hand lifting a thin strap with two fingertips at her collarbone, the other arm swinging loosely behind her; chin slightly lowered, eyes locked on the camera.

""" + STUDIO + NL + TAIL

P["bs1_B"] = HEAD + STYLE + NL + BS1_LOCK + f"""

POSE AND FRAMING: full-length, seen from behind at a three-quarter angle, the same woman looking back over her shoulder at the camera with a calm, serious, smouldering expression (no smile), one hand resting at her lower back, one hip pushed out in an elegant S-curve, one leg crossed slightly in front, both bare feet visible, head to feet fully visible, figure centred. The two thin straps run straight down her back to a low scoop at the back; the smooth seamless back, the gently lifted rounded hips and the clean flat leg hems are fully visible: the garment sits smooth and even with no rolls or ridges.

""" + STUDIO + NL + TAIL

P["bs1_C"] = HEAD + STYLE + NL + BS1_LOCK + f"""

POSE AND FRAMING: a close-up of her upper body, framed from just below her nose (only her lips and chin visible) down to her waist, front-facing. With the fingertips of one hand she is adjusting the slider on a thin shoulder strap at her collarbone, the strap clearly visible with its small adjuster; the other arm hangs relaxed. The scoop neckline lies flat and flush against her skin, smooth, with no rolling or gaping. Very sharp on the knit texture, the strap and slider, and the clean edge.

""" + STUDIO + NL + TAIL

P["bs1_D"] = HEAD + STYLE + NL + BS1_LOCK + f"""

POSE AND FRAMING: full-length, standing in a perfect side profile (her left side to the camera, 90 degrees), head turned to look straight at the camera with a calm, serious expression, one arm raised with the hand resting lightly at the back of her neck, the other arm relaxed, both bare feet visible, head to feet fully visible, figure centred. The side profile shows a smooth, flat, sculpted tummy, a defined waist and a softly lifted, rounded back line with the garment sitting smooth and even over them with no rolls, ridges or lines.

""" + STUDIO + NL + TAIL

P["bs1_E"] = HEAD + STYLE + NL + f"""The FIRST attached photo shows the exact model to keep: the same woman with the identical face, very fair porcelain skin, sleek jet-black chin-length bob with a deep side parting, gold studs and slim-athletic figure. Do NOT copy her clothes, pose or background from it.

POSE AND FRAMING: full-length, standing at a slight three-quarter angle to the camera, head to feet fully visible with the hem just above the floor and the toes of neat nude heels visible, figure centred with a little space around. A dynamic editorial pose: one hand on her hip, the other arm relaxed, weight on her back leg, one hip softly pushed out, chin slightly lowered, a calm, serious, self-assured gaze into the camera (no smile). She wears a very fitted, floor-length, long-sleeved dress in a soft, clingy, fine-gauge deep stone-taupe jersey knit that follows her body closely. The dress shows a perfectly smooth, sculpted line from bust to waist to hips to the hem, with absolutely no lines, ridges, bulges or rolls and no visible edges anywhere under the fabric.

""" + STUDIO + NL + TAIL

P["bs1_F"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT (the attached photos show the exact real garment): two seamless, one-piece, scoop-neck body-shaping bodysuits with two thin adjustable spaghetti straps, a smooth tummy-control body and fitted mid-thigh leg openings, one in light warm sand-BEIGE (about #C9B29E) and one in BLACK, matte fine-knit. Reproduce the garments exactly.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the two bodysuits displayed upright as if on invisible mannequins (ghost-mannequin style), side by side with a clear gap, centred, the beige on the left and the black on the right, each shown fully from the straps to the leg hems. Generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp so the knit texture is visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the garment colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere (do not copy any text from the references). No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Exactly two bodysuits. Photorealistic, premium, calm, clean product photography."""

# ------------------------------------------------------------------ shorts
SH_PRODUCT = """PRODUCT (the attached product photos show the exact real garment: reproduce its shape exactly): seamless, high-waisted thigh-shaper SHORTS in light warm BEIGE (about #E0C9AC), matte, fine-knit, smooth stretch nylon-spandex. A wide, smooth, high waistband rises from the hips up over the tummy to just below the bust (the ribcage), with a clean flat top edge that lies flush against the skin; the body of the shorts is smooth over the tummy, waist, hips and thighs and ends in clean flat leg hems at mid-thigh. No visible seams, no lace, no hooks, no logos. The surface is smooth and even: no rolls, no ridges and no lines at the waistband top or the leg hems."""
SH_MODEL = """a NEW model, a different woman from any previous photo: a statuesque, strikingly beautiful Indian supermodel in her late twenties, tall with long legs, a toned athletic body with a defined waist and fuller hips and thighs, a heart-shaped face with sculpted cheekbones, large almond-shaped light-brown eyes with a smouldering, direct gaze, strongly arched brows, full lips with a soft rose-nude gloss and a calm, serious, self-assured expression (no smile). VERY FAIR, luminous ivory-golden skin with a dewy sheen on the shoulders, collarbones and thighs, natural real skin texture. Her hair is sleek, glossy, jet-black, waist-length and straight with a sharp centre parting, falling entirely BEHIND her shoulders and down her back so that her face, neck, shoulders and torso are clear. A small gold stud in each ear."""
SH_TOP = """a fitted, ribbed, ivory cotton-jersey tank crop top that ends above the waistband (the high waistband and the whole shorts are fully visible)"""
SH_LOCK = """The FIRST attached photo shows the exact model and garment to keep: the same woman with the identical face, very fair ivory-golden skin, sleek waist-length jet-black hair with a centre parting worn behind her shoulders, gold studs and athletic figure, wearing the same beige seamless high-waisted shaper shorts with a fitted ribbed ivory tank crop top. Do NOT copy the background or framing from it unless said below. The other attached photos show the real garment (do not copy their models, text, graphics or backgrounds)."""

P["sh_A"] = HEAD + STYLE + f"""

One full-length model, head to feet fully visible INCLUDING both bare feet on the floor, with a little empty space above the head and below the feet, figure centred.

SUBJECT: {SH_MODEL}

{SH_PRODUCT} She wears the shorts with {SH_TOP}.

POSE: a dynamic, sculptural editorial pose: her torso turned about 30 degrees to the camera, her weight on the back leg with the front leg crossed slightly in front and the knee softly bent, one hand hooked with the thumb at the top edge of the waistband at her hip, the other hand running through her hair at the nape; chin slightly lowered, eyes locked on the camera.

""" + STUDIO + NL + TAIL

P["sh_B"] = HEAD + STYLE + NL + SH_LOCK + f"""

POSE AND FRAMING: full-length, seen from behind at a three-quarter angle, the same woman looking back over her shoulder at the camera with a calm, serious, smouldering expression (no smile), one hand resting on her hip, one hip pushed out in an elegant S-curve, both bare feet visible, head to feet fully visible, figure centred. The smooth rounded hips, the lifted line of the back and the smooth thighs are fully visible: the shorts sit smooth and even with no rolls or ridges, the leg hems lying flat and flush with no digging in.

""" + STUDIO + NL + TAIL

P["sh_C"] = HEAD + STYLE + NL + SH_LOCK + f"""

POSE AND FRAMING: a close-up of her torso and hips, framed from just below her bust down to the middle of her thighs, front-facing, her face not visible. One hand rests flat against the high waistband at her side, showing how it holds the tummy smoothly. The wide high waistband, its clean flat top edge lying flush against the skin, the smooth flat tummy and the defined waist are clearly visible. Very sharp on the knit texture and the clean edges.

""" + STUDIO + NL + TAIL

P["sh_D"] = HEAD + STYLE + NL + f"""The FIRST attached photo shows the exact model to keep: the same woman with the identical face, very fair ivory-golden skin, sleek waist-length jet-black hair with a centre parting, gold studs and athletic figure. Do NOT copy her clothes, pose or background from it.

POSE AND FRAMING: full-length, standing at a slight three-quarter angle to the camera, head to feet fully visible with the toes of neat nude heels visible, figure centred with a little space around. A dynamic editorial pose: one hand on her hip, the other hand at her hair, weight on her back leg, one hip softly pushed out, chin slightly lowered, a calm, serious gaze into the camera (no smile). She wears a very fitted, knee-length pencil skirt in a fine, clingy, light ivory jersey with a matching fitted short-sleeve top tucked in. The skirt shows a perfectly smooth, sculpted line over the waist, hips and thighs, with absolutely no lines, ridges, bulges or visible panty or leg-hem edges anywhere under the fabric.

""" + STUDIO + NL + TAIL

P["sh_E"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT: a pair of seamless, high-waisted thigh-shaper shorts in light warm beige (about #E0C9AC), matte fine-knit, shown with the shorts partly turned inside out so that the INSIDE of the crotch gusset is visible: a soft, plain, breathable COTTON crotch panel in a matching light beige, with its clean flat stitched edge, set into the smooth knit body. The outside of the fine-knit fabric is also visible, flowing into the garment.

COMPOSITION: macro-style close-up on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the lower part of the shorts lying in a gentle curve across the frame, the inside crotch panel facing the camera and in sharp focus, centred, generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the garment colour.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere. No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Photorealistic, premium, calm, clean product photography."""

P["sh_F"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT (the attached photos show the exact real garment): two pairs of seamless, high-waisted thigh-shaper shorts, one in light warm BEIGE (about #E0C9AC) and one in BLACK, matte fine-knit, each with a wide smooth high waistband that rises to just below the bust and mid-thigh leg hems. Reproduce the garments exactly.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the two shorts displayed upright as if on invisible mannequins (ghost-mannequin style), side by side with a clear gap, centred, the beige on the left and the black on the right, each shown fully from the waistband top to the leg hems. Generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp so the knit texture is visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the garment colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere (do not copy any text from the references). No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Exactly two pairs of shorts. Photorealistic, premium, calm, clean product photography."""

for k, v in P.items():
    (H / f"{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
