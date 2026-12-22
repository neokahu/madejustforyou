#!/usr/bin/env python3
"""Corner-pin the real pier photo (prop, not the product) into a generated photo frame (shotlist.md CP-4 fallback).
  pin_photo.py <in.png> <out.png> x0 y0 x1 y1 x2 y2 x3 y3   (TL TR BR BL of the frame opening, frame pixels)"""
import sys
from PIL import Image, ImageDraw, ImageFilter
PHOTO = __file__.rsplit("/", 2)[0] + "/inputs/couple-photo-pier.png"

def coeffs(src, dst):  # perspective coeffs mapping dst->src for PIL
    import numpy as np
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

a = sys.argv
base = Image.open(a[1]).convert("RGB")
q = [(float(a[i]), float(a[i + 1])) for i in range(3, 11, 2)]
ph = Image.open(PHOTO).convert("RGB")
import os
if os.environ.get("LANDSCAPE"):  # landscape frame opening: 4:3 crop of the photo around the two faces
    W0, H0 = ph.size; h = round(W0 * 3 / 4); ph = ph.crop((0, round(H0 * 0.12), W0, round(H0 * 0.12) + h))
W, H = ph.size
c = coeffs([(0, 0), (W, 0), (W, H), (0, H)], q)
warp = ph.transform(base.size, Image.PERSPECTIVE, c, Image.BICUBIC)
mask = Image.new("L", base.size, 0)
ImageDraw.Draw(mask).polygon(q, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(1.2))
# match the scene's warm light: blend 18% of the generated print's mean colour over the photo
mean = base.crop((int(min(p[0] for p in q)), int(min(p[1] for p in q)), int(max(p[0] for p in q)), int(max(p[1] for p in q)))).resize((1, 1)).getpixel((0, 0))
warp = Image.blend(warp, Image.new("RGB", base.size, mean), 0.12)
out = Image.composite(warp, base, mask)
out.save(a[2])
print(a[2])
