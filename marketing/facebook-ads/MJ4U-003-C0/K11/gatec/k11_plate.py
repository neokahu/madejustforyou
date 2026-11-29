#!/usr/local/bin/python3
"""K11 Gate C placement helper (free, local). Crop method from adapters/README.md "Scale plate" row.

  mark  <FF>   draw the true-size red box on the empty scene, cut the square crop, upscale it to 2048 and
               redraw the box there. Writes gatec/ff/<FF>-marked-full.png (record) and <FF>-crop-marked.png
               (the file the place prompt sends to Seedream).
  paste <FF>   take gatec/ff/<FF>-crop-placed.png (Seedream output), scale it back to the crop size and paste
               it into the empty scene through a feathered mask that covers only the box, the chain and the cup
               (never the people). Writes gatec/ff/<FF>.png and <FF>-pastemask.png.

Geometry lives in BOXES below (pixels of the 1536 x 2752 empty scene); RUNLIST.md explains every number.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 5))
FF = os.path.join(ROOT, "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K11/gatec/ff")
UP = 2048          # upscaled crop side
LINE = 6           # red outline width (scale_plate.py uses 6)
FEATHER = 40

# box = (x0, y0, x1, y1) true size; crop = square (x0, y0, x1, y1); cup_y = suction-cup centre y (5 in above the box top)
BOXES = {
    "FF-B3":  {"box": (400, 1127, 783, 1495), "crop": (181, 720, 1001, 1540), "cup_y": 759},
    "FF-B4":  {"box": (585, 1419, 895, 1677), "crop": (430, 1110, 1050, 1730), "cup_y": 1161},
    "FF-B5a": {"box": (40, 1341, 344, 1613),  "crop": (0, 1041, 800, 1841),   "cup_y": 1069},
    "FF-B6":  {"box": (547, 1304, 894, 1593), "crop": (340, 920, 1100, 1680), "cup_y": 1015,
               # paste override (2026-11-30): Seedream added a mottled colour patch on the sash below the panel; the
               # default mask cut it with a straight edge; it also drew a second bottom rail under the panel. Stop the mask just under the drawn panel (its bottom edge runs y 1548-1573).
               "mask_bottom": 1582, "feather": 8},
}


def mark(name):
    g = BOXES[name]
    im = Image.open(os.path.join(FF, f"{name}-empty.png")).convert("RGB")
    full = im.copy()
    ImageDraw.Draw(full).rectangle(g["box"], outline=(255, 0, 0), width=LINE)
    full.save(os.path.join(FF, f"{name}-marked-full.png"))
    cx0, cy0, cx1, cy1 = g["crop"]
    side = cx1 - cx0
    assert side == cy1 - cy0, "crop must be square (Seedream 1:1)"
    k = UP / side
    crop = im.crop(g["crop"]).resize((UP, UP), Image.LANCZOS)
    bx0, by0, bx1, by1 = g["box"]
    b = (round((bx0 - cx0) * k), round((by0 - cy0) * k), round((bx1 - cx0) * k), round((by1 - cy0) * k))
    ImageDraw.Draw(crop).rectangle(b, outline=(255, 0, 0), width=LINE)
    crop.save(os.path.join(FF, f"{name}-crop-marked.png"))
    print(f"{name}: box {bx1-bx0}x{by1-by0} px ({(bx1-bx0)/im.width:.0%} of width); crop {g['crop']} side {side} "
          f"(box {(bx1-bx0)/side:.0%} of crop); upscale x{k:.3f}; box in crop-marked {b}")


def paste(name):
    g = BOXES[name]
    base = Image.open(os.path.join(FF, f"{name}-empty.png")).convert("RGB")
    cx0, cy0, cx1, cy1 = g["crop"]
    side = cx1 - cx0
    placed = Image.open(os.path.join(FF, f"{name}-crop-placed.png")).convert("RGB").resize((side, side), Image.LANCZOS)
    bx0, by0, bx1, by1 = g["box"]
    pad = g.get("feather", FEATHER)
    # mask: the box plus the chain V and the cup above it, padded by the feather, clipped to the crop
    # polygon: a narrow cap round the cup, widening along the chain V to the padded box (keeps faces outside)
    cup_x = (bx0 + bx1) // 2
    poly = [(cup_x - 35, g["cup_y"] - 45), (cup_x + 35, g["cup_y"] - 45), (bx1 + pad, by0 - pad),
            (bx1 + pad, g.get("mask_bottom", by1 + pad)), (bx0 - pad, g.get("mask_bottom", by1 + pad)), (bx0 - pad, by0 - pad)]
    poly = [(min(max(x, cx0), cx1), min(max(y, cy0), cy1)) for x, y in poly]
    m = Image.new("L", base.size, 0)
    ImageDraw.Draw(m).polygon(poly, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(pad / 2))
    layer = base.copy()
    layer.paste(placed, (cx0, cy0))
    out = Image.composite(layer, base, m)
    out.save(os.path.join(FF, f"{name}.png"))
    m.save(os.path.join(FF, f"{name}-pastemask.png"))
    print(f"{name}: pasted -> {name}.png")


if __name__ == "__main__":
    cmd, *names = sys.argv[1:]
    for n in names or BOXES:
        {"mark": mark, "paste": paste}[cmd](n)
