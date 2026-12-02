"""Portrait hero for phones and portrait tablets, made from the real hero photo (no AI, no spend):
the right part of the photo (her, the bra, the arm) on top; the last rows of the photo fall softly into the shadow of the black silk,
which is carried on downwards as calm dark space for the copy.
python -X utf8 make_hero_portrait.py [canvas aspect H/W, default 1.78 = 9:16]"""
import pathlib, sys
import numpy as np
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
IMG = ROOT / "site" / "assets" / "img"
src = Image.open(IMG / "hero-desktop.jpg").convert("RGB")          # 2600 x 1346 (with headroom)
asp = float(sys.argv[1]) if len(sys.argv) > 1 else 16 / 9
X0 = 1180
crop = src.crop((X0, 0, src.size[0], src.size[1]))
w, h = crop.size
H = round(w * asp)
ext = H - h
arr = np.asarray(crop).astype(np.float32)

# the colour of the silk in shadow, taken from the bottom-left of the photo
dark = arr[-60:, :260].reshape(-1, 3).mean(axis=0) * 0.38
# 1. the last FADE rows of the photo fall into that shadow
FADE = 170
t = np.linspace(0, 1, FADE, dtype=np.float32)[:, None, None]
a = t ** 1.9
arr[-FADE:] = arr[-FADE:] * (1 - a) + dark[None, None, :] * a
# 2. below it: the shadow, with a slow sideways swell so it is not a flat fill, and film grain
yy = np.linspace(0, 1, ext, dtype=np.float32)[:, None, None]
xx = np.linspace(0, 1, w, dtype=np.float32)[None, :, None]
swell = 1.0 + 0.10 * np.sin(xx * 5.2 + 0.6) * (1 - yy) + 0.06 * np.sin(xx * 11.0 + 1.9) * (1 - yy)
rows = dark[None, None, :] * swell * (1.0 - 0.45 * yy)            # a touch darker towards the very bottom
rng = np.random.default_rng(11)
rows = rows + rng.normal(0, 1.1, size=(ext, w, 1)).astype(np.float32)

out = np.vstack([arr, np.clip(rows, 0, 255)]).astype(np.uint8)
res = Image.fromarray(out).resize((1080, round(1080 * H / w)), Image.LANCZOS)
res.save(IMG / "hero-mobile.jpg", quality=84, optimize=True, progressive=True)
print("canvas", (w, H), "->", res.size, "photo part", round(h / H * 100), "%", "shadow colour", [round(float(x)) for x in dark])
