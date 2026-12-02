"""Prompts for the Velomora Gym Athleisure Set (handle shapewear-kit-bundle: sculpting bodysuit + reusable silicone nipple covers) gallery: gk_*_prompt.txt
Stills first (use local refs only, no download needed): gk_E covers + press, gk_F washing.
Model shots (gk_A hero, gk_B movement, gk_C torso detail, gk_D back) and gk_G flat-lay need the kit bodysuit refs (live photos, need the founder's OK to download).
python -X utf8 make_gymkit_prompts.py"""
import pathlib
H = pathlib.Path(__file__).parent

COVERS = """PRODUCT (the attached photo shows the exact real product: reproduce it exactly): reusable, round, medical-grade silicone nipple covers: smooth, matte, skin-toned discs, about the width of a palm (8 to 10 cm), very slightly domed in the middle and extremely thin and tapered at the rim, the edge thinning out to almost nothing. Shades: a light NUDE (a warm light tan-beige) and a deeper CARAMEL (a warm medium-brown). No adhesive look, no gloss, no rings, no holes. Do NOT copy any text or background from the reference."""
LIGHT = """LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream, oat) plus the product colours and the skin tone."""
RULES = """STRICT RULES: no text, letters, numbers, logos or watermark anywhere. No other props, no jewellery, no face, no torso. Correct anatomy: exactly five fingers on each hand. No bright or saturated colours, no pink, no gradients or coloured light. Photorealistic, premium, calm, clean product photography."""

P = {}
P["E"] = f"""A premium fashion-brand e-commerce product still-life in the style of a Skims product page. Portrait 4:5 frame.

{COVERS}

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): two pairs of covers, a pair in Nude and a pair in Caramel, lying flat in a calm staggered arrangement, centred. A single fair, elegant fingertip (index finger, short clean natural nail, hand entering from the top of the frame) presses gently into the middle of one Nude cover, making the soft silicone dimple and flex under the pressure to show how soft and flexible it is. Generous empty space around (for labels to be added later). Only a fingertip and part of the finger visible, no face, no body.

""" + LIGHT + "\n\n" + RULES

P["F"] = f"""A premium fashion-brand e-commerce product still-life in the style of a Skims product page. Portrait 4:5 frame.

{COVERS}

COMPOSITION: on a seamless, very light neutral warm-grey surface with a pale cream linen texture: a pair of Nude covers and a pair of Caramel covers resting on the linen, and above them a gentle, thin stream of clear running water falling from the top edge of the frame onto the Nude pair, with small clear droplets and a soft wet sheen on the silicone, showing that they are washable and reusable. No faucet or fixture visible, only the stream of water entering from the top of the frame. Centred, generous empty space around (for labels to be added later).

""" + LIGHT + "\n\n" + RULES

for k, v in P.items():
    (H / f"gk_{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
