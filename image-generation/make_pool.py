"""Clean (no callouts) 4:5 copies of the generated product photos for places that need an image but not the callout versions:
blog heroes and cards, product-card photos, reels / video posters. Written to site/assets/img/pool/ and the card-*.jpg files.
No new generation: everything comes from _build/gen/out/*.png.   python -X utf8 make_pool.py"""
import pathlib
from PIL import Image
H = pathlib.Path(__file__).parent
IMG = H.parent.parent / "site" / "assets" / "img"
POOL = IMG / "pool"; POOL.mkdir(exist_ok=True)

def fit45(im):
    w, h = im.size
    if abs(w / h - 0.8) < 0.02: return im
    nh = round(w * 1.25)
    return im.crop((0, 0, w, min(h, nh))) if nh <= h else im.crop((0, 0, round(h * 0.8), h))

def save(src, dst, size=(1400, 1750), q=86):
    im = fit45(Image.open(H / "out" / src).convert("RGB")).resize(size, Image.LANCZOS)
    im.save(dst, quality=q, optimize=True)

SRC = {   # pool key -> raw generated photo
    "bra1": "pdp_front_1.png", "bra2": "pdp_close_0.png", "bra3": "pdp_side_0.png", "bra4": "pdp_back_0.png",
    "lace1": "lace_front_0.png", "lace2": "lace_close_0.png", "lace3": "lace_side_1.png",
    "bunny1": "bunny_front_3.png", "bunny2": "bunny_close_0.png", "bunny3": "bunny_lift_0.png",
    "nip1": "nip2_front_0.png", "nip2": "nip_prod_0.png", "bio1": "bio_H_0.png", "bio2": "bio_D_0.png",
    "gk1": "gk_A_0.png", "gkpress": "gk_E_0.png", "gkwash": "gk_F2_0.png",
    "tape1": "tape_A4_0.png", "tape2": "tape_B_0.png", "tape3": "card_tape_0.png", "tape4": "tape_D_0.png",
    "dt1": "dtape_G_0.png", "dt2": "dtape_H_0.png", "dt3": "dtape_A3_0.png", "dt4": "dtape_C_0.png", "dt5": "dtape_D_0.png", "dt6": "dtape_E_0.png",
    "sc1": "sculpt_A3_0.png", "sc2": "sculpt_B2_0.png", "sc3": "sculpt_C2_0.png", "sc4": "sculpt_E3_0.png",
    "b1": "bs1_A_0.png", "b2": "bs1_B_0.png", "b3": "bs1_C_0.png", "b4": "bs1_D_0.png", "b5": "bs1_E_0.png",
    "sh1": "sh_A2_0.png", "sh2": "sh_B_0.png", "sh3": "sh_C_0.png", "sh4": "sh_D_0.png",
    "gk2": "gk_B_0.png", "gk3": "gk_C_0.png", "gk4": "gk_D_0.png",
    "lg1": "lg_A_0.png", "lg2": "lg_B_0.png", "lg3": "lg_C_0.png", "lg4": "lg_E_0.png",
    "gb1": "gb_A_0.png", "gb2": "gb_B_0.png", "gb3": "gb_C_0.png", "gb4": "gb_D_0.png",
    "sf": "sculpt_F_0.png", "b6": "bs1_F_0.png", "shf": "sh_F_0.png", "gbe": "gb_E3_0.png", "lgf": "lg_F_0.png", "lgg": "lg_G_0.png",
    "bra5": "pdp_prod_1.png", "bunny4": "bunny_prod_1.png", "lace4": "lace_prod_0.png", "nip3": "nip_sizes_0.png", "nip4": "nip_edge_0.png",
    "bio0": "bio_model_bg.png", "bio3": "bio_A_0.png", "tape5": "tape_F_0.png",
    "tapes": "tape_E_0.png", "dtf": "dtape_F_0.png", "gkg": "gk_G_0.png", "scd": "sculpt_D_0.png", "she": "sh_E2_0.png",
}
CARD = IMG / "card"; CARD.mkdir(exist_ok=True)
for k, src in SRC.items():
    save(src, POOL / f"{k}.jpg")
    save(src, CARD / f"{k}.jpg", (800, 1000), 84)      # product-card slider photos: 4:5, so the card frame (4:5) never cuts them

# product-card photo + hover photo (4:5, 1200x1500) for the products that had no card image yet
CARDS = {
    "dtape": ("dtape_A3_0.png", "dtape_G_0.png"),
    "bodysuit": ("bs1_A_0.png", "bs1_B_0.png"),
    "sculpt": ("sculpt_A3_0.png", "sculpt_B2_0.png"),
    "shorts": ("sh_A2_0.png", "sh_B_0.png"),
    "gym": ("gk_A_0.png", "gk_B_0.png"),
    "bridal": ("gb_A_0.png", "gb_E3_0.png"),
    "legging": ("lg_A_0.png", "lg_C_0.png"),
}
for k, (a, b) in CARDS.items():
    save(a, IMG / f"card-{k}.jpg", (1200, 1500), 88)
    save(b, IMG / f"card-{k}-detail.jpg", (1200, 1500), 88)
print("pool", len(SRC), "cards", len(CARDS) * 2)
