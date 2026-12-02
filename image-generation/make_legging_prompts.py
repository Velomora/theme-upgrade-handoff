"""Prompts for the One-Seam Shaping Fleece Legging gallery (handle one-seam-shaping-fleece-legging-brown-color): lg_A..G_prompt.txt
Sheer, fleece-lined, footless tights/leggings (bare-leg illusion) with a high-compression high waistband and a V-hip panel; Black and Brown; sizes S-4XL. Text-only (no product refs needed).
lg_A hero (black, model 1)   lg_B coat walk (locked to A)   lg_C brown shade on a deeper-skin model 2 (independent)
lg_D waistband close-up (locked)   lg_E back V-hip (locked)   lg_F fleece lining macro   lg_G black + brown flat-lay
python -X utf8 make_legging_prompts.py [lock]   ('lock' writes refs/lg_model_A.jpg from out/lg_A_0.png)"""
import pathlib, sys
from PIL import Image
H = pathlib.Path(__file__).parent
if "lock" in sys.argv:
    im = Image.open(H / "out/lg_A_0.png").convert("RGB")
    im.resize((round(im.width * 1400 / im.height), 1400)).save(H / "refs/lg_model_A.jpg", quality=90)

STYLE = """STYLE: a luxury winter campaign photograph in the exact spirit of a SKIMS campaign: quiet luxury, sculptural, tonal and high-end, with confident, editorial, high-fashion styling and expensive retouching (never a smiling catalogue or marketplace look)."""
STUDIO = """STUDIO: seamless soft tonal warm-greige paper backdrop (about #D8D0C8) running down to the floor with no horizon line, a large soft key light from camera-left that sculpts the figure with gentle graduated shading, plus soft fill, only a faint soft shadow on the floor and an evenly lit backdrop. Medium-format camera, 85mm lens look, very sharp on face, skin and fabric, natural film-like grade, very fine grain. Only neutral colours (light grey, stone, cream, ivory, camel, charcoal, black) plus the natural skin tone and the garment colour."""
TAIL = """Tasteful, modest, calm, elegant, completely non-sexual commercial fashion photography for an online store. STRICT RULES: a luxury SKIMS-campaign look, never a smiling catalogue look; no text, letters, logos or watermark anywhere. No props other than described. No bright or saturated colours, no pink, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, two feet. Natural real skin texture, no plastic look. Photorealistic and premium."""
HEAD = "A premium fashion-brand e-commerce studio photograph in the style of a Skims product page. Portrait 4:5 frame.\n\n"
NL = chr(10) * 2

PRODUCT_BLACK = """PRODUCT: the Velomora one-seam shaping fleece legging in BLACK: sheer, soft, matte, fine-knit, fleece-lined footless tights that read as semi-sheer, a soft sheer black through which a hint of the skin tone shows, giving a bare-leg illusion with a smooth second-skin finish and no shine; a wide, flat, opaque black HIGH-COMPRESSION WAISTBAND about 12 cm tall that sits at the natural waist and lies completely flat and smooth over the tummy with no rolling and no ridge at its top edge; a smooth seam-free leg with a fitted ankle that ends at the ankle bone (footless, the feet are bare or in boots); a subtle V-shaped hip panel at the back that lifts the hips. The legs are perfectly smooth with no wrinkles at the knees, no bagging and no visible seams."""
PRODUCT_BROWN = """PRODUCT: the Velomora one-seam shaping fleece legging in BROWN: sheer, soft, matte, fine-knit, fleece-lined footless tights in a sheer warm tan-brown that blends with her own deep skin tone so the legs look naturally bare, with a smooth second-skin finish and no shine; a wide, flat, opaque brown HIGH-COMPRESSION WAISTBAND about 12 cm tall at the natural waist, lying completely flat and smooth with no rolling; a smooth seam-free leg with a fitted ankle that ends at the ankle bone (footless); the legs perfectly smooth with no wrinkles, no bagging and no visible seams."""
MODEL_A = """a NEW model, a different woman from any previous photo: a statuesque, strikingly beautiful Indian supermodel in her mid twenties, tall and long-limbed with a slim-athletic body, a defined waist and rounded hips, a sculpted heart-shaped face with high cheekbones, large dark almond eyes with a fierce, direct gaze, strong straight brows, full lips with a muted nude gloss and a calm, serious, self-assured expression (no smile). FAIR-WHEATISH, luminous skin with a golden undertone and a dewy sheen, natural real skin texture. Her hair is a sleek, glossy, jet-black PIXIE crop, short at the sides and back with a slightly longer swept-back top. A small gold hoop-free stud in each ear."""
MODEL_B = """a NEW model, a different woman from any previous photo: a statuesque, strikingly beautiful Indian supermodel in her late twenties with DEEP BROWN skin (a rich, warm, medium-deep brown with a golden-bronze undertone and a dewy sheen), tall with long legs, a toned curvy body with a defined waist and full hips and thighs, a sculpted oval face with high cheekbones, large dark eyes with a smouldering, direct gaze, strong arched brows, full lips with a muted warm-nude gloss and a calm, serious, self-assured expression (no smile). Her hair is sleek, glossy, jet-black, pulled into a high, tight ponytail that falls straight down her back. A small gold stud in each ear."""
LOCK = """The FIRST attached photo shows the exact model and tights to keep: the same woman with the identical face, fair-wheatish skin, sleek jet-black pixie crop, gold studs and slim-athletic figure, wearing the same sheer black fleece-lined footless tights with a wide high waistband. Do NOT copy the background, pose, framing or clothes from it unless said below."""

P = {}
P["A"] = HEAD + STYLE + f"""

One full-length model, head to feet fully visible INCLUDING her boots, with a little empty floor space below and a little empty space above the head, figure centred.

SUBJECT: {MODEL_A}

{PRODUCT_BLACK}

OUTFIT: the black tights with a cropped, chunky, soft ivory knit sweater with long sleeves that ends about 3 cm above the top of the waistband (so the whole high waistband is visible), and sleek black pointed leather ankle boots with a low block heel.

POSE: a dynamic, sculptural editorial pose: her torso turned about 25 degrees, weight on the back leg with the front leg crossed slightly in front and the knee softly bent, one hip pushed out in an S-curve, one hand tugging at the cuff of the sweater and the other hand at her hip; chin slightly lowered, eyes locked on the camera.

""" + STUDIO + NL + TAIL

P["B"] = HEAD + STYLE + NL + LOCK + """

OUTFIT, POSE AND FRAMING: full-length, mid-stride walking toward the camera with a long confident step, head to feet fully visible including her boots, figure centred. She wears the same sheer black fleece-lined tights under a long, heavy, camel wool coat worn open, which swings back with the movement and shows the tights from the hips down, over the same cropped ivory chunky knit sweater, with the black pointed ankle boots. Her gaze is fierce and direct (no smile). The tights stay perfectly smooth on the moving legs with no wrinkles at the knees.

""" + STUDIO + NL + TAIL

P["C"] = HEAD + STYLE + f"""

One full-length model, head to feet fully visible INCLUDING both feet in nude pointed heels, with a little empty floor space below and a little empty space above the head, figure centred.

SUBJECT: {MODEL_B}

{PRODUCT_BROWN}

OUTFIT: the brown tights with a short, tailored, charcoal-grey wool mini skirt (so the thighs and legs in the tights are clearly visible), a fitted ivory ribbed long-sleeve top and nude pointed heels. The tights blend into her skin tone so seamlessly that the legs look naturally bare.

POSE: a poised, sculptural editorial stance: her torso turned about 20 degrees, one foot crossed in front of the other on its toes, one hand resting at her waist and the other relaxed; chin slightly lowered, eyes locked on the camera.

""" + STUDIO + NL + TAIL

P["D"] = HEAD + STYLE + NL + LOCK + """

POSE AND FRAMING: a close-up of her torso and hips, framed from just below her bust down to the middle of her thighs, front-facing, her face not visible. She wears the same cropped ivory chunky knit sweater ending above the waistband. One hand rests flat against the high waistband at her side. The wide high waistband, its clean flat top edge lying flush against her skin, the smooth flat tummy, the defined waist and the smooth sheer fleece-lined legs are clearly visible. Very sharp on the knit texture and the clean edge.

""" + STUDIO + NL + TAIL

P["E"] = HEAD + STYLE + NL + LOCK + """

POSE AND FRAMING: full-length, seen from behind at a three-quarter angle, looking back over her shoulder at the camera with a calm, serious, smouldering expression (no smile), one hand at the back of her neck, the other at her lower back, one hip pushed out in an S-curve, in the black pointed ankle boots, head to feet fully visible, figure centred. She wears the same cropped ivory chunky sweater. The high waistband sits smooth at her waist and the V-shaped hip panel of the tights gives a smooth, lifted, rounded line over the hips and backside, with no wrinkles, no sagging and no visible seams on the legs.

""" + STUDIO + NL + TAIL

P["F"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT: a pair of sheer black fleece-lined footless tights shown with the leg turned partly INSIDE OUT so that the soft thermal lining is clearly visible: a plush, dense, soft, napped baby-fleece lining in a warm cream-tan on the inside, contrasting with the sheer, fine-knit black outer fabric on the outside, and a short length of the wide, flat black high waistband in the frame.

COMPOSITION: a macro-style close-up on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line): the tights lying in a gentle curve across the frame, the turned-out fleece lining in sharp focus and filling the centre of the frame, with the sheer black outer fabric flowing away from it; centred, generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, a gentle sheen on the sheer fabric only, very soft shadows, medium-format macro quality, extremely sharp so the fleece fibres and the fine knit are clearly visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the garment colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere. No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Photorealistic, premium, calm, clean product photography."""

P["G"] = """A premium fashion-brand e-commerce product still-life in the style of a Skims product page: the product alone, no model, no hands, no body. Portrait 4:5 frame.

PRODUCT: two pairs of fleece-lined footless tights, each neatly folded into a soft rectangular stack about 30 cm wide so that the wide, flat, high waistband is folded on top: one pair in sheer BLACK with an opaque black waistband, and one pair in sheer warm tan-BROWN with an opaque brown waistband; the sheer fine-knit fabric with a visible soft fleece lining at the folds.

COMPOSITION: on a seamless, very light neutral warm-grey surface that curves up into a matching backdrop (no horizon line), seen from a gentle high angle: the black stack and the brown stack side by side with a clear gap, centred, the brown stack slightly in front. Generous empty space above and below (for labels to be added later).

LIGHT: soft, large-source daylight from the upper left, very soft shadows, medium-format macro quality, extremely sharp so the knit and fleece texture are visible. Muted, natural grade, very fine grain. Only neutral colours (light grey, stone, cream) plus the garment colours.

STRICT RULES: no text, letters, numbers, logos or watermark anywhere. No other props, no hands, no body. No bright or saturated colours, no pink, no gradients or coloured light. Exactly two folded pairs. Photorealistic, premium, calm, clean product photography."""

for k, v in P.items():
    (H / f"lg_{k}_prompt.txt").write_text(v, encoding="utf-8")
print("prompts written:", ", ".join(P))
