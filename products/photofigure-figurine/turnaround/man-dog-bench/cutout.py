"""Transparent-background cutouts of the turntable views (local, free).
Mask = rembg isnet + birefnet masks, plus a colour key against the flat warm-beige background: anything far from the
background colour, or neutral grey (the white base renders grey-beige, but less warm than the backdrop: R-B < 27).
Holes are filled only where they are not background-coloured, so the backdrop seen between bench slats stays clear.
  <rembg venv>/bin/python cutout.py <in.png> <out.png>
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
from scipy import ndimage as ndi

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
a = np.asarray(im).astype(float)
edge = np.concatenate([a[:40].reshape(-1, 3), a[:, :40].reshape(-1, 3), a[:, -40:].reshape(-1, 3)])
bg = np.median(edge, axis=0)
diff = np.sqrt(((a - bg) ** 2).sum(-1))
warm = a[..., 0] - a[..., 2]
bg_warm = bg[0] - bg[2]
bg_like = (diff < 22) & (warm > bg_warm - 9)
mask = (diff > 28) | ((warm < bg_warm - 10) & (a.mean(-1) > 150))
for name in ("isnet-general-use", "birefnet-general"):
    mask |= np.asarray(remove(im, session=new_session(name), only_mask=True)) > 128
mask &= ~bg_like | (np.asarray(remove(im, session=new_session("birefnet-general"), only_mask=True)) > 200)
mask = ndi.binary_opening(mask, iterations=2)
lab, k = ndi.label(mask)
mask = lab == (1 + int(np.argmax(ndi.sum(mask, lab, range(1, k + 1)))))
holes = ndi.binary_fill_holes(mask) & ~mask
mask |= holes & ~bg_like
# The round base is convex: in the band where the mask is widest (the base), replace the ragged rim with the
# convex outline of what was kept, so key misses on the grey base do not bite into its edge.
from PIL import ImageDraw
from scipy.spatial import ConvexHull
cols = np.where(mask.any(0))[0]
rows_span = np.array([(np.ptp(np.nonzero(r)[0]) + 1) if r.any() else 0 for r in mask])
widths = rows_span
ymax = int(np.argmax(widths[len(widths) // 2:])) + len(widths) // 2   # widest row in the lower half = the base
y0 = ymax
while y0 > 0 and widths[y0 - 1] >= 0.9 * widths[ymax]:
    y0 -= 1
if cols.size:
    ys, xs = np.nonzero(mask[y0:])
    pts = np.column_stack([xs, ys + y0])
    hull = pts[ConvexHull(pts).vertices]
    hm = Image.new("L", im.size, 0)
    ImageDraw.Draw(hm).polygon([tuple(p) for p in hull], fill=255)
    base = np.asarray(hm) > 0
    base[:y0] = False
    mask |= base
alpha = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
out = im.copy()
out.putalpha(alpha)
box = alpha.point(lambda v: 255 if v > 16 else 0).getbbox()
p = 12
box = (max(0, box[0] - p), max(0, box[1] - p), min(im.width, box[2] + p), min(im.height, box[3] + p))
out.crop(box).save(dst)
print(dst, out.crop(box).size)
