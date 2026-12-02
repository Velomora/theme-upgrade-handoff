"""Prompts for the Bridal Confidence Kit gallery (handle bridal-confidence-kit: medical-grade nipple covers + Rabbit Bunny Ups lift + strapless adhesive bra + full-body shapewear bodysuit).
gb_A  bride getting ready: beige strapless shaper + wine lehenga skirt, choli on her arm, Nude covers held up (first, product refs only)
gb_B  back view in the finished look: backless choli (locked to A)      gb_C reception gown (locked)      gb_D fitted saree (locked)
gb_E  the four pieces flat-lay (stills of each piece as refs)
The 'which piece for which function' and 'choose three sizes' cards are drawn in HTML (make_bridal_slides.py).
python -X utf8 make_bridal_prompts.py [lock]   ('lock' writes refs/gb_model_A.jpg from out/gb_A_0.png)"""
import pathlib, sys
from PIL import Image
H = pathlib.Path(__file__).parent
if "lock" in sys.argv:
    src = [a.split("=", 1)[1] for a in sys.argv if a.startswith("src=")] or ["gb_A_0.png"]
    im = Image.open(H / "out" / src[0]).convert("RGB")
    im.resize((round(im.width * 1400 / im.height), 1400)).save(H / "refs/gb_model_A.jpg", quality=90)

STYLE = """STYLE: a luxury bridal campaign photograph where a SKIMS campaign meets high-end Indian couture: quiet luxury, sculptural, tonal and high-end, confident and regal, with expensive retouching (never a smiling catalogue or marketplace look)."""
STUDIO = """STUDIO: seamless soft tonal warm-greige paper backdrop (about #D8D0C8) running down to the floor with no horizon line, a large soft key light from camera-left that sculpts the figure with gentle graduated shading, plus soft fill, only a faint soft shadow on the floor and an evenly lit backdrop. Medium-format camera, 85mm lens look, very sharp on face, skin, jewellery and fabric, natural film-like grade, very fine grain. Only neutral colours (light grey, stone, cream, oat, ivory, charcoal) plus the natural skin tone, the deep wine red and the gold of the bridal wear."""
TAIL = """Tasteful, modest, calm, elegant, completely non-sexual commercial photography for an online store. STRICT RULES: a luxury look, never a smiling catalogue look; no text, letters, logos or watermark anywhere (do not copy any text, graphics, models or backgrounds from the reference photos). No props other than described. No bright or saturated colours, no pink, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand. Natural real skin texture, no plastic look. Photorealistic and premium."""
HEAD = "A premium fashion-brand e-commerce studio photograph in the style of a Skims product page. Portrait 4:5 frame.\n\n"
NL = chr(10) * 2

MODEL = """a NEW model, a different woman from any previous photo: a breathtakingly beautiful Indian bride in her mid twenties, a top international bridal model, tall and regal with a slim, graceful figure and a defined waist. VERY FAIR, luminous ivory skin with a warm golden undertone and a dewy glow, natural real skin texture. A refined oval face with high cheekbones, large dark kohl-lined almond eyes with a subtle winged liner, softly arched sculpted brows, a straight delicate nose, full lips in a deep matte wine-red lipstick, and a calm, serious, regal expression (no smile). Her dark hair is in a sleek, centre-parted low bun at the nape, with a fine gold maang tikka at the parting. Bridal jewellery in gold: a fine kundan choker necklace and a pair of gold jhumka earrings."""
LOCK = """The FIRST attached photo shows the exact bride to keep: the same woman with the identical face, very fair ivory skin, deep wine-red lips, sleek centre-parted low bun with the gold maang tikka, gold choker and jhumka earrings, and slim graceful figure. Do NOT copy her clothes, pose, framing or background from it unless said below."""
LEHENGA = """a heavy, structured, floor-length lehenga skirt in deep wine-red (#6A1228) raw silk with a broad hand-embroidered gold zari border at the hem, a high waist with a thin gold drawstring"""

P = {}
P["A"] = HEAD + STYLE + f"""

One full-length model, standing, from the top of her head to the hem of her lehenga fully visible, with a little empty space above the head and below the hem, figure centred.

SUBJECT: {MODEL}

OUTFIT: she is getting ready for her wedding. She wears {LEHENGA}, worn over the lower half of a seamless beige strapless bodysuit; ABOVE the lehenga waist she wears ONLY the upper part of that bodysuit: a smooth, matte, fine-knit beige (about #B89C8F) strapless bandeau bust band with a softly gathered ruched centre and a clean flat flush top edge, continuing as a smooth tummy-control body down into the skirt, so her bare shoulders, arms and collarbones and the smooth beige torso above the waist are visible. (The attached product photos show the exact bodysuit: reproduce its bandeau top exactly.) The matching wine-red choli, a short blouse with gold embroidery and a gold dori tie, hangs draped over her left forearm.

THE KIT: in her right hand she holds up a pair of reusable silicone nipple covers: two thin, flat, round, matte, skin-toned discs about 9 cm wide in the light NUDE shade (a warm light tan-beige), seen flat-on to the camera, pinched between her thumb and fingers at about shoulder height beside her face; the discs do NOT touch her body.

POSE: a regal, upright, elegant stance with a slight S-curve, her torso turned about 20 degrees, chin slightly lowered, eyes locked on the camera with a calm, serious gaze.

""" + STUDIO + NL + TAIL

P["B"] = HEAD + STYLE + NL + LOCK + f"""

OUTFIT, POSE AND FRAMING: full-length, seen from directly behind with her head turned over her shoulder to the camera with a calm, serious, regal expression (no smile), head to hem fully visible, figure centred. She now wears the finished bridal look: {LEHENGA}, with the matching wine-red choli with gold embroidery: a short, BACKLESS blouse whose back is completely open from the nape to the waist, held by only two thin gold dori ties, one at the neck and one at the middle of her back. Her bare back is smooth and clean with absolutely nothing on it: no band, no straps, no bra line, no tape, no marks. A long sheer ivory dupatta with a gold border drapes over one arm. Her low bun and maang tikka are visible from behind.

""" + STUDIO + NL + TAIL

P["C"] = HEAD + STYLE + NL + LOCK + f"""

OUTFIT, POSE AND FRAMING: full-length, standing at a slight three-quarter angle, head to hem fully visible with the toes of nude heels just visible, figure centred. A dynamic editorial pose: one hand on her hip, the other arm relaxed, weight on her back leg, chin slightly lowered, a calm, serious, regal gaze at the camera (no smile). She wears a floor-length, fitted, sleeveless halter-neck reception gown in heavy matte champagne-ivory satin-crepe with a deep plunging V neckline to the middle of her chest, a fitted mermaid silhouette that follows her body from bust to waist to hips and flares gently at the knee. The gown shows one perfectly smooth, sculpted line from bust to hip, with the neckline lying flat against her chest and absolutely no lines, ridges, bulges or visible edges anywhere under the fabric: nothing shows from the garments underneath. Her hair, tikka and jewellery stay the same.

""" + STUDIO + NL + TAIL

P["D"] = HEAD + STYLE + NL + LOCK + f"""

OUTFIT, POSE AND FRAMING: full-length, standing at a slight three-quarter angle, head to hem fully visible, figure centred. A regal editorial pose: one hand holding the pleats at her hip, the other arm relaxed, chin slightly lowered, a calm, serious gaze at the camera (no smile). She wears a fitted, modern-drape ivory raw-silk saree with a broad gold zari border, draped neatly with crisp pleats and the pallu falling from her left shoulder over her arm, with a fitted sleeveless ivory blouse with a V neckline. The saree sits smooth and sculpted over her waist and hips with absolutely no lines, ridges or bulges under the fabric and nothing showing at the blouse neckline: nothing shows from the garments underneath.

""" + STUDIO + NL + TAIL

P["E"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT (the attached four photos show the exact real pieces of the kit, reproduce each exactly and do NOT copy any background): the Velomora Bridal Confidence Kit with four pieces: (1) a seamless beige strapless bandeau full-body shaping bodysuit (warm rosy-taupe beige, ruched centre bust band, mid-thigh legs), laid flat and smoothed, with its two thin adjustable straps lying loose beside it; (2) a strapless silicone adhesive bra: a pair of two moulded beige fabric cups joined by a clear front clasp, one cup turned to show its inside with the dotted silicone grip; (3) the Rabbit Bunny Ups breast lift: two round beige pads each with a bunny-ear tab, one turned to show its inside with a central circle and six small hearts; (4) the reusable medical-grade silicone nipple covers: thin, flat, round, matte discs, a pair in Nude and a pair in Caramel.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line), seen from a high angle: the bodysuit laid flat in the centre-back of the frame, and arranged neatly around it in the foreground the adhesive bra on the left, the Bunny Ups on the right and the pairs of covers in front, everything calm, well spaced and not overlapping. Generous empty space around (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the product colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere. No other props, no hands, no body, no flowers, no box. No bright or saturated colours, no pink, no gradients or coloured light. Exactly four pieces. Photorealistic, premium, calm, clean product photography."""

for k, v in P.items():
    (H / f"gb_{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
