#!/usr/bin/env python3
"""Put OUR real design into a reference scene whose engraving was erased (MJ4U-050, Gate 4).

  python3 ghep_canh.py <reference.jpg> <erased.png> <our_render.png> <out.png> [--x 1.0]

1. Their engraving box = bbox of |reference - erased| (both at the reference size), bright pixels only.
2. Our content box = alpha bbox of our transparent 1500x1500 render (same names/date/quote as theirs).
3. Our render is scaled so its content box matches theirs (mean of width and height ratios, so the
   layout is not stretched) and centred on their box.
4. Brightness of our file becomes light in the glass (black = clear, as laser engraving does),
   warm white ink, 0.6 px soften so edges read as dots in glass, not a sticker.
Also writes <out>_check.jpg: reference | ours side by side, for the owner.
"""
import sys
import numpy as np
from PIL import Image, ImageChops, ImageFilter

ref_p, er_p, our_p, out_p = sys.argv[1:5]
k = float(sys.argv[sys.argv.index('--x') + 1]) if '--x' in sys.argv else 1.0
ref = Image.open(ref_p).convert('RGB')
W, H = ref.size
er = Image.open(er_p).convert('RGB').resize((W, H), Image.LANCZOS)

d = np.abs(np.asarray(ref).astype(int) - np.asarray(er).astype(int)).sum(2)
bright = np.asarray(ref).astype(int).min(2) > 150
m = (d > 90) & bright
ys, xs = np.nonzero(m)
# trim stray pixels: keep the central 99.6% of mask pixels on each axis
x0, x1 = np.percentile(xs, [0.2, 99.8]); y0, y1 = np.percentile(ys, [0.2, 99.8])
tw, th = x1 - x0, y1 - y0
print(f'their engraving box x {x0:.0f}-{x1:.0f}, y {y0:.0f}-{y1:.0f} ({tw:.0f} x {th:.0f})')

our = Image.open(our_p).convert('RGBA')
bx = our.split()[3].point(lambda a: 255 if a > 60 else 0).getbbox()
ow, oh = bx[2] - bx[0], bx[3] - bx[1]
s = min(tw / ow, th / oh) * k  # fit, never overflow their box
print(f'our content box {bx}, scale {s:.4f} (w ratio {tw/ow:.3f}, h ratio {th/oh:.3f})')
big = our.resize((round(our.width * s), round(our.height * s)), Image.LANCZOS)
cx_t, cy_t = (x0 + x1) / 2, (y0 + y1) / 2
cx_o, cy_o = (bx[0] + bx[2]) / 2 * s, (bx[1] + bx[3]) / 2 * s
ox, oy = round(cx_t - cx_o), round(cy_t - cy_o)

layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
layer.alpha_composite(big, (max(ox, 0), max(oy, 0)), (max(-ox, 0), max(-oy, 0)))
# laser engraving: brightness of the file = how much light the dots scatter; black engraves nothing
L = np.asarray(layer).astype(float) / 255
lum = (0.299 * L[..., 0] + 0.587 * L[..., 1] + 0.114 * L[..., 2]) * L[..., 3]
a = np.clip((lum - 0.18) / 0.82, 0, 1) ** 1.35  # moon texture contrast like real engraving
a = np.asarray(Image.fromarray((a * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.6))).astype(float) / 255
ink = np.array([255, 250, 240], float)  # warm white, lit from the LED base
E = np.asarray(er).astype(float)
out = Image.fromarray((E * (1 - a[..., None]) + ink * a[..., None]).clip(0, 255).astype('uint8'))
out.save(out_p)
side = Image.new('RGB', (W * 2, H)); side.paste(ref, (0, 0)); side.paste(out, (W, 0))
side.resize((1600, round(1600 * H / (2 * W)))).save(out_p.rsplit('.', 1)[0] + '_check.jpg', quality=88)
print('wrote', out_p)
