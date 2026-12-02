"""Colour the outfit tiles like Skims' category row: wine-red gown (tile 1) and black bodycon dress (tile 3), same models, same stone-grey backdrop.
Edit mode (original photo as --ref). python -I -X utf8 make_outfits3.py"""
import subprocess, sys, pathlib, glob
H = pathlib.Path(__file__).parent

KEEP = "Edit the attached studio photograph. Keep EVERYTHING exactly the same: the same woman with the same face, skin, hair, expression and pose, the same crop and framing, the same light-stone-grey seamless backdrop (#E7E3DD, neutral, no pink, no peach cast), the same lighting, the same sharpness and fine film grain, and the same garment shape and fit. "
TAIL = " Do not add anything: no text, no logos, no props, no jewellery, no extra colours, no gradients, no coloured light on the backdrop or her skin. Photorealistic, premium, calm, expensive-looking."

JOBS = {
    "out3_uplift": dict(src="out/out2_uplift_0.png", text=KEEP +
        "Change ONLY the colour of the strapless gown: recolour the ivory satin gown to a deep rich wine red, the exact tone #6A1228 (a dark burgundy-wine, not pink, not bright red, not orange), keeping the same smooth satin with its natural soft sheen and the same clean straight strapless neckline sitting smooth against her chest. Her skin tone stays exactly as it is." + TAIL),
    "out3_shape": dict(src="out/out2_shape_0.png", text=KEEP +
        "Change ONLY the colour of the dress: recolour the sand-ivory satin bodycon midi dress to a deep jet black, the tone #1E1C1D, keeping the same smooth satin with its natural soft sheen, the same thin straps, and the same smooth line-free silhouette over her waist, hips and thighs. Her skin tone stays exactly as it is." + TAIL),
    "out3_tape": dict(src="out/out2_tape_0.png", text=KEEP +
        "Change ONLY the colour of the dress: recolour the charcoal satin plunging-V dress to a soft warm ivory, the tone #EFE9DE (a creamy bone-white, not pink, not peach, not yellow), keeping the same smooth satin with its natural soft sheen and the same deep V neckline sitting smooth and flat against her chest. Her skin tone stays exactly as it is." + TAIL),
}
for n, j in JOBS.items():
    (H / f"{n}_prompt.txt").write_text(j["text"], encoding="utf-8")

def run(n):
    j = JOBS[n]
    return subprocess.Popen([sys.executable, "-I", "-X", "utf8", str(H / "gemini.py"), n, str(H / f"{n}_prompt.txt"),
                             "--ref", str(H / j["src"]), "--ratio", "4:5"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

for attempt in range(6):
    todo = [n for n in JOBS if not glob.glob(str(H / "out" / f"{n}_*.png"))]
    if not todo:
        break
    procs = [(n, run(n)) for n in todo]
    for n, p in procs:
        out, _ = p.communicate(timeout=520)
        print(attempt, n, "->", out.strip()[:60])
print({n: bool(glob.glob(str(H / "out" / f"{n}_*.png"))) for n in JOBS})
