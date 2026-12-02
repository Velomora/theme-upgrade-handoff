"""Three 'How to wear it right' step photos (hands + torso, no faces, 4:5). python -I -X utf8 make_steps.py"""
import subprocess, sys, pathlib, glob
H = pathlib.Path(__file__).parent
R = H / "refs"

HEAD = "A premium fashion-brand studio photograph for a website how-to section. Portrait 4:5 frame. Quiet luxury shapewear-brand campaign look, calm and clean, with real editorial photography quality.\n\n"
TAIL = """
STUDIO: a clean, bright, completely seamless light stone-grey paper backdrop, the tone #E7E3DD (soft light warm grey, almost ivory, neutral, no pink, no peach cast), one smooth evenly lit surface filling the frame with NO wall corner, NO vertical edge, NO floor line, NO horizon. One large, soft, bright key light from camera-left, clean and luminous, with a gentle soft shadow on the right. Medium-format camera, 85mm lens, extremely sharp on skin and fabric, very fine film grain, neutral warm grade.

SKIN: an Indian woman with warm light-wheatish skin, real skin texture with fine pores and a soft healthy sheen, no plastic or airbrushed look. Slim hands with short, clean, natural unpainted nails, no rings, no jewellery. Her face is NOT in the frame.

STRICT RULES: no text, letters, logos or watermark anywhere. No props other than those named. No bright or saturated colours, no pink, no peach, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, natural finger proportions and joints. Photorealistic, premium, calm, expensive-looking.
"""

JOBS = {
    "step1": dict(refs=[], text=HEAD + """SUBJECT: a close, tidy editorial crop of a woman's bare shoulders, collarbones and upper chest seen from the front, cropped from just under the chin down to the middle of the ribs, her skin clean and dry and glowing softly. One of her hands gently pats the skin below her collarbone dry with a small folded soft white cotton cloth, a calm unhurried movement, her other arm relaxed out of frame. The cloth is plain white with no pattern. Her chest below the cloth is simply her natural bare skin; keep the crop modest and elegant, a wellness-skincare style photograph.
MOOD: fresh, clean, careful. """ + TAIL),
    "step2": dict(refs=[R / "bra_2.jpg"], text=HEAD + """REFERENCE IMAGE: the attached photo shows the exact product: a nude-beige moulded adhesive strapless bra with two wing-shaped cups joined by a small clear clasp. Use ONLY that product, same colour, same smooth matte fabric surface, same cup shape and clasp. Do NOT copy the background, the plinth or the pedestals from the reference.

SUBJECT: a woman's two hands holding this nude-beige adhesive bra between her palms to warm it, the cups cupped gently and pressed lightly together between her palms in front of her, the hands centred in the frame. Behind the hands, only her collarbones and shoulders are visible as soft skin tones, cropped from the collarbone down to the ribs. The bra is the clear hero: its shape and the clasp are readable between her fingers.
MOOD: quiet, careful, a small ritual. """ + TAIL),
    "step3": dict(refs=[R / "bra_1.jpg"], text=HEAD + """REFERENCE IMAGE: the attached photo shows the exact product as worn: a nude-beige moulded adhesive strapless bra with a clear clasp. Use ONLY that product, same colour, same smooth matte surface. Do NOT copy the model, the pose or the background.

SUBJECT: a tight editorial crop of a woman's side and ribs under her arm, framed from the collarbone to the lower ribs, showing one hand gently peeling the outer edge of the nude-beige adhesive cup slowly downward and away from the skin, her fingertips holding the outer edge of the cup, a soft clean slow movement. The cup is mostly intact and the skin beneath the peeled edge is calm and unmarked, a skincare-style demonstration photograph. Keep the crop modest and elegant, the hand and the peeled cup edge are the focus.
MOOD: gentle, unhurried, careful. """ + TAIL),
}
for n, j in JOBS.items():
    (H / f"{n}_prompt.txt").write_text(j["text"], encoding="utf-8")

def run(n):
    j = JOBS[n]
    cmd = [sys.executable, "-I", "-X", "utf8", str(H / "gemini.py"), n, str(H / f"{n}_prompt.txt"), "--ratio", "4:5"]
    for r in j["refs"]:
        cmd += ["--ref", str(r)]
    return subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

for attempt in range(5):
    todo = [n for n in JOBS if not glob.glob(str(H / "out" / f"{n}_*.png"))]
    if not todo:
        break
    procs = [(n, run(n)) for n in todo]
    for n, p in procs:
        out, _ = p.communicate(timeout=520)
        print(attempt, n, "->", out.strip()[:60])
print({n: bool(glob.glob(str(H / "out" / f"{n}_*.png"))) for n in JOBS})
