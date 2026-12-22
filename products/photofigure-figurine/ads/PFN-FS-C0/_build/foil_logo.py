#!/usr/bin/env python3
"""Composite the real Photo Figure wordmark onto a packaging photo as a foil stamp.

  foil_logo.py <in.png> <out.png> <cx> <cy> <width> [red|gold] [ring]

The lettering is the real SVG-derived PNG, never redrawn: only its fill changes (brand red #BE0C1D, or a gold
foil gradient as a variant for the owner to judge), plus a 1-2 px deboss (dark edge above-left, light edge
below-right) and a faint specular sheen so it reads pressed into the paper, not pasted on.
"""
import sys
from PIL import Image, ImageChops, ImageFilter, ImageDraw

HERE = __file__.rsplit("/", 1)[0]
LOGO = HERE + "/../../inputs/photofigure-italianno-red.png"


def foil(width, mode):
    lg = Image.open(LOGO).convert("RGBA")
    lg = lg.resize((width, round(lg.height * width / lg.width)), Image.LANCZOS)
    a = lg.getchannel("A")
    w, h = lg.size
    if mode == "gold":
        grad = Image.new("RGB", (1, h))
        stops = [(0.0, (236, 205, 140)), (0.45, (184, 140, 64)), (0.55, (246, 222, 160)), (1.0, (150, 108, 44))]
        for y in range(h):
            t = y / max(h - 1, 1)
            for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
                if t0 <= t <= t1:
                    k = (t - t0) / (t1 - t0)
                    grad.putpixel((0, y), tuple(round(c0[i] + (c1[i] - c0[i]) * k) for i in range(3)))
        fill = grad.resize((w, h))
    else:
        # brand red with a soft vertical sheen (foil catches the light)
        fill = Image.new("RGB", (w, h), (190, 12, 29))
        sheen = Image.new("L", (w, h), 0)
        ImageDraw.Draw(sheen).rectangle((0, int(h * 0.3), w, int(h * 0.5)), fill=70)
        sheen = sheen.filter(ImageFilter.GaussianBlur(h * 0.15))
        fill = Image.composite(Image.new("RGB", (w, h), (232, 70, 80)), fill, sheen)
    out = Image.new("RGBA", (w, h))
    out.paste(fill, (0, 0), a)
    return out, a


def stamp(base, cx, cy, width, mode):
    lg, a = foil(width, mode)
    x0, y0 = cx - lg.width // 2, cy - lg.height // 2
    d = max(1, width // 220)
    dark = Image.new("RGBA", lg.size, (0, 0, 0, 0)); dark.putalpha(a.point(lambda v: v * 0.45))
    light = Image.new("RGBA", lg.size, (255, 255, 255, 0)); light.putalpha(a.point(lambda v: v * 0.35))
    base = base.convert("RGBA")
    base.alpha_composite(dark, (x0 - d, y0 - d))      # pressed edge, top-left in shadow
    base.alpha_composite(light, (x0 + d, y0 + d))     # lower-right edge catches the light
    base.alpha_composite(lg, (x0, y0))
    return base.convert("RGB")


if __name__ == "__main__":
    src, dst, cx, cy, w = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
    mode = sys.argv[6] if len(sys.argv) > 6 else "red"
    stamp(Image.open(src), cx, cy, w, mode).save(dst)
