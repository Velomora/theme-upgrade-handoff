"""Give the hero photo headroom: the model's hair almost touches the top edge, so any crop or the transparent header cut her head.
Adds a strip of the dark backdrop above the photo (top rows replicated, smoothed sideways, a touch darker towards the top like the
existing vignette, with matching film grain). Always starts from the untouched original kept in site/assets/img/_prev/.
python -X utf8 extend_hero.py [headroom fraction, default 0.22]"""
import pathlib, shutil, sys
import numpy as np
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
IMG = ROOT / "site" / "assets" / "img"
SRC = IMG / "_prev" / "hero-desktop-tight.jpg"
DST = IMG / "hero-desktop.jpg"
(IMG / "_prev").mkdir(exist_ok=True)
if not SRC.exists():
    shutil.copy(DST, SRC)

frac = float(sys.argv[1]) if len(sys.argv) > 1 else 0.22
im = Image.open(SRC).convert("RGB")
w, h = im.size
pad = round(h * frac)
arr = np.asarray(im).astype(np.float32)

# 1. the backdrop colour just under the top edge, smoothed sideways
row = arr[:10].mean(axis=0)                       # (w, 3)
strip = Image.fromarray(np.repeat(row[None, :, :], pad, axis=0).astype(np.uint8))
strip = strip.filter(ImageFilter.GaussianBlur(28))
blk = np.asarray(strip).astype(np.float32)

# 2. a little darker towards the very top (vignette), smooth at the seam
t = np.linspace(0, 1, pad)[:, None, None]          # 0 = top, 1 = seam
blk *= (0.8 + 0.2 * (t ** 1.6))

# 3. film grain like the photo's own (measured on a flat dark patch)
patch = arr[20:220, 40:440].mean(axis=2)
pb = np.asarray(Image.fromarray(patch.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
sigma = float((patch - pb).std())
rng = np.random.default_rng(7)
blk += rng.normal(0, sigma, size=(pad, w, 1)).astype(np.float32) * np.array([1.0, 1.0, 1.0], dtype=np.float32)

out = np.vstack([np.clip(blk, 0, 255), arr]).astype(np.uint8)
res = Image.fromarray(out)
res.save(DST, quality=88, optimize=True, progressive=True)
print("grain sigma", round(sigma, 2), "size", im.size, "->", res.size)
