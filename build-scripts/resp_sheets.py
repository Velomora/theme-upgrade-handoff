"""Combine the per-section shots into review sheets. python -X utf8 resp_sheets.py TAG VW PER_SHEET [scale]"""
from PIL import Image
import glob, os, sys

TAG, VW, PER = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
SC = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
files = sorted(glob.glob(f"_shots/resp/{TAG}_{VW}_*.jpg"))
files = [f for f in files if "_sheet" not in f]
for old in glob.glob(f"_shots/resp/sheet_{TAG}_{VW}_*.jpg"):
    os.remove(old)
n = 0
for i in range(0, len(files), PER):
    grp = files[i:i + PER]
    ims = []
    for f in grp:
        im = Image.open(f).convert("RGB")
        if SC != 1.0:
            im = im.resize((round(im.size[0] * SC), round(im.size[1] * SC)))
        ims.append(im)
    W = sum(im.size[0] for im in ims) + 12 * (len(ims) - 1)
    H = max(im.size[1] for im in ims)
    sh = Image.new("RGB", (W, H), (200, 40, 40))
    x = 0
    for im in ims:
        sh.paste(im, (x, 0)); x += im.size[0] + 12
    n += 1
    out = f"_shots/resp/sheet_{TAG}_{VW}_{n}.jpg"
    sh.save(out, quality=82)
    print(out, sh.size, [os.path.basename(f).split(f"{VW}_")[1][:-4] for f in grp])
