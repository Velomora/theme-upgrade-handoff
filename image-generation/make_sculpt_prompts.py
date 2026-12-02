"""Prompts for the All-in-One Sculpt Bodysuit (detachable straps, strapless-capable) gallery: sculpt_A..F_prompt.txt
A = full-length front, strapless (first, product refs only). B, C, E are locked to A (refs/sculpt_model_A.jpg). D, F are product stills.
python -X utf8 make_sculpt_prompts.py [lock]   ('lock' writes refs/sculpt_model_A.jpg from out/sculpt_A_0.png, or A2/A3 if SRC is given)"""
import pathlib, sys
from PIL import Image
H = pathlib.Path(__file__).parent
SRC = "sculpt_A_0.png"
for a in sys.argv[1:]:
    if a.startswith("src="): SRC = a[4:]
if "lock" in sys.argv:
    im = Image.open(H / "out" / SRC).convert("RGB")
    im.resize((round(im.width * 1400 / im.height), 1400)).save(H / "refs/sculpt_model_A.jpg", quality=90)

PRODUCT = """PRODUCT (the attached product photos show the exact real garment: reproduce it exactly): a seamless, one-piece, all-in-one body-sculpting bodysuit in BEIGE, a warm rosy-taupe beige (about #B89C8F), matte, fine-knit, smooth stretch nylon-spandex with a very subtle knit texture. Its top is a STRAPLESS BANDEAU: a straight-across bust band with a softly gathered, ruched centre panel at the front of the bust and a clean, flat, flush top edge. It continues as a smooth high-waisted tummy-control body down to a pair of fitted, mid-thigh-length leg openings (like cycling shorts), ending in a clean flat hem a hand's width above the knee. No visible seams, no hooks, no lace. Thin, matching adjustable straps exist but are DETACHED in this picture (strapless). The surface is smooth and even from bust to thigh: no rolls, no bulges, no ridges and no lines at the top edge, the waist or the leg hems; the edges lie flat against the skin."""
MODEL = """a NEW model, a different woman from any previous photo: a strikingly beautiful Indian woman in her early thirties, a top international commercial model with a naturally curvy, confident figure (full bust, defined waist, rounded hips). FAIR, luminous warm-wheatish skin with a golden undertone and a healthy glow, natural real skin texture, no plastic look. An oval face with high cheekbones, large warm hazel-brown eyes with long natural lashes, softly arched brows, a straight nose, full lips with a radiant natural smile, a long neck. Polished natural makeup. Long dark-brown hair in a soft, loose side braid falling over her back (behind her shoulders), so that her neck, shoulders and collarbones are completely clear. Small gold hoop-free studs only."""
STUDIO = """STUDIO: seamless soft tonal warm-greige paper backdrop (about #D8D0C8) running down to the floor with no horizon line, a large soft key light from camera-left that sculpts the body with gentle graduated shading, plus soft fill, only a faint soft shadow on the floor and an evenly lit backdrop. Medium-format camera, 85mm lens look, very sharp on face, skin and fabric, natural film-like grade, very fine grain. Only neutral colours (light grey, stone, cream, oat, charcoal) plus the natural skin tone and the garment colour."""
TAIL = """Tasteful, modest, calm, elegant, completely non-sexual commercial product photography for an online shapewear store. STRICT RULES: a luxury SKIMS-campaign look, never a smiling catalogue look; no text, letters, logos or watermark anywhere (do not copy any text or graphics from the reference photos). No props. No bright or saturated colours, no pink, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, two feet. Natural real skin texture, no plastic look. Photorealistic and premium."""
HEAD = "A premium fashion-brand e-commerce studio photograph in the style of a Skims product page. Portrait 4:5 frame.\n\n"
LOCK = """The FIRST attached photo shows the exact model and garment to keep: the same woman with the identical face, very fair ivory-golden skin, sleek glossy wet-look low ponytail, gold studs and athletic-curvy figure, wearing the same beige strapless bandeau all-in-one sculpting bodysuit. Do NOT copy the background or framing from it unless said below. The other attached photos show the real garment (do not copy their models, text or backgrounds)."""

P = {}
P["A"] = HEAD + f"""One full-length model, standing, facing the camera, head to feet fully visible INCLUDING both bare feet on the floor, with clear empty floor space below the feet and a little empty space above the head, figure centred.

SUBJECT: {MODEL}

{PRODUCT} She wears ONLY this bodysuit.

POSE: a relaxed, natural, confident stance: weight on one leg, a gentle S-curve, one hand resting lightly on her hip, the other arm loose, shoulders soft and relaxed, a warm smile straight into the camera.

""" + STUDIO + "\n\n" + TAIL

P["B"] = HEAD + LOCK + f"""

POSE AND FRAMING: full-length, seen from behind at a three-quarter angle (about 120 degrees from the front), the same woman looking back over her shoulder at the camera with a calm, serious, smouldering expression (no smile), one hand lifting her sleek ponytail, her hips pushed out in a strong S-curve with one leg crossed slightly in front, head to feet fully visible including both bare feet on the floor, figure centred. The two thin, matching beige adjustable straps are now ATTACHED and cross over each other in an X between her shoulder blades, as a criss-cross wear style, running up over her shoulders to the front of the bust band. The smooth seamless back, the lifted rounded hips and the clean flat leg hems are fully visible: the garment sits smooth and even with no rolls or ridges. Her sleek low ponytail falls over one shoulder so it does not hide the back.

""" + STUDIO + "\n\n" + TAIL

P["C"] = HEAD + LOCK + f"""

POSE AND FRAMING: a close-up of her torso, framed from just below her nose (only her lips and chin visible) down to her upper thighs, front-facing. With the fingers of one hand she is clipping a thin, matching beige adjustable strap onto the top edge of the bust band at the front, showing that the straps detach; the other strap is still hanging loose from her shoulder, and her other arm hangs relaxed. The bandeau top edge lies flat and flush against her skin with no rolling, and the ruched centre of the bust band is clearly visible. Very sharp on the knit texture, the strap clip and the flat edge.

""" + STUDIO + "\n\n" + TAIL

P["D"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT: the top edge of a beige (warm rosy-taupe, about #B89C8F), matte, fine-knit, seamless strapless bandeau bodysuit, shown turned partly inside out so that the INSIDE of the top band is visible: a clear, translucent SILICONE GRIP LINING runs as a continuous band, about 2 cm wide, along the inside of the top edge, made of fine, evenly spaced, slightly glossy silicone grip lines. The outside of the fine-knit fabric with the softly gathered bust band is also visible, flowing into the garment.

COMPOSITION: macro-style close-up on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the garment's top edge lying in a gentle curve across the frame, the inside band turned up toward the camera and in sharp focus, centred, generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, a gentle sheen on the silicone only, very soft shadows, medium-format macro quality, extremely sharp. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the garment colour.

STRICT RULES: a luxury SKIMS-campaign look, never a smiling catalogue look; no text, letters, numbers, logos or watermark anywhere. No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Photorealistic, premium, calm, clean product photography."""

P["E"] = HEAD + LOCK + f"""

POSE AND FRAMING: full-length, standing at a slight three-quarter angle to the camera, head to feet fully visible with the hem just clear of the floor and the toes of neat nude heels visible, figure centred with a little space around. A dynamic editorial pose: one hand on her hip, the other arm relaxed, weight on her back leg, one hip softly pushed out, chin slightly lowered, a calm, serious, self-assured gaze into the camera (no smile). She wears a fitted, floor-length STRAPLESS column dress in a heavy, matte, fully lined deep stone-taupe crepe, with a clean straight-across neckline that sits level with (not below) the top of the bodysuit, so no band or edge shows at the neckline. The dress follows a smooth, sculpted line from bust to waist to hips to the floor, with absolutely no lines, ridges, bulges or visible seams anywhere under the fabric: nothing shows from the garment underneath. Her shoulders and arms are bare, no jewellery except the small studs.

""" + STUDIO + "\n\n" + TAIL

P["F"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT (the attached photos show the exact real garment): two seamless, one-piece, strapless-capable all-in-one body-sculpting bodysuits, one in BEIGE (a warm rosy-taupe beige, about #B89C8F) and one in BLACK, matte fine-knit, each with a straight-across bandeau bust band with a softly gathered ruched centre, a smooth high-waisted body and mid-thigh leg openings, each with two thin matching adjustable straps lying loose beside it. Reproduce the garments exactly.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the two bodysuits displayed upright as if on invisible mannequins (ghost-mannequin style), side by side with a clear gap, centred, the beige on the left and the black on the right, each shown fully from bust band to leg hem with the straps detached and placed in a neat loose curl in front of each. Generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp so the knit texture is visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the garment colours.

STRICT RULES: a luxury SKIMS-campaign look, never a smiling catalogue look; no text, letters, numbers, logos or watermark anywhere (do not copy any text from the references). No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Exactly two bodysuits. Photorealistic, premium, calm, clean product photography."""

if (H / "sculpt_A3_prompt.txt").exists(): P["A"] = (H / "sculpt_A3_prompt.txt").read_text(encoding="utf-8")   # approved luxury hero prompt (hand-edited from A2)
for k, v in P.items():
    (H / f"sculpt_{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
