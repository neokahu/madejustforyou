#!/usr/local/bin/python3
"""Make a name-free product reference from a suncatcher design export.

Fills the white name letters inside the black silhouette with the silhouette's own black, so a
generator never sees lettering it could copy (owner ruling 2026-11-29, CRITERIA E41). Only grey or
white pixels inside the given box change; the coloured heart, the florals and the frame stay as they are.

  /usr/local/bin/python3 scripts/name_free_ref.py <export.png> <out.png> x0,y0,x1,y1 [x0,y0,x1,y1 ...]
  --mirror   also write <out>-mirror.png (the panel seen from outside, through the frosted back)
  --preview  also write <out>-check.png, a 2x crop of each box for the visual check

Give one box per name (K03 has four). Pad each box a few pixels beyond the letters and their dark
glow, but keep it clear of the white florals below the name: they are also grey-white and get filled
(split a descender like Lady's "y" into its own box). Always look at the -check.png before using the
output, once more brightened about 6x so a faint ghost shows.
"""
import sys
from PIL import Image, ImageOps


def fill(im, box):
    px = im.load()
    x0, y0, x1, y1 = box
    # The silhouette black: the median pixel in a strip just left of the box.
    sx0 = max(0, x0 - 40)
    sample = sorted(px[x, y] for x in range(sx0, x0) for y in range(y0, y1))
    sample = [p for p in sample if sum(p) < 90] or [(0, 0, 0)]
    blk = sample[len(sample) // 2]
    floor = sum(blk) + 6
    n = 0
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b = px[x, y]
            grey = max(r, g, b) - min(r, g, b) < 45
            # bright letters, plus the faint dark glow some exports draw around them (K03, 2026-11-29)
            if grey and r + g + b > floor and (r + g + b > floor + 12 or max(r, g, b) < 70):
                px[x, y] = blk
                n += 1
    return n


def main(argv):
    flags = {a for a in argv if a.startswith("--")}
    args = [a for a in argv if not a.startswith("--")]
    if len(args) < 3:
        print(__doc__)
        return 2
    src, out, boxes = args[0], args[1], [tuple(int(v) for v in b.split(",")) for b in args[2:]]
    im = Image.open(src).convert("RGB")
    for b in boxes:
        print(f"box {b}: filled {fill(im, b)} px")
    im.save(out)
    stem = out.rsplit(".", 1)[0]
    if "--mirror" in flags:
        ImageOps.mirror(im).save(f"{stem}-mirror.png")
    if "--preview" in flags:
        crops = [im.crop((b[0] - 60, b[1] - 60, b[2] + 60, b[3] + 60)) for b in boxes]
        w = sum(c.width for c in crops)
        h = max(c.height for c in crops)
        sheet = Image.new("RGB", (w, h), "white")
        x = 0
        for c in crops:
            sheet.paste(c, (x, 0))
            x += c.width
        sheet.resize((w * 2, h * 2)).save(f"{stem}-check.png")
    print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
