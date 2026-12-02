"""Four outfit-led tile photos (new Indian models, 4:5) for "What are you dressing for?". python -I -X utf8 make_outfits.py"""
import subprocess, sys, pathlib, glob
H = pathlib.Path(__file__).parent

HEAD = "A premium fashion-brand studio photograph for a website collection tile. Portrait 4:5 frame. Skims-style quiet luxury studio look.\n\n"
STUDIO = """
STUDIO: a clean, bright, completely seamless light stone-grey paper backdrop, the tone #E7E3DD (a soft light warm grey, almost ivory, neutral, no pink, no peach cast), one smooth evenly lit surface filling the whole frame behind her with NO wall corner, NO vertical edge, NO floor line and NO horizon, only a very faint natural fall-off. One large, soft, bright key light from camera-left, clean and luminous, low-contrast shadow on the right. Medium-format camera, 85mm lens, extremely sharp on skin and fabric, very fine film grain, neutral warm grade. Real skin with visible fine texture and a soft healthy sheen, no plastic or airbrushed look, minimal makeup, no jewellery, no bindi, no traditional costume.

STRICT RULES: no text, letters, logos or watermark anywhere. No props. No bright or saturated colours, no pink, no peach, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, natural proportions, the outfit fits smoothly with natural fabric folds. Photorealistic, premium, calm, expensive-looking.
"""

JOBS = {
    "out_uplift": HEAD + """SUBJECT: an Indian woman, late twenties, an editorial high-fashion model, tall and slim with warm deep-brown skin, hair sleek in a low bun. She wears a plain, elegant ivory satin strapless gown with a clean straight neckline that sits perfectly smooth and secure against her chest, nothing slipping. POSE: standing front-on, shoulders back, chin level, one hand resting lightly against the satin at her hip, the other arm relaxed. The strapless neckline and her bare shoulders and collarbones are the focus.
FRAMING: cropped from just below the nose (only lips and chin visible) down to mid-thigh, the neckline centred.
""" + STUDIO,
    "out_tape": HEAD + """SUBJECT: an Indian woman, early thirties, an editorial high-fashion model with light wheatish skin and long dark wavy hair worn loose behind her shoulders. She wears a plain charcoal satin dress with a deep plunging V neckline that falls to her ribcage, sitting perfectly smooth and flat against her chest, elegant and secure. POSE: standing front-on, shoulders back, chin level, one hand lightly touching the edge of the neckline at her collarbone, the other arm relaxed. The deep V and her collarbones are the focus.
FRAMING: cropped from just below the nose (only lips and chin visible) down to the waist-hip, the V neckline centred.
""" + STUDIO,
    "out_shape": HEAD + """SUBJECT: an Indian woman, late twenties, an editorial high-fashion model with warm wheatish-medium skin, a natural curvy hourglass figure and a sleek chin-length black bob. She wears a plain fitted sand-ivory satin bodycon midi dress with thin straps, the fabric skimming her waist, hips and thighs with a perfectly smooth, line-free silhouette. POSE (quiet and sculptural): a side-profile to three-quarter view, one hand resting lightly on her hip, shoulders relaxed, face turned away and mostly out of frame. The smooth line of her waist and hips is the focus.
FRAMING: cropped from the collarbone down to mid-thigh, the figure filling the frame.
""" + STUDIO,
    "out_covers": HEAD + """SUBJECT: an Indian woman, mid twenties, an editorial high-fashion model with warm medium-brown skin and long dark hair over one shoulder. She wears a thin, fitted, plain white ribbed cotton T-shirt that sits perfectly smooth against her chest with a completely clean, even surface: nothing shows through, no outlines or bumps, a seamless silhouette. POSE: standing front-on, shoulders back, chin level, arms relaxed at her sides, calm and elegant. The clean smooth front of the tee is the focus.
FRAMING: cropped from just below the nose (only lips and chin visible) down to the hips, chest centred.
""" + STUDIO,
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
