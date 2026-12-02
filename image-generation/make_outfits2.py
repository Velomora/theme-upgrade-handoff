"""Three outfit tile photos with the whole face visible, editorial models (4:5). python -I -X utf8 make_outfits2.py"""
import subprocess, sys, pathlib, glob
H = pathlib.Path(__file__).parent

HEAD = "A premium fashion-brand studio portrait for a website collection tile. Portrait 4:5 frame. A high-fashion campaign look in the spirit of a luxury shapewear brand; the model clearly looks like a professional editorial model.\n\n"
TAIL = """
STUDIO: a clean, bright, completely seamless light stone-grey paper backdrop, the tone #E7E3DD (soft light warm grey, almost ivory, neutral, no pink, no peach cast), one smooth evenly lit surface filling the frame with NO wall corner, NO vertical edge, NO floor line, NO horizon. One large, soft, bright key light from camera-left that sculpts her face beautifully, with a gentle soft shadow on the right. Medium-format camera, 85mm lens, extremely sharp on her eyes, skin and fabric, very fine film grain, neutral warm grade.

STRICT RULES: no text, letters, logos or watermark anywhere. No props. No bright or saturated colours, no pink, no peach, no gradients or coloured light. No jewellery, no bindi, no traditional costume. Correct anatomy: exactly five fingers on each hand, natural proportions, symmetrical face. Photorealistic, premium, calm, expensive-looking.
"""
LOOK = "Polished but natural: a soft luminous skin finish, real skin texture with fine pores, subtle natural makeup, healthy glossy hair. Her whole face is visible and beautifully lit. "

JOBS = {
    "out2_uplift": HEAD + "SUBJECT: a stunning Indian woman, late twenties, a professional high-fashion editorial model, tall and slim with warm deep-brown skin, a sculpted face with high cheekbones, large dark eyes, defined eyebrows and full lips, hair sleek in a low bun. " + LOOK + """
OUTFIT: a plain, elegant ivory satin strapless gown with a clean straight neckline that sits perfectly smooth and secure against her chest, nothing slipping.
POSE: standing front-on with a slight turn, shoulders back, chin slightly lifted, a calm confident direct gaze to the camera, one hand resting lightly against the satin at her hip, the other arm relaxed. Elegant and unforced.
FRAMING: from the top of her head down to the hips, her face in the upper part of the frame, the strapless neckline and bare shoulders clearly visible.
""" + TAIL,
    "out2_tape": HEAD + "SUBJECT: a stunning Indian woman, early thirties, a professional high-fashion editorial model with light wheatish skin, an elegant oval face, almond dark eyes, strong eyebrows and softly full lips, long dark wavy hair worn loose over her shoulders. " + LOOK + """
OUTFIT: a plain charcoal satin dress with a deep plunging V neckline falling to her ribcage, sitting perfectly smooth and flat against her chest, elegant and secure.
POSE: standing front-on, shoulders back, chin level, a calm confident direct gaze to the camera, one hand lightly touching the edge of the neckline at her collarbone, the other arm relaxed. Elegant and unforced.
FRAMING: from the top of her head down to the waist, her face in the upper part of the frame, the deep V neckline clearly visible.
""" + TAIL,
    "out2_shape": HEAD + "SUBJECT: a stunning Indian woman, late twenties, a professional high-fashion editorial model with warm wheatish-medium skin, a natural curvy hourglass figure, a striking face with strong cheekbones, deep dark eyes and defined eyebrows, and a sleek chin-length black bob. " + LOOK + """
OUTFIT: a plain fitted sand-ivory satin bodycon midi dress with thin straps, the fabric skimming her waist, hips and thighs with a perfectly smooth, line-free silhouette.
POSE (quiet and sculptural): a three-quarter turn with her weight on one hip, one hand resting lightly on her hip, her face turned toward the camera with a calm confident direct gaze, chin slightly lifted. The smooth line of her waist and hips is clearly visible.
FRAMING: from the top of her head down to mid-thigh, the whole figure filling the frame, her face visible in the upper part.
""" + TAIL,
}
for n, t in JOBS.items():
    (H / f"{n}_prompt.txt").write_text(t, encoding="utf-8")

def run(n):
    return subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(H / "gemini.py"), n, str(H / f"{n}_prompt.txt"), "--ratio", "4:5"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

for attempt in range(4):
    todo = [n for n in JOBS if not glob.glob(str(H / "out" / f"{n}_*.png"))]
    if not todo:
        break
    procs = [(n, run(n)) for n in todo]
    for n, p in procs:
        out, _ = p.communicate(timeout=520)
        print(attempt, n, "->", out.strip()[:40])
print({n: bool(glob.glob(str(H / "out" / f"{n}_*.png"))) for n in JOBS})
