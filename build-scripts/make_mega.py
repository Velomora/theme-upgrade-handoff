"""Photos for the header dropdowns (4:5, 640x800), cut from images already in the site. No AI, no spend.
Stick-on bras, shapewear, nipple covers, body tape = the product photos; kits = the four essentials in a 2x2 grid; resources = the how-to-wear hands.
python -X utf8 make_mega.py"""
import pathlib
from PIL import Image

IMG = pathlib.Path(__file__).resolve().parent.parent / "site" / "assets" / "img"
W, H = 640, 800


def crop45(path, fy=0.2):
    im = Image.open(IMG / path).convert("RGB")
    w, h = im.size
    th = round(w * 5 / 4)
    if th <= h:                              # taller than 4:5: cut top/bottom (fy = how much of the spare height goes above)
        y0 = round((h - th) * fy)
        im = im.crop((0, y0, w, y0 + th))
    else:                                    # wider: cut the sides
        tw = round(h * 4 / 5)
        x0 = (w - tw) // 2
        im = im.crop((x0, 0, x0 + tw, h))
    return im.resize((W, H), Image.LANCZOS)


def save(im, name):
    im.save(IMG / name, quality=82, optimize=True, progressive=True)
    print(name, im.size)


save(crop45("card-bra.jpg", 0.15), "mega-bra.jpg")
save(crop45("tile-shape.jpg", 0.3), "mega-shape.jpg")
save(crop45("card-covers.jpg", 0.15), "mega-covers.jpg")
save(crop45("card-tape.jpg", 0.15), "mega-tape.jpg")
save(crop45("step-2.jpg", 0.3), "mega-guide.jpg")

# the kit: four essentials, 2 x 2, same stone-grey as the tiles
gap = 8
cw, ch = (W - gap) // 2, (H - gap) // 2
canvas = Image.new("RGB", (W, H), (231, 227, 221))
for k, f in enumerate(("card-bra.jpg", "card-bunny.jpg", "card-covers.jpg", "card-tape.jpg")):
    cell = crop45(f, 0.12).resize((cw, round(cw * 5 / 4)), Image.LANCZOS).crop((0, 0, cw, ch))
    canvas.paste(cell, ((k % 2) * (cw + gap), (k // 2) * (ch + gap)))
save(canvas, "mega-kit.jpg")
