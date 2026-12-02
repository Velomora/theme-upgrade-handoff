"""Built-for-skin wine photo (nude bodysuit under a wine robe) + the band recoloured to ivory. python -I -X utf8 make_sig2.py"""
import subprocess, sys, pathlib, glob, shutil
H = pathlib.Path(__file__).parent
W = pathlib.Path("C:/Users/HP/Downloads/Velomora GST Report Apr-Sep 2026/Myntra-Photos-14Nov/_web")

SIG = """A premium fashion-brand studio campaign photograph for a website section about skin-friendly, second-skin shapewear. Portrait 4:5 frame. A rich, tone-on-tone, luxurious editorial mood: the whole picture is deep wine red except the skin and the nude garment.

REFERENCE IMAGE: the attached photo shows the exact garment she wears underneath: a seamless nude-beige bodysuit with a scoop neckline, thin straps and thigh-length legs, a smooth matte seamless knit. Use ONLY that garment, same colour, same smooth seamless construction, same cut, same strap style. Do NOT copy the model, face, hair, pose or background from the reference.

SUBJECT: an Indian woman, early thirties, an editorial high-fashion model with warm medium-brown skin, a natural hourglass figure, dark brown eyes, strong defined eyebrows, high cheekbones. Real skin with visible fine texture and a soft luminous sheen on the shoulders, collarbones and arms, no plastic or airbrushed look, minimal makeup. Dark hair sleek in a low bun. No jewellery, no bindi, no traditional costume.

OUTFIT: the nude seamless bodysuit above, with a plain deep wine-red satin robe worn open and slipping off her shoulders, the satin falling behind her arms, the same deep wine red as the backdrop so that the robe melts into the background, only a slight difference in sheen. The nude bodysuit stands out clearly against the wine.

POSE (quiet and sculptural): standing in a relaxed three-quarter front view, weight on one hip, one hand lightly holding the edge of the robe at her waist, the other arm relaxed, chin slightly turned away, calm serious gaze off-camera, not smiling. Unforced and elegant, no catalogue pose.

FRAMING: from the top of her head to mid-thigh, the figure centred, with calm space around her.

STUDIO: a seamless deep wine-red paper backdrop, the exact tone #6A1228, completely smooth and evenly lit with NO wall corner, NO vertical edge, NO floor line, NO horizon, only a very faint natural fall-off. One very large soft key light from high camera-left giving gentle shaping and a soft shadow falling to the right. Medium-format camera, 85mm lens, extremely sharp on skin and fabric, very fine film grain. Colours: only deep wine red in its shades, the natural skin tone and the nude of the bodysuit.

STRICT RULES: no text, letters, logos or watermark anywhere. No props. No other bright colours, no pink, no peach, no gradients or coloured light. Correct anatomy: exactly five fingers on each hand, natural proportions, the bodysuit fits smoothly with no wrinkles or distortion. Photorealistic, premium, calm, aspirational, expensive-looking.
"""

BAND = """Edit the attached studio photograph. Keep EVERYTHING the same: the same three Indian women with the same faces, skin, hair and expressions, the same walking poses, the same positions, the same crop and framing, the same garment shapes (slip dress, cami top with long skirt, ribbed bodysuit with wide trousers), the same sharpness and fine film grain.

Change ONLY the colours: recolour every deep wine-red outfit to a soft ivory-cream satin (the same garments, now ivory, with a gentle natural sheen), and replace the deep wine-red backdrop with a clean, bright, seamless soft ivory-cream paper backdrop, the tone #EFE9DE, completely smooth with NO wall corner, NO vertical edge, NO floor line and NO horizon, only a very faint natural fall-off. Re-light to match: large, soft, bright key from camera-left, clean and luminous, the same warm-neutral grade. Skin tones stay exactly as they are. Tone on tone: ivory outfits on an ivory backdrop.

Do not add anything: no text, no logos, no props, no other colours, no gradients. Photorealistic, premium, calm, expensive-looking.
"""

JOBS = {
    "sig2": dict(text=SIG, ratio="4:5", refs=[W / "womens-tummy-butt-lifting-bodysuit/1.jpg"]),
    "band3": dict(text=BAND, ratio="4:3", refs=[H / "out/band2_0.png"]),
}
for n, j in JOBS.items():
    (H / f"{n}_prompt.txt").write_text(j["text"], encoding="utf-8")

def run(n):
    j = JOBS[n]
    cmd = [sys.executable, "-I", "-X", "utf8", str(H / "gemini.py"), n, str(H / f"{n}_prompt.txt"), "--ratio", j["ratio"]]
    for r in j["refs"]:
        cmd += ["--ref", str(r)]
    return subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

for attempt in range(4):
    todo = [n for n in JOBS if not glob.glob(str(H / "out" / f"{n}_*.png"))]
    if not todo:
        break
    procs = [(n, run(n)) for n in todo]
    for n, p in procs:
        out, _ = p.communicate(timeout=520)
        print(attempt, n, "->", out.strip()[:50])
print({n: bool(glob.glob(str(H / "out" / f"{n}_*.png"))) for n in JOBS})
