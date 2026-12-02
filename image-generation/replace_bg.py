"""Put the founder's own Bio-Glue model photo on the same warm-grey seamless studio backdrop as the other product photos (local segmentation, no AI image service).
python -X utf8 replace_bg.py"""
import cv2, numpy as np
SRC = "C:/Users/HP/Downloads/Velomora GST Report Apr-Sep 2026/Myntra-Photos-14Nov/_web/bio-glue-silicone-nipple-cover/8.jpg"
img = cv2.imread(SRC); h, w = img.shape[:2]
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
def fill_small_holes(m, max_area=4000):
    inv = (1 - m).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inv)
    out = m.copy()
    for k in range(1, n):
        x, y, ww, hh, area = st[k]
        touches = x == 0 or y == 0 or x + ww >= m.shape[1] or y + hh >= m.shape[0]
        if not touches and area < max_area:
            out[lab == k] = 1
    return out

# the wall is a light, even, low-saturation grey; she is skin, black hair and a green skirt: seed GrabCut from a colour test, then let it clean the edges
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
S, V = hsv[..., 1].astype(np.int32), hsv[..., 2].astype(np.int32)
fg0 = ((S >= 38) | (V <= 110)).astype(np.uint8)
fg0 = cv2.morphologyEx(fg0, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
fg0 = cv2.morphologyEx(fg0, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(fg0)
fg0 = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
fg0 = fill_small_holes(fg0)
gc = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
gc[fg0 > 0] = cv2.GC_PR_FGD
gc[cv2.erode(fg0, np.ones((15, 15), np.uint8)) > 0] = cv2.GC_FGD
gc[cv2.dilate(fg0, np.ones((25, 25), np.uint8)) == 0] = cv2.GC_BGD
bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
cv2.grabCut(img, gc, None, bgd, fgd, 5, cv2.GC_INIT_WITH_MASK)
a = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
# keep the largest connected blob only
n, lab, st, _ = cv2.connectedComponentsWithStats(a)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); a = (lab == big).astype(np.uint8)
# fill holes
a = fill_small_holes(a)
alpha = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.6)
alpha[1305:, :] = 0                                     # drop the leftover floor edge under the hem
# backdrop: the same warm greige as the other photos, very gentle light fall-off, fine grain
yy = np.linspace(0, 1, h)[:, None]; xx = np.linspace(-1, 1, w)[None, :]
base = np.array([212, 202, 193], np.float32)            # RGB of the studio paper at the top
lift = (1 - 0.07 * (xx ** 2)) * (0.96 + 0.07 * np.sin(np.pi * yy))
bg = base[None, None, :] * lift[..., None] + 8 * (0.6 - np.abs(xx))[..., None] * 0
rng = np.random.default_rng(3); bg += rng.normal(0, 1.1, (h, w, 1))
bg = np.clip(bg, 0, 255)
out = rgb.astype(np.float32) * alpha[..., None] + bg * (1 - alpha[..., None])
cv2.imwrite("out/bio_model_bg.png", cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
print("ok", float(alpha.mean()))
